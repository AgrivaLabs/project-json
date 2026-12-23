"""Read-only local evidence validation and deterministic triage."""
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path

KINDS = {"login_failure", "login_success", "privilege_change", "session_end"}
REQUIRED = {"event_id", "timestamp", "kind", "user", "host", "source"}
WINDOW = timedelta(minutes=10)
FOLLOWUP = timedelta(minutes=15)
THRESHOLD = 3


def file_digest(path):
    digest = sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_manifest(path, manifest):
    """Verify the exact bytes that will be parsed (single read, no mutation)."""
    record = json.loads(Path(manifest).read_text(encoding="utf-8"))
    if not isinstance(record, dict) or record.get("algorithm") != "SHA-256":
        raise ValueError("Expected a SHA-256 manifest")
    if record.get("filename") != Path(path).name:
        raise ValueError("Manifest filename mismatch")
    data = Path(path).read_bytes()
    actual = sha256(data).hexdigest()
    if actual != record.get("sha256"):
        raise ValueError("Evidence hash mismatch; stop and preserve the original")
    return data, actual


def parse_events(data):
    """Reject malformed, ambiguous, or duplicate records."""
    events, seen_ids = [], set()
    for line_no, line in enumerate(data.decode("utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
            if not isinstance(event, dict) or not REQUIRED <= event.keys():
                raise ValueError("missing required fields")
            if any(not isinstance(event[key], str) or not event[key].strip()
                   for key in REQUIRED):
                raise ValueError("required fields must be nonempty strings")
            if event["kind"] not in KINDS:
                raise ValueError("unknown event kind")
            stamp = datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
            if stamp.tzinfo is None or stamp.utcoffset() is None:
                raise ValueError("timestamp must carry an explicit timezone")
            if any(ord(ch) < 32 for key in REQUIRED for ch in event[key]):
                raise ValueError("control characters in required fields")
            if event["event_id"] in seen_ids:
                raise ValueError("duplicate event ID")
        except (ValueError, TypeError, OverflowError) as exc:
            raise ValueError(f"Invalid record at line {line_no}: {exc}") from exc
        seen_ids.add(event["event_id"])
        events.append({**event, "_time": stamp.astimezone(timezone.utc)})
    return sorted(events, key=lambda e: (e["_time"], e["event_id"]))


def analyze(events):
    """Correlate by user, host and source; never claim confirmed compromise."""
    failures = defaultdict(list)
    suspicious_successes = defaultdict(list)
    alerts = []
    for e in events:
        key = (e["user"], e["host"], e["source"])
        t = e["_time"]
        if e["kind"] == "login_failure":
            failures[key] = [f for f in failures[key] if timedelta(0) < t - f["_time"] <= WINDOW
                             or t == f["_time"]]
            failures[key].append(e)
        elif e["kind"] == "login_success":
            recent = [f for f in failures[key] if timedelta(0) < t - f["_time"] <= WINDOW]
            # A success closes the preceding failure sequence.
            failures[key] = []
            if len(recent) >= THRESHOLD:
                suspicious_successes[key].append(e)
                alerts.append({
                    "rule_id": "FT-001", "severity": "medium",
                    "timestamp": e["timestamp"], "user": e["user"],
                    "host": e["host"], "source": e["source"],
                    "evidence_ids": [f["event_id"] for f in recent] + [e["event_id"]],
                    "assessment": "Repeated failures followed by success; investigate possible credential misuse.",
                    "alternative": "Legitimate user may have mistyped credentials.",
                })
        elif e["kind"] == "privilege_change":
            candidates = [s for s in suspicious_successes[key]
                          if timedelta(0) < t - s["_time"] <= FOLLOWUP]
            if candidates:
                s = candidates[-1]
                alerts.append({
                    "rule_id": "FT-002", "severity": "high",
                    "timestamp": e["timestamp"], "user": e["user"],
                    "host": e["host"], "source": e["source"],
                    "evidence_ids": [s["event_id"], e["event_id"]],
                    "assessment": "A privilege change followed a flagged login; prioritize verification.",
                    "alternative": "The change could have been authorized administration.",
                })
    return alerts


def build_report(events, alerts, digest):
    return {"case_id": "LAB-001", "dataset": "synthetic lab only",
            "sha256": digest, "event_count": len(events),
            "alert_count": len(alerts), "alerts": alerts,
            "limitations": [
                "Rules identify correlations, not proof of malicious activity.",
                "No endpoint, identity-provider, or change-ticket evidence is present.",
                "Matching is exact and time-based; shared sources and missing records may mislead.",
            ]}


def markdown_report(report):
    lines = ["# LAB-001 — offline triage report", "",
             "**Synthetic training evidence; not an actual incident.**", "",
             f"- Verified SHA-256: `{report['sha256']}`",
             f"- Events examined: {report['event_count']}",
             f"- Alerts: {report['alert_count']}", "",
             "## Findings", ""]
    for a in report["alerts"]:
        # Fixed code-generated assessment strings; quote evidence IDs safely as JSON.
        lines += [f"### {a['rule_id']} ({a['severity']})", "",
                  a["assessment"], "",
                  f"- Correlated event IDs: {json.dumps(a['evidence_ids'], ensure_ascii=True)}",
                  f"- Alternative explanation: {a['alternative']}", ""]
    if not report["alerts"]:
        lines += ["No rule matches; this does not establish absence of compromise.", ""]
    lines += ["## Limitations", ""] + [f"- {s}" for s in report["limitations"]]
    return "\n".join(lines) + "\n"
