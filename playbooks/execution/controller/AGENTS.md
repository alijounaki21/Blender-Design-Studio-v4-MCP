# Rust Blender controller

Use `rust-controller/` as an optional dependency-free CLI for deterministic Blender process orchestration—not for modeling, shading, camera work, animation or rendering logic. Blender's scene API remains Python `bpy`.

- Build only with user approval and an installed Rust toolchain: `cargo build --release --manifest-path rust-controller/Cargo.toml`. Do not install Rust or alter PATH without permission.
- `blender-controller locate` discovers Blender; `version` runs `blender --version`.
- `run --script <absolute-path> --output-dir <approved-project-dir> --expect <output> [--blender <path>] [--blend <existing.blend>]` builds/edits. At least one `--expect` is required; repeat it for every required nonempty output. Relative expected paths resolve inside output-dir. `--python-arg <value>` appends Python-script args.
- New scenes use factory startup. For edits, pass `--blend`; it loads the saved scene without factory reset. `inspect` requires `--blend` and runs a read-only inspection script without injecting build-script `--output-dir` arguments.
- The controller uses background mode, `--disable-autoexec` and `--python-exit-code 1` before `--python`; it captures stdout/stderr to a log, checks process status and optionally verifies named outputs. Default log: `output-dir/blender-controller.log`.
- If unavailable, use direct CLI commands in the Windows module (on Windows) or adapt them to the active shell. The Rust controller may launch Blender; generated `bpy` scripts still must not call subprocesses, shell commands, network or arbitrary filesystem operations.

See `rust-controller/README.md` for CLI syntax. It does not perform interchange exports.
