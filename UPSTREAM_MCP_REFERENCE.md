# Upstream Rust Blender MCP reference

Project: https://github.com/melihbozkurt10/rust-blender-mcp
Release installed for this workstation: v0.1.0
Quickstart: https://github.com/melihbozkurt10/rust-blender-mcp/blob/v0.1.0/docs/QUICKSTART.md
Tool catalogue: https://github.com/melihbozkurt10/rust-blender-mcp/blob/v0.1.0/docs/MCP_TOOLS.md
Release page: https://github.com/melihbozkurt10/rust-blender-mcp/releases/tag/v0.1.0
OpenCode MCP documentation: https://opencode.ai/docs/mcp-servers/

Key upstream facts relevant to this package:

- v0.1.0 provides 247 typed tools across 18 categories and has no arbitrary Python/shell/bpy-expression endpoint.
- The default category is `core`; additional categories are enabled lazily.
- The Blender extension connects to `127.0.0.1:9877` by default.
- The upstream release lists Blender 4.2 LTS and 5.1 as tested. It states Blender 4.2 or newer; this workstation's Blender 5.3 still requires a local smoke test.
- The upstream author reports batching speedups for its benchmark workload. These are not guaranteed performance gains for this skill or workstation.
- The upstream repository is Apache-2.0. This BDS package does not redistribute the MCP binary or extension; the user installed those separately.

Re-check upstream documentation and release notes before changing MCP configuration or upgrading the server.
