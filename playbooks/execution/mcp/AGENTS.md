# Rust Blender MCP — execution playbook

Load this playbook when connecting to or operating Blender through the `blender-rust` OpenCode MCP server. Also read `MCP_PROTOCOL.md` for the complete local protocol and safety contract.

## Preconditions

- OpenCode MCP entry `blender-rust` is connected.
- Blender is running with Blender MCP Bridge enabled and connected from the viewport MCP tab.
- Call `blender.status`; require `status.connected == true` and verify the reported Blender/add-on versions.
- Call `scene.summary` before making changes. Record scene identity, counts, active camera, render engine and frame range.
- The local profile uses Blender 5.3.0 and bridge 0.1.0; this Blender version is beyond the upstream release's explicitly listed test versions (4.2 and 5.1), so start with read-only smoke checks.

## Tool discovery

- Begin with core tools only. Use `tools.categories.list` to inspect supported categories.
- Enable only the needed category with `tools.categories.enable`; inspect the live schema before calling unfamiliar operations.
- Disable unneeded categories after the task. Do not use eager mode by default.
- Do not assume a tool exists because a different MCP server or Blender add-on exposes it.

## Operation strategy

- Prefer high-level typed workflows when they meet the brief, such as PBR material creation, three-point lighting or studio setup. Inspect the resulting objects/materials/settings.
- Prefer a single `batch.execute` for independent, well-specified operations. Use `STOP_ON_ERROR` unless verified atomic rollback is needed.
- Use `ATOMIC` only for supported in-file mutations with the interactive Blender undo stack. Do not put render, export, asset download or other external side effects in an atomic batch.
- Use returned object IDs and typed result references when available. Do not guess object IDs, enum values, node sockets or modifier property names.
- After mutation, inspect the changed objects, scene statistics/revision and preview. A successful tool call is not a quality pass.

## Route to CLI when necessary

The v0.1.0 MCP server intentionally has no arbitrary Python execution endpoint. If a task needs custom `bpy` logic, procedural loops, unsupported operators, project-local validators, a deterministic headless build or a long render, switch to the existing Rust CLI controller and Blender Python workflow. Read `execution/controller/AGENTS.md` and `execution/windows/AGENTS.md` as applicable.

For a hybrid workflow, inspect via MCP, run the custom build against a versioned copy using CLI, then load/reopen that revision for MCP inspection. Never allow the GUI and background process to write the same `.blend` concurrently.

## Safety

- Treat tool annotations as meaningful: READ, WRITE and EXTERNAL_SIDE_EFFECT.
- Never clear/delete a scene or overwrite a source file without explicit authorization.
- Keep asset tools disabled unless the user explicitly approves external asset use and network access.
- Do not call `io.export` unless the user explicitly requests an interchange export; the BDS no-automatic-export rule still applies.
- Do not launch expensive renders or animation jobs without the approval required by the production playbook.

## Completion

Report whether the OpenCode MCP server is connected and whether the Blender bridge itself is connected. Report the tool categories used, batch/call counts if known, scene changes, artifacts, errors and validation status. Separate objective validation from visual review.
