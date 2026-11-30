# Rust Blender MCP Protocol — BDS v4.0

## 1. What is connected to what

The Rust Blender MCP server is a local stdio MCP process launched by OpenCode. The Blender extension is a separate client that connects to the Rust server over loopback TCP at `127.0.0.1:9877` by default.

There are two separate links:

1. **OpenCode ↔ Rust MCP:** verified by `opencode mcp list` showing `blender-rust connected`.
2. **Rust MCP ↔ Blender extension:** verified by calling `blender.status` and checking `status.connected == true`, plus a valid Blender version/session.

A connected OpenCode MCP process does not prove that Blender is connected. Never skip the `blender.status` check.

## 2. Reference installation profile

- MCP release: `rust-blender-mcp` v0.1.0.
- Binary: install the Rust Blender MCP executable separately; set its local path in `opencode.json` using `opencode.mcp.example.json` as a template.
- Blender: 5.3.0 was used for the supplied example project.
- Extension version: 0.1.0 for the documented example setup.
- Host/port: `127.0.0.1:9877`.
- OpenCode server name: `blender-rust`.
- OpenCode protocol: `legacy` for the documented v0.1.0 setup; verify compatibility when upgrading.
- Startup categories: `core` only.

The upstream release says Blender 4.2 LTS and newer, and lists 4.2 and 5.1 as tested versions. Blender 5.3 is newer than the explicitly listed test matrix; verify it with a read-only smoke test before production reliance.

## 3. OpenCode configuration reference

Copy `opencode.mcp.example.json` to `opencode.json`, replace the placeholder executable path, or merge the `mcp.servers.blender-rust` entry into an existing project-level `opencode.json`; do not replace unrelated server entries or user settings. Keep `protocol: "legacy"` for the documented v0.1.0 configuration; verify the correct setting for other server versions.

The environment defaults should remain:

- `BLENDER_MCP_HOST=127.0.0.1`
- `BLENDER_MCP_PORT=9877`
- `BLENDER_MCP_CATEGORIES=core`
- `BLENDER_MCP_LOG=info`
- Leave `BLENDER_MCP_EAGER_TOOLS` unset unless diagnosing a client that does not refresh tool lists after category changes.

Never bind to a public interface or set remote access for this local workflow.

## 4. Connection handshake — read-only first

1. Ensure Blender is open and the Blender MCP Bridge extension is enabled.
2. In a Blender 3D Viewport, press `N`, open the MCP tab and press **Connect** (or **Reconnect**).
3. In OpenCode, verify `opencode mcp list` reports `blender-rust connected`.
4. Call `blender.status`. Require `status.connected: true`; record Blender version, add-on version, address and session information.
5. Call `scene.summary`. Record scene name, object counts, collections, active camera, render engine and frame range.
6. Call `tools.categories.list`. Do not mutate the scene during this handshake.

If `status.connected` is false, stop. Check Blender is running, extension enabled, host/port match, and Connect was clicked. Do not reinstall or alter firewall/system settings unless diagnostics establish that need and the user approves.

## 5. Lazy tool loading and context discipline

The v0.1.0 server exposes 247 typed tools across 18 categories, but only 10 core tools are registered at startup. Core includes `scene.summary`, `object.list`, `object.get`, `selection.get`, `blender.status`, `blender.capabilities`, category list/enable/disable, and `batch.execute`.

Enable categories through `tools.categories.enable` only after confirming the task needs them. Disable them when finished. The exact schemas exposed by the running server are authoritative; inspect them rather than inventing argument shapes.

Do not set `BLENDER_MCP_EAGER_TOOLS=1` by default. Use it only as a diagnostic fallback if category refresh notifications are not reaching the client, and disclose the large context cost before enabling it.

## 6. Batching rules

- Batch independent operations when the tool schema supports it; this reduces request/response overhead.
- Use `STOP_ON_ERROR` for ordered or mixed operations unless a verified rollback is specifically required.
- Use `ATOMIC` only for supported `.blend` mutations when Blender's UI/undo stack is available. The upstream implementation does not treat render/export/download side effects as rollback-safe and refuses them in atomic batches. Atomic batches are unavailable in background mode.
- Use typed `result_of` references for dependencies between steps; do not interpolate returned names/IDs into strings when typed references are supported.
- Prefer stable object IDs from tool results over names after objects may be renamed.
- After a batch, inspect the relevant objects and scene revision. A successful batch response is not visual acceptance.

## 7. What MCP can and cannot do

MCP provides typed operations for scene/object/collection work, mesh editing, modifiers, materials, shader nodes, Geometry Nodes, UVs, lights, cameras, rendering, animation, rigging, diagnostics, assets, utilities and workflows, subject to the enabled categories and the connected Blender build's capabilities.

The v0.1.0 server deliberately exposes **no** arbitrary Python execution, `run_script`, shell or general `bpy` expression endpoint. Do not claim that it can execute a custom `build_scene.py`.

Use the Rust CLI controller plus Blender's bundled Python for custom procedural code, algorithms, project-local validation scripts, deterministic headless work and anything outside the typed MCP operation set.

## 8. Side effects and safety

- Read tool descriptions and annotations. Distinguish READ, WRITE and EXTERNAL_SIDE_EFFECT operations.
- Do not delete scene contents, overwrite project files, download assets, import unknown files, render expensive jobs or export interchange formats without the applicable user authorization.
- Keep `assets` disabled unless the user authorizes network-based asset search/download. The upstream asset tools may contact Poly Haven or Sketchfab.
- The MCP server's typed operation set reduces arbitrary-code exposure; it is not a security sandbox and does not override OpenCode permissions.
- No automatic FBX/OBJ/STL/glTF/GLB/USD export. The existing BDS no-automatic-export rule remains in force.

## 9. Recovery and troubleshooting

| Symptom | Interpretation | First checks |
|---|---|---|
| `opencode mcp list` shows failed | OpenCode cannot initialize the local MCP process | executable path, config JSON, stderr/log, `protocol: legacy` |
| OpenCode shows connected, `blender.status.connected=false` | MCP process is up; Blender bridge is not connected | Blender open, extension enabled, N-panel Connect, host/port 9877 |
| `WinError 10061` | Nothing is accepting the extension's TCP connection | Start/restart OpenCode MCP process, then reconnect from Blender |
| No tools or stale category list | tool list/category refresh issue | call category list; enable one category; restart/reconnect; only then consider eager mode |
| Tool schema validation error | wrong/missing typed arguments or client/server schema mismatch | inspect exact live schema; do not guess or switch protocol without evidence |
| Blender 5.3 API/capability error | version-specific behavior | check `blender.capabilities`, reduce to a minimal repro, fall back to CLI/bpy if needed |

Do not repeatedly reinstall a working extension when the error identifies a protocol, port or schema issue.
