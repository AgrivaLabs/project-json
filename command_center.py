"""Build a standalone, offline view of the bundled training case."""
import argparse
from base64 import b64encode
from html import escape
import json
from pathlib import Path
from string import Template
import sys
import webbrowser

ROOT = Path(__file__).resolve().parent
LAB = ROOT / "forensic-triage-lab"
sys.path.insert(0, str(LAB / "src"))
from forensic_triage.core import (analyze, build_report, check_manifest,
                                  markdown_report, parse_events)


def export_link(kind, content, extension):
    encoded = b64encode(content.encode()).decode()
    return (f'<a download="LAB-001.{extension}" href="data:application/octet-stream;base64,'
            f'{encoded}">Export {kind} ↓</a>')


def render(folder):
    data, digest = check_manifest(folder / "auth_events.jsonl", folder / "manifest.json")
    events = parse_events(data)
    alerts = analyze(events)
    report = build_report(events, alerts, digest)
    matches = {}
    cards = []
    for alert in alerts:
        for key in alert["evidence_ids"]:
            matches.setdefault(key, []).append(alert["rule_id"])
        cards.append(f"""<article><strong class="{alert['severity']}">{alert['severity']}</strong>
        <code>{alert['rule_id']}</code><h3>{escape(alert['assessment'])}</h3>
        <p>{escape(alert['alternative'])}</p>
        <small>{escape(' → '.join(alert['evidence_ids']))}</small></article>""")
    rows = []
    for event in events:
        rules = matches.get(event["event_id"], [])
        fields = [event["event_id"], event["_time"].strftime("%Y-%m-%d %H:%M:%S"),
                  event["kind"].replace("_", " "), event["user"], event["host"],
                  event["source"], " / ".join(rules) or "—"]
        cells = "".join(f"<td>{escape(value)}</td>" for value in fields)
        rows.append(f'<tr class="{"linked" if rules else "other"}">{cells}</tr>')
    template = Template((ROOT / "dashboard.html").read_text(encoding="utf8"))
    return template.substitute(
        count=len(events), total=len(alerts), linked=len(matches), digest=digest,
        cards="".join(cards) or "<p>No rule matches. Review the evidence independently.</p>",
        rows="".join(rows), limits=" ".join(report["limitations"]),
        exports=export_link("JSON", json.dumps(report, indent=2), "json") +
        export_link("Markdown", markdown_report(report), "md"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()
    output = ROOT / "command-center.html"
    try:
        page = render(LAB / "evidence")
        output.write_text(page, encoding="utf8")
    except (OSError, ValueError, OverflowError) as exc:
        sys.exit(f"Build failed. Disregard any previous snapshot. {exc}")
    print(output)
    if not args.no_browser:
        webbrowser.open(output.as_uri())


if __name__ == "__main__":
    main()
