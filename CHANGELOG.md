# Changelog

## v4.0 — MCP edition and performance architecture

- Added a task-routing index to load only relevant playbooks and MCP categories.
- Added Rust Blender MCP v0.1.0 execution protocol, connection checks, lazy tool-loading rules, batching guidance and safety boundaries.
- Added a hybrid route: typed interactive MCP for supported live operations; existing Rust CLI + Blender `bpy` for custom procedural scripts and deterministic headless builds.
- Added BDS-IEI performance measurement methodology for model tokens, tool schemas, MCP calls/batches, process timings, render timings, validation and rework.
- Added a proposed 100-point quality rubric with mandatory hard gates and non-regression rules.
- Added the historical TEM v3 baseline using only values present in the user-provided report; unknown metrics remain unmeasured.
- Preserved v3 playbooks, toolkit and Rust CLI source unchanged; archived v3 root documents.
- Kept the no-automatic-interchange-export policy and all original production safety/quality requirements.

## v3.0 — balanced Rust + Python architecture

- Archived in `archive/v3.0/`; see its original changelog.
