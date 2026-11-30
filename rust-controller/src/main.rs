use std::env;
use std::ffi::OsString;
use std::fs::{self, File};
use std::io::Write;
use std::path::{Path, PathBuf};
use std::process::{Command, Output};

#[derive(Debug)]
struct RunOptions {
    blender: Option<PathBuf>,
    script: PathBuf,
    output_dir: PathBuf,
    blend: Option<PathBuf>,
    log: Option<PathBuf>,
    expected: Vec<PathBuf>,
    python_args: Vec<OsString>,
    pass_output_dir: bool,
}

fn main() {
    if let Err(error) = dispatch() {
        eprintln!("blender-controller: {error}");
        std::process::exit(1);
    }
}

fn dispatch() -> Result<(), String> {
    let mut args = env::args_os().skip(1);
    let command = args
        .next()
        .and_then(|value| value.into_string().ok())
        .unwrap_or_else(|| "help".to_string());

    match command.as_str() {
        "help" | "--help" | "-h" => {
            print_help();
            Ok(())
        }
        "locate" => {
            let blender = discover_blender(None)?;
            println!("{}", blender.display());
            Ok(())
        }
        "version" => {
            let blender = discover_blender(None)?;
            let output = Command::new(&blender)
                .arg("--version")
                .output()
                .map_err(|error| format!("could not run {}: {error}", blender.display()))?;
            print_output(&output);
            if !output.status.success() {
                return Err(format!("Blender --version exited with {}", status_text(&output)));
            }
            Ok(())
        }
        "run" | "inspect" => {
            let options = parse_options(args.collect(), command == "inspect")?;
            run_blender(options)
        }
        other => Err(format!("unknown command {other:?}; use --help")),
    }
}

fn parse_options(args: Vec<OsString>, inspect: bool) -> Result<RunOptions, String> {
    let mut blender = None;
    let mut script = None;
    let mut output_dir = None;
    let mut blend = None;
    let mut log = None;
    let mut expected = Vec::new();
    let mut python_args = Vec::new();
    let mut index = 0;

    while index < args.len() {
        let flag = args[index]
            .to_str()
            .ok_or_else(|| "command-line flags must be valid UTF-8".to_string())?;
        index += 1;

        if flag == "--" {
            python_args.extend(args[index..].iter().cloned());
            break;
        }

        let value = |index: &mut usize, name: &str| -> Result<OsString, String> {
            if *index >= args.len() {
                return Err(format!("{name} requires a value"));
            }
            let result = args[*index].clone();
            *index += 1;
            Ok(result)
        };

        match flag {
            "--blender" => blender = Some(PathBuf::from(value(&mut index, flag)?)),
            "--script" => script = Some(PathBuf::from(value(&mut index, flag)?)),
            "--output-dir" => output_dir = Some(PathBuf::from(value(&mut index, flag)?)),
            "--blend" => blend = Some(PathBuf::from(value(&mut index, flag)?)),
            "--log" => log = Some(PathBuf::from(value(&mut index, flag)?)),
            "--expect" => expected.push(PathBuf::from(value(&mut index, flag)?)),
            "--python-arg" => python_args.push(value(&mut index, flag)?),
            "--help" | "-h" => {
                print_help();
                std::process::exit(0);
            }
            other => return Err(format!("unknown option {other:?}; use --help")),
        }
    }

    let script = script.ok_or_else(|| "--script is required".to_string())?;
    let output_dir = output_dir.ok_or_else(|| "--output-dir is required".to_string())?;
    if inspect && blend.is_none() {
        return Err("inspect requires --blend <existing-project.blend>".to_string());
    }
    if !inspect && expected.is_empty() {
        return Err("run requires at least one --expect output so the controller can verify the build".to_string());
    }

    Ok(RunOptions {
        blender,
        script,
        output_dir,
        blend,
        log,
        expected,
        python_args,
        pass_output_dir: !inspect,
    })
}

fn run_blender(options: RunOptions) -> Result<(), String> {
    if !options.script.is_file() {
        return Err(format!("Python script not found: {}", options.script.display()));
    }
    if let Some(blend) = &options.blend {
        if !blend.is_file() {
            return Err(format!("Blend file not found: {}", blend.display()));
        }
    }

    fs::create_dir_all(&options.output_dir).map_err(|error| {
        format!("could not create output directory {}: {error}", options.output_dir.display())
    })?;

    // Resolve all paths before setting Blender's working directory to the project.
    let output_dir = options.output_dir.canonicalize().map_err(|error| {
        format!("could not resolve output directory {}: {error}", options.output_dir.display())
    })?;
    let script = options.script.canonicalize().map_err(|error| {
        format!("could not resolve Python script {}: {error}", options.script.display())
    })?;
    let blend = match options.blend.as_ref() {
        Some(path) => Some(path.canonicalize().map_err(|error| {
            format!("could not resolve blend file {}: {error}", path.display())
        })?),
        None => None,
    };

    let blender = discover_blender(options.blender.as_deref())?.canonicalize().map_err(|error| {
        format!("could not resolve Blender executable path: {error}")
    })?;
    let log_path = match options.log.as_ref() {
        Some(path) if path.is_absolute() => path.clone(),
        Some(path) => {
            if path.components().any(|part| matches!(part, std::path::Component::ParentDir | std::path::Component::RootDir | std::path::Component::Prefix(_))) {
                return Err("relative --log paths must stay inside --output-dir; use an absolute path for an explicitly chosen external log".to_string());
            }
            output_dir.join(path)
        }
        None => output_dir.join("blender-controller.log"),
    };

    let mut command = Command::new(&blender);
    command.arg("--background");
    if blend.is_none() {
        command.arg("--factory-startup");
    }
    command.arg("--disable-autoexec");
    if let Some(blend_path) = &blend {
        command.arg(blend_path);
    }
    command
        .arg("--python-exit-code")
        .arg("1")
        .arg("--python")
        .arg(&script)
        .arg("--");
    if options.pass_output_dir {
        command.arg("--output-dir").arg(&output_dir);
    }

    for argument in &options.python_args {
        command.arg(argument);
    }

    command.current_dir(&output_dir);
    println!("Blender: {}", blender.display());
    println!("Script: {}", script.display());
    println!("Project output: {}", output_dir.display());
    if let Some(blend_path) = &blend {
        println!("Loaded project: {}", blend_path.display());
    } else {
        println!("Startup: factory startup (new scene)");
    }

    let output = command
        .output()
        .map_err(|error| format!("failed to launch Blender at {}: {error}", blender.display()))?;

    write_log(&log_path, &output)?;
    print_output(&output);
    println!("Log: {}", log_path.display());

    if !output.status.success() {
        return Err(format!("Blender process failed with {}", status_text(&output)));
    }

    let mut missing = Vec::new();
    for expected in &options.expected {
        let path = if expected.is_absolute() {
            expected.clone()
        } else {
            output_dir.join(expected)
        };
        match fs::metadata(&path) {
            Ok(metadata) if metadata.is_file() && metadata.len() > 0 => {
                println!("OUTPUT PASS: {} ({} bytes)", path.display(), metadata.len());
            }
            _ => {
                eprintln!("OUTPUT FAIL: {} (missing or empty)", path.display());
                missing.push(path);
            }
        }
    }

    if !missing.is_empty() {
        return Err(format!("{} expected output file(s) are missing or empty", missing.len()));
    }

    println!("BLENDER RUN PASS");
    Ok(())
}

fn discover_blender(explicit: Option<&Path>) -> Result<PathBuf, String> {
    if let Some(path) = explicit {
        return validate_executable(path);
    }

    if let Some(path) = env::var_os("BLENDER_EXE") {
        let candidate = PathBuf::from(path);
        if candidate.is_file() {
            return Ok(candidate);
        }
    }

    let executable_names: &[&str] = if cfg!(windows) {
        &["blender.exe", "blender"]
    } else {
        &["blender"]
    };

    if let Some(path_var) = env::var_os("PATH") {
        for directory in env::split_paths(&path_var) {
            for name in executable_names {
                let candidate = directory.join(name);
                if candidate.is_file() {
                    return Ok(candidate);
                }
            }
        }
    }

    if cfg!(windows) {
        if let Some(program_files) = env::var_os("ProgramFiles") {
            let root = PathBuf::from(program_files).join("Blender Foundation");
            if let Ok(entries) = fs::read_dir(root) {
                let mut candidates: Vec<PathBuf> = entries
                    .filter_map(|entry| entry.ok())
                    .map(|entry| entry.path().join("blender.exe"))
                    .filter(|path| path.is_file())
                    .collect();
                candidates.sort();
                candidates.reverse();
                if let Some(path) = candidates.into_iter().next() {
                    return Ok(path);
                }
            }
        }
    } else if cfg!(target_os = "macos") {
        let candidate = PathBuf::from("/Applications/Blender.app/Contents/MacOS/Blender");
        if candidate.is_file() {
            return Ok(candidate);
        }
    } else {
        for candidate in ["/usr/bin/blender", "/usr/local/bin/blender", "/snap/bin/blender"] {
            let path = PathBuf::from(candidate);
            if path.is_file() {
                return Ok(path);
            }
        }
    }

    Err("Blender was not found. Set BLENDER_EXE, add Blender to PATH, or pass --blender <path>.".to_string())
}

fn validate_executable(path: &Path) -> Result<PathBuf, String> {
    if path.is_file() {
        Ok(path.to_path_buf())
    } else {
        Err(format!("Blender executable does not exist: {}", path.display()))
    }
}

fn write_log(path: &Path, output: &Output) -> Result<(), String> {
    if let Some(parent) = path.parent() {
        if !parent.as_os_str().is_empty() {
            fs::create_dir_all(parent)
                .map_err(|error| format!("could not create log directory {}: {error}", parent.display()))?;
        }
    }
    let mut file = File::create(path)
        .map_err(|error| format!("could not create log {}: {error}", path.display()))?;
    file.write_all(b"=== STDOUT ===\n")
        .and_then(|_| file.write_all(&output.stdout))
        .and_then(|_| file.write_all(b"\n=== STDERR ===\n"))
        .and_then(|_| file.write_all(&output.stderr))
        .map_err(|error| format!("could not write log {}: {error}", path.display()))
}

fn print_output(output: &Output) {
    if !output.stdout.is_empty() {
        print!("{}", String::from_utf8_lossy(&output.stdout));
    }
    if !output.stderr.is_empty() {
        eprint!("{}", String::from_utf8_lossy(&output.stderr));
    }
}

fn status_text(output: &Output) -> String {
    output
        .status
        .code()
        .map(|code| format!("exit code {code}"))
        .unwrap_or_else(|| "termination without an exit code".to_string())
}

fn print_help() {
    println!(r#"Blender Design Studio controller

Usage:
  blender-controller locate
  blender-controller version
  blender-controller run --script <path> --output-dir <path> [options]
  blender-controller inspect --script <path> --blend <path> --output-dir <path> [options]

Options:
  --blender <path>       Blender executable (otherwise auto-discover)
  --blend <path>         Load existing .blend; do not factory-reset
  --expect <path>        Verify expected output (required for run; repeatable)
  --log <path>           Log path (default: output-dir/blender-controller.log)
  --python-arg <value>   Append an argument to the Blender Python script (repeatable)
  --                    Pass remaining arguments directly to the Python script

New scenes use --factory-startup. All runs use --background, --disable-autoexec,
and --python-exit-code 1. The controller does not perform interchange exports."#);
}
