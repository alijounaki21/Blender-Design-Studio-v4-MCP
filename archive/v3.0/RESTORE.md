# Restore Blender Design Studio v3.0

This is the complete Blender Design Studio project package: OpenCode instructions, modular playbooks, Rust controller source, and Blender Python toolkit.

## Restore to the Windows workspace

1. Extract the ZIP into a folder of your choice.
2. Confirm the extracted project folder contains the files listed below.
3. Open PowerShell and run:

   ```powershell
   cd "<path-to-your-Blender-Design-Studio-v3-folder>"
   Get-ChildItem
   ```

4. Confirm these entries exist: `AGENTS.md`, `README.md`, `CHANGELOG.md`, `archive`, `blender_toolkit`, `playbooks`, `rust-controller`, and `scripts`.
5. Build the Rust controller using the PowerShell 5.1-compatible helper. It discovers the installed MSVC and Windows SDK paths and changes environment variables only in the current PowerShell process:

   ```powershell
   .\scripts\build-controller.ps1
   ```

   Alternatively, if your terminal is already configured for the MSVC x64 toolchain, run:

   ```powershell
   cargo build --release --manifest-path .\rust-controller\Cargo.toml
   ```

6. Verify the controller's documented CLI:

   ```powershell
   .\rust-controller\target\release\blender-controller.exe --help
   .\rust-controller\target\release\blender-controller.exe locate
   .\rust-controller\target\release\blender-controller.exe version
   ```

7. Start OpenCode from this project root:

   ```powershell
   opencode
   ```

## Important architecture and operating rules

- OpenCode + the configured model provide reasoning and task planning.
- Rust is a process/orchestration controller. It launches Blender, captures logs, checks exit codes, and verifies requested output files. It does not author Blender geometry.
- Blender's bundled Python and `bpy` remain responsible for scene creation, geometry, materials, cameras, animation, rendering, validation and `.blend` saving.
- The root `AGENTS.md` is intentionally concise. Load relevant nested playbooks as needed; do not replace it with a duplicated all-in-one instruction file, because that undermines the balanced token/context optimization.
- The complete original v2.0 instructions are preserved at `archive/AGENTS-v2.0-original.md`; v3.0 requirements are organized across the root instructions and `playbooks/`.
- Automatic interchange-format exports are disabled. Do not export FBX, OBJ, STL, glTF/GLB, USD or similar formats. The user exports manually in Blender. Saving `.blend` and requested preview renders remains expected.
- No compiled `.exe`, Blender installation, OpenCode configuration, model credentials, or machine-specific settings are included. Build the controller on the target PC using the installed Rust/MSVC toolchain.

## First smoke test

After building and confirming Blender is found, test the controller's `locate` and `version` commands. Then run a small, disposable Blender test project before using it for important production work. Follow `playbooks/execution/controller/AGENTS.md` for the exact CLI contract and `playbooks/production/AGENTS.md` for acceptance gates.
