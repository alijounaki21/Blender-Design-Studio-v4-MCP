# Restore Blender Design Studio v4.0 — MCP Edition

## Recommended Windows restore

1. Keep the existing `Blender-Design-Studio-v3` folder unchanged.
2. Extract `Blender-Design-Studio-v4.0-MCP.zip` into:
   `<path-to-workspace>`
3. Confirm the extracted folder is named `Blender-Design-Studio-v4-MCP`.
4. Open PowerShell:

   ```powershell
   cd "<path-to-your-Blender-Design-Studio-v4-MCP-folder>"
   .\scripts\verify-v4-package.ps1
   ```

5. Merge `opencode.mcp.example.json`'s `mcp.servers.blender-rust` entry into the new workspace's `opencode.json`. Do not replace unrelated settings. Keep `protocol: "legacy"` for the installed v0.1.0 server.
6. Check `opencode mcp list` for `blender-rust connected`.
7. In Blender 5.3, press `N` in the 3D Viewport, open MCP and press **Connect**.
8. Start OpenCode from this folder and run the read-only first-run prompt in `FIRST_RUN_PROMPT.md`.
9. Verify `blender.status.connected == true` before any scene edits.
10. Build the separate Rust CLI controller only if the task needs custom Python/headless execution:

   ```powershell
   .\scripts\build-controller.ps1
   ```

## Architecture

- OpenCode + DeepSeek: reasoning, planning, tool selection and review.
- Rust Blender MCP: typed interactive operations through a persistent bridge to a running Blender GUI.
- Blender extension + `bpy`: applies supported operations inside Blender.
- Rust CLI controller: launches separate Blender background processes, captures logs, checks exit codes and expected outputs.
- Python `bpy`: custom procedural modeling, complex algorithms, validation and rendering.

MCP server connection and Blender bridge connection are separate checks. `opencode mcp list` is not a substitute for `blender.status`.

## Rollback

If v4.0 has an issue, close OpenCode and use the untouched `Blender-Design-Studio-v3` workspace. Do not delete v3. The v4 package is a sibling workspace and can be removed without altering v3, provided no user projects were saved inside it.
