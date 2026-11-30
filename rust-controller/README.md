# Blender Controller

A small Rust standard-library CLI that launches Blender in background mode, captures logs, checks process exit status and optionally verifies expected output files. It does not create geometry, render by itself, access the network, or export interchange formats.

## Build

```powershell
cargo build --release --manifest-path .\rust-controller\Cargo.toml
```

## Commands

```text
blender-controller locate
blender-controller version
blender-controller run --script <path> --output-dir <path> [--blender <path>] [--blend <path>] [--expect <path>]... [--log <path>] [--python-arg <value>]...
blender-controller inspect --script <path> --blend <path> --output-dir <path> [--blender <path>] [--expect <path>]...
```

- `locate` searches `BLENDER_EXE`, PATH and common installation locations.
- `version` runs `blender --version`.
- `run` uses factory startup for a new scene. Supplying `--blend` loads an existing project and does not factory-reset it.
- `inspect` requires `--blend` and is intended for read-only inspection scripts; it does not inject build-script arguments.
- For `run`, `--output-dir` is created if needed and passed to the Python script as `--output-dir <path>` after Blender's `--` separator. For `inspect`, the directory is used for logs and relative expected outputs only.
- `run` requires at least one `--expect`; repeat it for every output that must exist and be nonempty. Relative expected paths are resolved from `--output-dir`. `inspect` may omit it.
- Logs default to `<output-dir>/blender-controller.log`.

Blender is always launched with `--background`, `--disable-autoexec` and `--python-exit-code 1`. The controller never adds `--enable-autoexec`.
