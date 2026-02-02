from __future__ import annotations

from pathlib import Path
from typing import Any


def generate_weekly_report(data: dict[str, Any], out: Path) -> None:
    lines = []
    lines.append(f"# Weekly Operations Report\n")
    lines.append(f"Date range: {data.get('date_range', '')}\n")

    incidents = data.get("incidents", [])
    sev1 = [i for i in incidents if i.get("sev") == 1]
    lines.append(f"\n## Executive summary\n")
    lines.append(f"- Incidents: {len(incidents)} ({len(sev1)} Sev1)\n")

    # basic metrics
    total_downtime = sum(i.get("duration_minutes", 0) for i in incidents)
    mttr = total_downtime / max(1, len(incidents))
    lines.append(f"\n## Operational metrics\n")
    lines.append(f"- MTTR (minutes): {mttr:.1f}\n")

    lines.append("\n## Key incidents\n")
    for i in incidents:
        lines.append(f"- {i.get('id')}: Sev{i.get('sev')} — {i.get('summary')} ({i.get('duration_minutes')}m)\n")

    # write
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(lines))
