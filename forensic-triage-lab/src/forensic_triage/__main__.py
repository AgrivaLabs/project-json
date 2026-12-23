"""Run using python -m forensic_triage; no network access or live systems."""
import argparse
import json
from pathlib import Path
import sys

from .core import analyze, build_report, check_manifest, markdown_report, parse_events


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path, help="Local JSONL training evidence")
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path, help="New output directory")
    args = parser.parse_args()
    try:
        data, digest = check_manifest(args.evidence, args.manifest)
        events = parse_events(data)
        report = build_report(events, analyze(events), digest)
        # Refuse pre-existing output directory, avoiding accidental overwrite.
        args.out.mkdir(parents=True, exist_ok=False)
        (args.out / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        (args.out / "report.md").write_text(markdown_report(report), encoding="utf-8")
    except (OSError, ValueError, UnicodeError) as exc:
        print(f"Triage stopped: {exc}", file=sys.stderr)
        return 1
    print(f"Verified {len(events)} events; {report['alert_count']} alerts; reports: {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
