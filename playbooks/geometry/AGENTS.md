# Geometry, modeling and assembly

## Mechanical and hard-surface requirements

- Establish world axes, units, component envelopes, origins and assembly interfaces before detailing. Build connected skids/frames, panels, hinge brackets, pumps, hoses, gauges, fittings and controls appropriate to the brief. Put HMI faces/graphics on visible surfaces; include plausible seams, fasteners, bevels, smooth curves and distinct finishes—not indiscriminate greebles.
- Hollow vessels, tubes, rings, ports and open containers must be genuinely hollow: revolved wall profiles, annular meshes, shell/solidify with verified thickness, or controlled booleans. Inspect cross-sections. Coils must be swept circular/helical curves or meshes, not named cylinders. Pipes/hoses must connect intended ports with coherent elbows; align straight sections to endpoint vectors. Flanges need a bore and functional bolt pattern, not a solid disc covering the opening.
- Use local assembly-root empties with documented pivots. Parent moving parts while preserving world transforms; inspect evaluated transforms. A door that swings on an edge hinge must rotate about that hinge, not its center. For tilt rigs, parent the crucible, lip and associated moving parts to one correct pivot; keep stationary parts fixed. Check axes and clearances visually/numerically. Explode complete subassemblies, not disconnected pieces; avoid double offsets in nested parents. Capture initial transforms/visibility and restore them exactly at reassembly.
- A cutaway requires a deliberate sectioned shell or alternate geometry with visible interior and rim thickness; scaling a solid cylinder is not a cutaway. Preserve the exterior version. For illustrative pouring, use a continuous stream curve/mesh between spout and receiving cavity, separate fill surfaces, timed visibility and requested cooling transition; never move an intact cylinder and call it pouring. Label approximate process visuals; do not imply certified engineering or operating instructions.

## General modeling

- Use meaningful dimensions/origins; apply scale before bevels when relevant. Use appropriate bevel widths/segments, weighted normals or supported auto-smoothing, and deformation-appropriate topology.
- Product details (seams, contacts, fasteners, lenses, ports, manufacturing features) must be plausible. Architecture needs walls/floors/windows, structural thickness, believable proportions and scale furniture. Organic work needs suitable curves, subdivision, sculpt-like shaping or user meshes; do not promise sculpt-level anatomy from primitive assemblies.
- Prefer instancing, procedural distribution and Geometry Nodes when they improve editability/scale. Avoid excessive unique objects and dense geometry without need.

## Shared helpers

Inspect and reuse `blender_toolkit/scene.py` for collections, assembly roots and world-transform-preserving parenting. Helpers do not replace task-specific geometry or visual acceptance.
