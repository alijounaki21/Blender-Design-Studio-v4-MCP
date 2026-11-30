# BDS v4.0 — Skill Index and Task Router

This is the navigation layer. Keep the root `AGENTS.md` compact; load only the modules selected below. The index is not a replacement for specialist playbooks.

## 1. First classify the request

| Task class | Typical request | First action | Execution route |
|---|---|---|---|
| Inspect / diagnose | Describe scene, find errors, check materials | `blender.status`, then `scene.summary` | MCP read-only |
| Small interactive edit | Move/rename objects, add a modifier, adjust camera | Inspect scene and tool schemas | MCP; batch related changes |
| Procedural model / custom logic | Complex machine, exact custom topology, parametric system | Plan script and component interfaces | Rust CLI + `bpy`; MCP for live inspection if useful |
| Material / camera / lighting iteration | Tune PBR values, frame or light an existing scene | Inspect existing objects and settings | MCP if supported; CLI for custom calculations |
| Animation / rigging | Build or revise motion, rig, NLA | Approve static design first | CLI for reproducible staged work; MCP for supported live edits |
| Final render / validation | Render deliverables and inspect | Use production acceptance plan | CLI for deterministic render/validation; MCP for interactive preview where suitable |
| Troubleshooting | MCP disconnected, tool error, Blender API failure | Identify failing layer before changing config | Read-only diagnostics first |
| Performance benchmark | Compare v3 and v4 | Freeze task, machine, versions and quality criteria | Repeatable paired runs |

## 2. Required playbook routing

`playbooks/production/AGENTS.md` applies to every deliverable-producing task.

| Task content | Load these modules |
|---|---|
| Any production task | `production` |
| Product, machine, industrial, architectural or hard-surface modeling | `geometry`, `art-direction` |
| Camera, framing, composition, lighting | `camera-lighting`, `art-direction` |
| PBR, shader graphs, texture work | `materials` |
| Motion, keyframes, rigging, NLA | `animation` plus relevant geometry/camera/material modules |
| Live Blender connection or typed operations | `execution/mcp` |
| Headless build, custom Python, Rust launcher | `execution`, `execution/controller` |
| Windows / PowerShell | `execution/windows` |

For a cross-discipline project, load all applicable modules, but not unrelated ones. Do not read the archive unless investigating a historical rule or migration.

## 3. Execution route decision

### Route A — MCP interactive

Choose when the Blender GUI is open, the bridge is connected, and the needed operation exists in the live typed tool list. Start with `blender.status` and `scene.summary`. Use typed operations and batches; do not assume the MCP server can execute Python.

### Route B — Rust CLI + Blender Python

Choose when the job requires custom `bpy` code, algorithms or loops not exposed as typed MCP operations; repeatable headless builds; clean-process validation; long renders; or project-local scripts. Use `rust-controller/` when its executable is available. Read `execution/controller` and (on Windows) `execution/windows`.

### Route C — Controlled hybrid

Use MCP to inspect the live scene and gather state; use a versioned project copy and Rust CLI to run a deterministic custom build or validation; then open the saved revision in Blender and use MCP for read-only inspection or supported finishing operations. Keep one writer per `.blend` file. Do not let GUI MCP edits and a background CLI build overwrite the same file concurrently.

## 4. MCP category loading matrix

The upstream v0.1.0 server starts with `core` and can load categories on demand through `tools.categories.enable`. Category names are exact; discover them with `tools.categories.list` rather than guessing.

| Work needed | Candidate categories to enable |
|---|---|
| Read-only scene check | `core` only |
| Object / collection changes | `scene` |
| Mesh creation/editing | `scene`, `mesh`, optionally `modifiers` |
| Materials | `materials`; add `shader_nodes` only for explicit node-graph work |
| Camera and lights | `camera`, `lights` |
| Preview / final render via MCP | `render` |
| Geometry Nodes | `geometry_nodes`, plus `scene` as needed |
| Animation | `animation`; add `rigging` or `rig_diagnostics` only when needed |
| UVs / texture maps | `uv_texture`; add `materials`/`shader_nodes` as needed |
| Multi-step prebuilt workflows | `workflows` |
| Cleanup / scene hygiene | `utilities` |
| External assets | `assets` only after explicit user authorization |
| Interchange export | `import_export` only after explicit user request; automatic export remains prohibited |

Enable the smallest useful set. Disable categories when their work is complete. Do not enable all 18 categories merely to discover what exists.

## 5. Task planning template

Before execution, write a compact plan in the project README or task notes:

1. Objective and acceptance criteria.
2. Reference evidence and assumptions (distinguish observed from assumed).
3. Component inventory and assembly relationships.
4. Scale / units / coordinate convention.
5. Materials, camera, lighting and intended visual hierarchy.
6. Execution route and why it fits the task.
7. Preview checkpoints and validation gates.
8. Deliverables and exclusions.

Do not over-plan a simple task. For a small edit, a short checklist is enough.

## 6. Complexity tiers

- **T0 — Read-only:** status, summary, inspection. No scene mutations.
- **T1 — Local edit:** a few well-scoped typed operations. Use one batch where appropriate.
- **T2 — Assembly / scene build:** structured plan, reusable helpers, preview gate and validation. Prefer CLI + `bpy` when custom geometry is central.
- **T3 — Production / animation:** staged static approval, animation only after static gate, sample frames and explicit full-render approval.

Tier does not lower quality requirements. It only controls planning and execution overhead.
