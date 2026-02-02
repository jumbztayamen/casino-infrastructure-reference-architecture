from pathlib import Path
from opsarch.reports.weekly_ops_report import generate_weekly_report
from opsarch.reports.dr_test_report import generate_dr_report


def test_weekly_report(tmp_path: Path):
    data = {
        "date_range": "2026-01-01 to 2026-01-07",
        "incidents": [{"id": "X", "sev": 1, "summary": "test", "duration_minutes": 10}]
    }
    out = tmp_path / "weekly.md"
    generate_weekly_report(data, out)
    content = out.read_text()
    assert "Weekly Operations Report" in content


def test_dr_report(tmp_path: Path):
    data = {"test_date": "2026-01-10", "scope": "Tier0", "outcome": "PASS", "issues": [], "evidence": []}
    out = tmp_path / "dr.md"
    generate_dr_report(data, out)
    assert "DR Test Report" in out.read_text()
