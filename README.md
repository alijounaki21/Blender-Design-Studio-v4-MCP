# Blender Design Studio v4.0 — MCP Edition

**Owner & developer:** [Ali Jounaki](https://github.com/alijounaki21) (`@alijounaki21`)

**Architecture:** OpenCode + DeepSeek for reasoning; Rust Blender MCP for typed interactive operations; Blender Python (`bpy`) for custom scene authoring; the existing Rust CLI controller for deterministic process orchestration; the v3 toolkit and playbooks for reusable engineering and visual-quality rules.

**Primary objective:** preserve v3 design intelligence and hard quality gates while reducing avoidable context loading, MCP round trips, process launches, repeated code and rework. No quality gate is removed for speed.

## What is new in v4.0

- Adds `SKILL_INDEX.md` as a task router and conditional playbook loader.
- Adds `MCP_PROTOCOL.md` and `playbooks/execution/mcp/AGENTS.md` for the Rust Blender MCP v0.1.0 integration.
- Adds `PERFORMANCE_INDEX.md` for token, tool-call, process, render and rework measurements.
- Adds `QUALITY_BENCHMARK.md` with a proposed 100-point rubric and hard non-regression gates.
- Adds the historical TEM v3 timing baseline from the project completion report; unknown token and quality-score values remain unmeasured.
- Adds an OpenCode MCP config reference and first-run read-only prompt.
- Preserves v3 geometry, camera, materials, animation, art-direction, production, execution playbooks, Python toolkit and Rust CLI source. The original v3 root documents are archived under `archive/v3.0/`; the v2 original remains under `archive/`.

## Architecture

```text
OpenCode + DeepSeek
  ├── Rust Blender MCP (interactive typed operations)
  │     └── Blender MCP Bridge → running Blender GUI → bpy
  └── Rust CLI controller (deterministic process launcher)
        └── Blender background process → project build/inspect scripts → bpy

Shared design rules: playbooks/ + blender_toolkit/
Shared acceptance: production playbook + QUALITY_BENCHMARK.md
Shared measurement: PERFORMANCE_INDEX.md + benchmarks/
```

MCP and CLI are complementary, not interchangeable. The Rust MCP v0.1.0 intentionally does not expose arbitrary Python execution. Custom procedural builds and validators remain in Blender Python and are launched through the Rust CLI controller. Do not let the GUI MCP session and a background process write the same `.blend` concurrently.

## Package structure

```text
Blender-Design-Studio-v4-MCP/
├── AGENTS.md
├── SKILL_INDEX.md
├── MCP_PROTOCOL.md
├── PERFORMANCE_INDEX.md
├── QUALITY_BENCHMARK.md
├── FIRST_RUN_PROMPT.md
├── UPSTREAM_MCP_REFERENCE.md
├── opencode.mcp.example.json
├── README.md
├── CHANGELOG.md
├── RESTORE.md
├── LICENSE
├── THIRD_PARTY_NOTICES.md
├── archive/
│   ├── AGENTS-v2.0-original.md
│   └── v3.0/                 # previous v3 root documents
├── playbooks/                # v3 modules retained; adds execution/mcp
├── blender_toolkit/          # v3 toolkit retained
├── rust-controller/          # v3 controller source retained
├── projects/                 # METALLURGY_LABORATORY example project
├── scripts/                  # v3 build helper + v4 verifier
└── benchmarks/
    ├── BASELINE_TEM_V3.md
    └── benchmark-template.csv
```

## Install as a separate workspace (recommended)

Do not overwrite v3.0. Extract this ZIP as a sibling folder:

`<path-to-workspace>\Blender-Design-Studio-v4-MCP`

Then:

1. Open PowerShell in the extracted repository folder.
2. Run `.\scripts\verify-v4-package.ps1` (the verifier is read-only).
3. Copy `opencode.mcp.example.json` to `opencode.json` (or merge its `mcp.servers.blender-rust` entry into an existing project config). Replace the placeholder executable path. Preserve any other MCP servers/settings. For the documented v0.1.0 setup, keep `protocol` set to `legacy`; re-check the upstream documentation when changing MCP server versions.
4. Confirm `opencode mcp list` shows `blender-rust connected`.
5. Open Blender 5.3, open the 3D Viewport MCP tab and click **Connect**.
6. Start OpenCode from this new workspace root: `opencode`.
7. Paste the read-only prompt from `FIRST_RUN_PROMPT.md`. The first test must call `blender.status` and `scene.summary` without modifying the scene.
8. If the Rust CLI controller is needed in this workspace, build it with `.\scripts\build-controller.ps1`. The MCP server itself does not require compiling Rust; the CLI controller is a separate component.

### Important connection distinction

`opencode mcp list` showing `blender-rust connected` verifies the OpenCode↔Rust MCP stdio connection. It does **not** prove Blender is connected. The authoritative bridge check is `blender.status` with `status.connected: true`.

### MCP configuration

The example uses a placeholder Windows executable path, loopback host/port, lazy `core` startup category and `protocol: legacy`. Replace the placeholder with the path to your locally installed MCP executable. It is a merge reference, not a replacement for your complete OpenCode configuration. The MCP executable and Blender extension are not bundled with this repository. See `MCP_PROTOCOL.md`.

## Execution route selection

- **MCP interactive:** inspect and modify the live Blender scene with typed operations when the needed tool exists.
- **Rust CLI + bpy:** use for custom Python, procedural geometry, deterministic headless builds, clean-process validation and longer production renders.
- **Hybrid:** inspect through MCP, build against a versioned copy with CLI/bpy, then reopen and inspect the result. One writer per `.blend` at a time.

See `SKILL_INDEX.md` for task routing and category selection.

## Quality and performance

- `playbooks/production/AGENTS.md` remains mandatory for production work.
- `QUALITY_BENCHMARK.md` adds a score, but all original hard gates remain mandatory.
- `PERFORMANCE_INDEX.md` measures input/output tokens, tool-schema estimates, MCP calls/batches, process launches, construction, save, render, validation, retries and quality separately.
- `benchmarks/BASELINE_TEM_V3.md` contains the historical TEM timings from the original v3 completion report. Input/output token counts and a numeric quality score were not measured in v3; they must not be invented.
- The upstream MCP project reports 10.4× batch throughput for one specific 100-transform benchmark on its test machine. This is not a guaranteed scene-build or render speedup. Measure this workstation with controlled repeated runs.

## Compatibility and limitations

- Installed MCP release: v0.1.0; installed Blender extension: v0.1.0.
- Blender 5.3.0 was used for the supplied example. Upstream states Blender 4.2+ and lists 4.2/5.1 as tested; run the local read-only smoke test before relying on Blender 5.3 for production.
- MCP is typed and has no arbitrary Python, shell or generic `bpy` endpoint. Use CLI + `bpy` for custom code.
- Upstream MCP supports one connected Blender bridge at a time.
- External asset tools can access Poly Haven/Sketchfab; keep disabled without user approval.
- MCP supports import/export operations, but BDS does not automatically export interchange formats. Explicit user request is required.
- This package does not install software, modify Blender preferences, change model settings, access credentials or alter global OpenCode configuration.

## Preserved v3 capabilities

All v3 specialized playbooks, `blender_toolkit/`, `rust-controller/` source and `scripts/build-controller.ps1` are included. The v3 root documents are archived. The v3 controller remains an optional process launcher/verifier; Python `bpy` remains the scene-authoring layer.


## License

Original Blender Design Studio materials in this repository are released under
the MIT License. Copyright (c) 2026 Ali Jounaki. See [`LICENSE`](LICENSE) for
the complete license text. Third-party software and components retain their
respective licenses and are not relicensed by this notice; see
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
