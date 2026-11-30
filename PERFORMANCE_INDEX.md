# BDS-IEI — Blender Design Studio Intelligence & Efficiency Index

Version: 1.0 · Applies to BDS v4.0

## Objective

Reduce avoidable context, tool round trips, process launches, repeated geometry work, failed renders and rework while preserving or improving the original design intelligence and every mandatory quality gate.

**Optimization principle:** remove unnecessary work, not necessary reasoning or verification.

## 1. Measure separate cost centres

| Metric | Record | Do not confuse it with |
|---|---|---|
| Model input tokens | Provider/OpenCode-reported input tokens, if exposed | Word count or estimated tool-schema tokens |
| Model output tokens | Provider/OpenCode-reported output tokens, if exposed | Source-code line count |
| Tool-schema context | Enabled MCP categories, tool count, schema bytes; estimates separately labelled | Actual billable model tokens |
| Reasoning/wall time | Prompt start to verified deliverables | Blender render time alone |
| MCP overhead | Call count, batch count, per-call/sequence duration if available | Geometry or render computation |
| Blender execution | Construction, save, render and validation phase timings | OpenCode inference time |
| Rework | Failed attempts, reruns, repair passes, repeated tool calls | Intentional refinement passes |
| Quality | Hard-gate status and scored rubric | Object count or file existence |

If the provider does not expose token counts or a reliable timing boundary, record `NOT AVAILABLE`; never infer or fabricate them.

## 2. MCP context budget

The upstream Rust Blender MCP v0.1.0 project reports the following schema-size/token estimates using its own deterministic estimator. They are reference estimates, not guaranteed OpenCode or DeepSeek token counts:

| Enabled set | Tools | Schema bytes | Project-estimated tokens |
|---|---:|---:|---:|
| `core` | 10 | 8.1 KB | ~3,476 |
| `core + materials` | 19 | 21.3 KB | ~9,791 |
| `core + mesh` | 30 | 34.7 KB | ~15,680 |
| `core + scene` | 50 | 50.6 KB | ~23,203 |
| Modeling set: `scene`, `mesh`, `modifiers`, `materials` plus core | 87 | 106.3 KB | ~49,180 |
| All categories | 247 | 400.8 KB | ~188,519 |

Rules:

1. Start with `core` only.
2. Enable only the categories required by the current task.
3. Do not enable `shader_nodes` if a typed Principled material operation is enough.
4. Do not enable `geometry_nodes`, `animation`, `rigging`, `uv_texture` or `assets` unless needed.
5. Disable no-longer-needed categories after the task.
6. Keep `BLENDER_MCP_EAGER_TOOLS` unset unless lazy category refresh is demonstrably broken.
7. Load only relevant nested playbooks; do not paste all playbooks into the root instructions or OpenCode always-loaded instruction list.

## 3. Execution-time optimization

| Cost centre | Preferred optimization | Quality guard |
|---|---|---|
| MCP calls | Batch independent typed operations | Inspect result and resulting scene state |
| Repeated lookups | Use IDs and typed `result_of` references | Confirm identity before destructive edits |
| Tool context | Lazy category enable/disable | Verify required tools remain available |
| Custom modeling code | Reuse tested `blender_toolkit` helpers and project functions | Inspect helper behavior; retain task-specific checks |
| Blender launches | Use persistent MCP for interactive iteration; use one planned CLI run for deterministic scripts | Avoid concurrent writers to one `.blend` |
| Camera framing | Use evaluated bounds and `camera.auto_frame` where suitable | Retain camera projection/bounds gate and visual review |
| Materials | Use typed PBR/workflow tools where sufficient | Inspect actual socket values/links and rendered appearance |
| Preview renders | Use low-cost draft/review settings, then restore final settings | Never approve final based only on low-quality draft |
| Rework | Diagnose first failure and make focused repair passes | Do not hide exceptions or skip failed gates |
| Validation | Batch independent read-only checks where possible | Keep all mandatory checks and clean-process validation |

MCP can reduce communication/orchestration overhead; it does not make Blender's geometry evaluation or rendering intrinsically faster. Rendering remains dominated by Blender, scene complexity, engine, samples, denoising and hardware.

## 4. Historical v3 TEM baseline

See `benchmarks/BASELINE_TEM_V3.md`. Available measurements:

- Controller wall time: 44.500 s.
- Script total: 42.67 s.
- Construction: 34.63 s.
- Save: 0.06 s.
- Preview render: 7.97 s.
- Validation: 1.897 s.
- Objective validation: 27/27 checks reported PASS.

Not recorded: model input/output tokens, full prompt-to-delivery time, reasoning duration, retry count, numeric quality score, MCP call count or MCP timing. These remain unknown.

## 5. Benchmark protocol

For each optimization experiment:

1. Freeze the task brief, reference files, Blender version, renderer, resolution, samples, hardware, model/provider and acceptance criteria.
2. Create a clean, versioned project copy. Keep v3 artifacts immutable.
3. Run one warm-up if relevant; label cold and warm runs separately.
4. Perform at least three paired runs per variant when practical. Compare medians, not the single fastest run.
5. Change one major variable at a time (for example, batch size or category set) so the result is attributable.
6. Record exact model token usage only from provider/OpenCode usage metadata. Record MCP schema estimates separately.
7. Record controller wall time, script phase timings, render time, validation time, MCP call count, batch count, retries and quality results.
8. Inspect the same required previews and apply the same hard gates.
9. Reject any optimization that fails a mandatory gate or reduces the quality score below the baseline.
10. Promote only after the result is repeatable and documented in `benchmarks/`.

### Formulas

- Time reduction (%) = `(baseline median seconds - candidate median seconds) / baseline median seconds × 100`.
- Token reduction (%) = `(baseline measured tokens - candidate measured tokens) / baseline measured tokens × 100`.
- Quality delta = `candidate score - baseline score`.
- Rework reduction (%) = `(baseline failed attempts - candidate failed attempts) / baseline failed attempts × 100`, only when baseline attempts are nonzero.

A percentage is `NOT CALCULABLE` when its baseline is missing or zero.

## 6. Optimization acceptance

An optimization is accepted only when:

- All mandatory production gates pass.
- No requested feature, geometry requirement, deliverable or safety rule is removed.
- Visual review is performed to the same standard.
- Candidate quality score is at least the baseline score once a scored baseline exists.
- The performance improvement is repeatable and measured, not anecdotal.

If time or tokens improve but quality falls, reject or revise the optimization. If quality improves but time increases, report the trade-off transparently rather than hiding it.
