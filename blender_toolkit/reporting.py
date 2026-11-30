"""Write compact JSON and Markdown quality reports."""

import json
from pathlib import Path


def write_quality_report(report, output_dir, stem="quality_report"):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / f"{stem}.json"
    markdown_path = output_dir / f"{stem}.md"

    json_path.write_text(json.dumps(report, indent=2, default=str), encoding="utf-8")

    lines = [f"# {stem.replace('_', ' ').title()}", ""]
    overall = report.get("passed")
    lines.append(f"**Objective checks:** {'PASS' if overall else 'FAIL / REVIEW'}")
    lines.append("")
    for check in report.get("checks", []):
        status = "PASS" if check.get("passed") else "FAIL"
        lines.append(f"- **{status} — {check.get('name', 'unnamed')}**: {check.get('details', '')}")
    if report.get("notes"):
        lines.extend(["", "## Notes", ""])
        for note in report["notes"]:
            lines.append(f"- {note}")
    lines.append("")
    markdown_path.write_text("\n".join(lines), encoding="utf-8")
    return {"json": str(json_path), "markdown": str(markdown_path)}
