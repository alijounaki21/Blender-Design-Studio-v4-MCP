# Changelog

## v3.0 — balanced Rust + Python architecture

- Preserved the complete original v2.0 file in `archive/AGENTS-v2.0-original.md`.
- Moved the original production, geometry, camera, shader, animation, art-direction, execution, safety and delivery requirements into focused nested playbooks and the root contract.
- Added reusable Python helpers for scene organization, camera framing diagnostics, explicit Principled socket assignment, temporary preview settings, scene/file checks and quality reports.
- Added a dependency-free Rust CLI for Blender discovery, safe background process invocation, combined log capture, exit-code handling and optional output checks.
- Explicitly disabled automatic FBX/OBJ/STL/glTF/USD and other interchange-format exports. User-managed export inside Blender remains available.
- No original quality gate was intentionally removed or weakened.
