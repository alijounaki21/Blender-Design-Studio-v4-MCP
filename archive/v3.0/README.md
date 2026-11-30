# Blender Design Studio v3.0

**Architecture:** OpenCode + DeepSeek for reasoning, Blender Python (`bpy`) for scene work, optional Rust CLI for repeatable process orchestration.

**Optimization target:** balanced token use and execution efficiency without reducing the v2.0 production, geometry, camera, material, animation, safety or visual-quality requirements.

## What changed

- Reorganized the v2.0 guidance into a concise root `AGENTS.md` and task-specific nested playbooks. The original v2.0 file is preserved unchanged in `archive/AGENTS-v2.0-original.md`.
- Retained all substantive v2.0 requirements in the root file or the corresponding playbook.
- Added a small reusable Python toolkit for repeated scene, camera, material, render-setting and validation operations.
- Added a dependency-free Rust controller for Blender discovery, process execution, logs, exit codes and optional output-file checks.
- Added an explicit no-automatic-export rule: the agent saves `.blend` and requested renders; the user performs FBX/OBJ/STL/glTF/USD exports manually inside Blender.
- No Blender, Rust compiler, Python packages or system configuration are installed or changed by this package.

## Folder map

```text
Blender-Design-Studio-v3/
├── AGENTS.md
├── README.md
├── CHANGELOG.md
├── archive/
│   └── AGENTS-v2.0-original.md
├── playbooks/
│   ├── production/AGENTS.md
│   ├── geometry/AGENTS.md
│   ├── camera-lighting/AGENTS.md
│   ├── materials/AGENTS.md
│   ├── animation/AGENTS.md
│   ├── art-direction/AGENTS.md
│   └── execution/
│       ├── AGENTS.md
│       ├── controller/AGENTS.md
│       └── windows/AGENTS.md
├── scripts/
│   └── build-controller.ps1
├── blender_toolkit/
│   ├── __init__.py
│   ├── scene.py
│   ├── camera.py
│   ├── materials.py
│   ├── rendering.py
│   ├── validation.py
│   └── reporting.py
└── rust-controller/
    ├── Cargo.toml
    ├── README.md
    └── src/main.rs
```

## Installation/use in OpenCode

1. Back up your existing skill/workspace `AGENTS.md` before changing anything.
2. Copy the contents of this package into the Blender project workspace where you want the agent instructions to apply. Keep the root `AGENTS.md` at that workspace root and preserve the `playbooks/`, `blender_toolkit/` and `rust-controller/` folders beside it.
3. Do not add all playbooks to `opencode.json`'s always-loaded `instructions` list. The root file points the agent to the relevant nested `AGENTS.md` only when needed. This avoids loading every detailed playbook for every request.
4. Start a new OpenCode session after installation or instruction changes.
5. The Rust controller is optional until built. On Windows PowerShell 5.1, use the included MSVC/Windows SDK discovery helper:

   ```powershell
   .\scripts\build-controller.ps1
   ```

   If the terminal is already configured for the MSVC x64 toolchain, the direct Cargo command is also available:

   ```powershell
   cargo build --release --manifest-path .\rust-controller\Cargo.toml
   ```

   The executable will be under `rust-controller\target\release\blender-controller.exe` on Windows or `rust-controller/target/release/blender-controller` on Linux/macOS.
6. If you do not build the Rust controller, the skill falls back to the direct Blender CLI commands in `playbooks/execution/AGENTS.md`.

## Rust controller examples

From the workspace root:

```powershell
# Find Blender using BLENDER_EXE, PATH or standard install locations
.\rust-controller\target\release\blender-controller.exe locate

# Check the Blender version
.\rust-controller\target\release\blender-controller.exe version

# Build a new scene and verify the expected files
.\rust-controller\target\release\blender-controller.exe run `
  --script .\project\build_scene.py `
  --output-dir .\project `
  --expect scene.blend `
  --expect preview.png

# Edit an existing project without factory-resetting it
.\rust-controller\target\release\blender-controller.exe run `
  --script .\project\build_scene.py `
  --output-dir .\project\revision-02 `
  --blend .\project\scene.blend `
  --expect scene.blend
```

The controller passes `--output-dir` to the Blender Python script. Additional script arguments can be passed with repeated `--python-arg <value>` options. The log defaults to `blender-controller.log` in the project output directory. Relative `--expect` paths are resolved against that directory.

## Python toolkit

The toolkit is designed to be imported by Blender's bundled Python. In a project build script, add the workspace root to `sys.path` if needed, then import the specific helpers. Example:

```python
from blender_toolkit.camera import aim_camera, camera_frame_report
from blender_toolkit.materials import set_principled_input
from blender_toolkit.validation import validate_scene, verify_png
from blender_toolkit.reporting import write_quality_report
```

Do not assume a helper is suitable without inspecting its arguments and behavior. These helpers are reusable starting points, not a replacement for scene-specific checks or visual review.

## Performance model

- **Token efficiency:** the original v2.0 file is 4,014 words; the v3.0 root file is 533 words. The full v3.0 root plus all nested playbooks is about 3,950 words, but OpenCode adds nested playbooks only as the agent explores/reads the relevant areas. These are word counts, not a model-token benchmark.
- **Code efficiency:** reusable helpers avoid repeatedly generating the same utility code.
- **Process efficiency:** Rust handles process launching, log capture, exit codes and output checks; it does not attempt to replace Blender's Python API.
- **Render efficiency:** draft/review/final profiles reduce wasted preview work. The final settings are restored and saved separately.
- **Quality:** no acceptance gate is removed. Speed improvements must come from avoiding repeated work, not skipping verification.

## Important limitations

- Rust is not a Blender scene-authoring replacement. `bpy` work remains Python.
- Rust cannot make DeepSeek inference itself faster; reduced context, fewer redundant tool calls and faster local orchestration are the relevant levers.
- The controller and toolkit have not been tested against your local Blender installation or Windows environment. Test on a copied project first.
- The Rust source has not been compiled in this authoring environment because Cargo/rustc were unavailable. The controller uses only the Rust standard library; build and check it locally with Cargo before relying on it.
- This package does not automatically export external formats and does not alter Blender preferences, OpenCode configuration, model settings or installed skills.
