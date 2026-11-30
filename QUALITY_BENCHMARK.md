# BDS v4.0 — Quality Benchmark and Non-Regression Contract

## Purpose

Preserve the design quality and production intelligence demonstrated by v3.0 while making the system more efficient. This score supplements—not replaces—the mandatory production acceptance gates in `playbooks/production/AGENTS.md`.

## 1. Mandatory hard gates

A project cannot be marked complete if a required gate fails, regardless of its numeric score:

- BUILD: Blender process exits successfully; expected files are new, nonempty and in the correct location.
- GEOMETRY: requested components exist and have appropriate topology, cavities, thickness, connections, support, clearances and assembly relationships.
- CAMERA: the intended subject is visible, in frame, at positive depth, within clipping limits and with deliberate margins.
- MATERIAL: required shader inputs exist, values and links are verified, and rendered material response is credible.
- ANIMATION: when requested, evaluated motion, pivots, visibility, collisions, timing and final state are checked at sampled frames; keyframe presence alone is insufficient.
- VISUAL REVIEW: actual preview images are inspected with a vision-capable tool or user review is explicitly pending. Never claim visual review based only on logs or filenames.
- SAFETY / DELIVERY: source is preserved, no unauthorized external downloads or exports occur, and deliverables/limitations are documented.

## 2. Proposed 100-point score

Rate each dimension from 0 to 5 using evidence. Weighted points = `dimension weight × rating / 5`.

| Dimension | Weight | What is assessed |
|---|---:|---|
| Design fidelity and brief coverage | 20 | Required features, reference fidelity, proportions, style and hierarchy |
| Geometry and mechanical/spatial coherence | 20 | Silhouette, topology, cavities, interfaces, thickness, connections, clearances and assembly logic |
| Camera and composition | 15 | Framing, bounds, crop, focal length, perspective, shot intent and subject readability |
| Materials and shading | 15 | Correct shader values/links, physically credible response, texture quality and finish differentiation |
| Visual presentation | 15 | Lighting, contrast, hierarchy, polish, clarity and visual consistency |
| Technical reliability and delivery | 15 | Reproducibility, saved project, source, reports, render integrity and clean validation |
| **Total** | **100** | **A hard-gate failure still prevents PASS** |

### Rating anchors

- `0 — Failed`: absent, broken or contradicted by evidence.
- `1 — Poor`: major defects; does not meet the brief.
- `2 — Partial`: recognizable but substantial omissions or defects remain.
- `3 — Meets`: meets the stated requirement with no critical defect.
- `4 — Strong`: polished, coherent and clearly above minimum acceptance.
- `5 — Exceptional`: unusually strong execution with evidence across the full dimension.

Do not award points for object count, tiny fasteners, code length or an impressive report. Score the delivered result.

## 3. Evidence requirements

For each score, record:

- Evidence artifact(s) and exact path(s).
- Relevant objective checks.
- Visual observations from actual inspected images.
- Unresolved limitations or unverified assumptions.
- Reviewer/source: automated check, agent visual review, or user review.

If a dimension cannot be inspected, mark it `NOT SCORED`; do not silently assign a neutral score. Do not calculate a final total if a required dimension is unscored. A score is not a substitute for the status table.

## 4. Baseline and non-regression

The v3 TEM baseline in `benchmarks/BASELINE_TEM_V3.md` has a reported 27/27 objective validation and a reported single-angle visual review PASS. It has no retrospective numeric score. Therefore:

1. Use its documented acceptance gates and visual report as the historical qualitative baseline.
2. Establish a numeric baseline only by rescoring the saved v3 deliverables with the rubric, using the same evidence standard.
3. Do not invent a v3 score from the report.
4. Once scored, require v4 candidate score ≥ v3 baseline score and all hard gates PASS.
5. To claim a quality improvement, require a positive score delta supported by the same reviewer/evidence standard and no hard-gate regression.

## 5. Required final status table

| Gate | Status | Evidence / limitation |
|---|---|---|
| BUILD | PASS / FAIL / NOT TESTED | command, exit code, files |
| GEOMETRY | PASS / FAIL / NOT TESTED | requested feature checks |
| CAMERA | PASS / FAIL / NOT TESTED | camera, projection/bounds report, preview |
| MATERIAL | PASS / FAIL / NOT TESTED | socket/link inspection and preview |
| ANIMATION | PASS / FAIL / NOT TESTED / N/A | evaluated samples and preview frames |
| VISUAL REVIEW | PASS / FAIL / AWAITING USER REVIEW / NOT AVAILABLE | exact images inspected or reason unavailable |
| QUALITY SCORE | number / NOT SCORED | rubric and reviewer |

Never convert `NOT TESTED`, `NOT AVAILABLE` or `AWAITING USER REVIEW` into PASS.
