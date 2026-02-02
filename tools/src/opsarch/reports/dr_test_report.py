from __future__ import annotations

from pathlib import Path
from typing import Any


def generate_dr_report(data: dict[str, Any], out: Path) -> None:
    lines = []
    lines.append(f"# DR Test Report\n")
    lines.append(f"Test date: {data.get('test_date','')}\n")
    lines.append(f"Scope: {data.get('scope','')}\n")
    lines.append(f"Outcome: {data.get('outcome','UNKNOWN')}\n")
    lines.append("\n## Issues observed\n")
    for it in data.get("issues", []):
        lines.append(f"- {it}\n")
    lines.append("\n## Evidence\n")
    for e in data.get("evidence", []):
        lines.append(f"- {e}\n")

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(lines))
