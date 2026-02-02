"""Command-line entry for opsarch"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from .validate.yaml_validator import validate_policies
from .reports.weekly_ops_report import generate_weekly_report
from .reports.dr_test_report import generate_dr_report
from .metrics.kpi_definitions import KPI_DEFINITIONS


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="opsarch",
        description="Casino Infrastructure Reference Architecture - Operational Tools CLI",
        epilog="Use 'opsarch <command> --help' for more information on specific commands."
    )
    sub = parser.add_subparsers(dest="cmd", help="Sub-command to execute")

    v = sub.add_parser(
        "validate", 
        help="Validate YAML policies against schemas",
        description="Validates all policy definitions in the policies directory against their rigorous JSON schemas. Fails if any policy violates the defined governance model."
    )
    v.add_argument("--policies-dir", default="policies", help="Directory containing policy YAML files (default: policies)")

    report = sub.add_parser(
        "report", 
        help="Generate operational reports",
        description="Generates standardized markdown reports from raw JSON operational data."
    )
    rpt_sub = report.add_subparsers(dest="rpt", help="Report type")

    weekly = rpt_sub.add_parser("weekly", help="Generate Weekly Operations Report")
    weekly.add_argument("--input", required=True, help="Path to input JSON data file")
    weekly.add_argument("--output", required=True, help="Path to output Markdown report file")

    dr = rpt_sub.add_parser("dr", help="Generate Disaster Recovery (DR) Test Report")
    dr.add_argument("--input", required=True, help="Path to DR test result JSON")
    dr.add_argument("--output", required=True, help="Path to output Markdown report file")

    kpi = sub.add_parser("kpi", help="KPI definitions and formulas")
    kpi_sub = kpi.add_subparsers(dest="kpi_cmd")
    kpi_sub.add_parser("explain", help="List all defined KPIs and their calculation formulas")

    args = parser.parse_args(argv)

    if args.cmd == "validate":
        ok = validate_policies(Path(args.policies_dir))
        return 0 if ok else 2

    if args.cmd == "report":
        if args.rpt == "weekly":
            data = json.loads(Path(args.input).read_text())
            generate_weekly_report(data, Path(args.output))
            return 0
        if args.rpt == "dr":
            data = json.loads(Path(args.input).read_text())
            generate_dr_report(data, Path(args.output))
            return 0

    if args.cmd == "kpi" and args.kpi_cmd == "explain":
        for k, v in KPI_DEFINITIONS.items():
            print(f"{k}: {v['description']} — formula: {v['formula']}")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
