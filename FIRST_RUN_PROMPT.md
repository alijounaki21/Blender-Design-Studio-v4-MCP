# First-run prompt for OpenCode — Blender Design Studio v4.0

Copy this prompt into a new OpenCode session started from the v4.0 workspace root:

> Read `AGENTS.md`, `SKILL_INDEX.md`, `MCP_PROTOCOL.md` and `playbooks/execution/mcp/AGENTS.md`. Do not modify any files or Blender scene objects yet.
>
> 1. Verify the `blender-rust` MCP server is available.
> 2. Call `blender.status` and report whether the Blender bridge itself is connected. Do not confuse OpenCode's MCP process connection with Blender bridge connection.
> 3. If connected, call `scene.summary` and `tools.categories.list` only. Report Blender version, add-on version, scene name, object counts, active camera, render engine, frame range and available categories.
> 4. Do not enable all categories. Keep the current scene unchanged.
> 5. Check the workspace structure and report any missing v4.0 package files.
> 6. State which production/playbook modules would be loaded for a future task, but do not load unrelated modules now.
> 7. Report any compatibility concern for Blender 5.3 and MCP v0.1.0. Do not claim production readiness from a read-only connection test.

After the read-only test passes, give OpenCode a separate task-specific creative brief. Do not use the first-run prompt as a production brief.
