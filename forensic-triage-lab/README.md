# Forensic Triage Lab

A small, reproducible, offline digital-forensics and incident-response portfolio lab. It validates the integrity of a synthetic event export, normalizes timestamps to UTC for correlation, identifies two authentication-related patterns, and generates structured JSON and human-readable reports.

**Scope:** fabricated training events only. No employer records, customer information, real credentials, live targets, malware, or network interaction. The rules surface investigative leads, not confirmed compromise.

## What this demonstrates

- Python programming with only the standard library
- SHA-256 verification of exact input bytes
- Evidence parsing, schema checks, duplicate-ID rejection and UTC normalization
- Deterministic security-event correlation across user, host and source
- Negative tests, boundary tests and integrity-failure handling
- A documented case narrative, competing explanations and limitations

## Run locally

Python 3.11+ is the intended baseline. Tests were executed on Python 3.12 in the build environment; Windows and Python 3.11 CI are configured but not yet executed remotely.

### Windows PowerShell

From the repository root:

```powershell
py --version
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
py -m forensic_triage evidence/auth_events.jsonl --manifest evidence/manifest.json --out run-output
Get-Content run-output/report.md
Get-FileHash evidence/auth_events.jsonl -Algorithm SHA256
```

If the Python launcher `py` is unavailable but `python` works, substitute `python`. Choose a fresh output folder on subsequent runs; the CLI refuses to overwrite existing folders.

### Linux/macOS

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m forensic_triage evidence/auth_events.jsonl --manifest evidence/manifest.json --out run-output
cat run-output/report.md
```

No third-party Python dependencies are needed.

## Results on the packaged synthetic case

| Metric | Result |
|---|---:|
| Parsed events | 9 |
| Medium-severity alerts | 1 |
| High-severity alerts | 1 |
| Automated tests passed | 12 |

- **FT-001:** repeated authentication failures followed by a successful login (E001–E004).
- **FT-002:** privilege change shortly after the flagged login (E004–E005).

The second sequence is prioritized for review. The data is intentionally insufficient to establish whether activity was malicious.

## Repository map

| Path | Purpose |
|---|---|
| `src/forensic_triage/` | Analyzer, CLI, hashing and reporting |
| `evidence/` | Synthetic JSONL input and SHA-256 manifest |
| `tests/` | Automated behavioral and integrity tests |
| `examples/reproduced/` | Actual generated Markdown and JSON reports |
| `docs/case-report.md` | Investigation narrative and recommended follow-up |
| `docs/rules.md` | Detection assumptions, fields and limitations |
| `docs/publishing-checklist.md` | Step-by-step portfolio setup and publication |
| `docs/development-disclosure.md` | Transparent provenance and personal validation tasks |
| `.github/workflows/tests.yml` | Proposed GitHub Actions test configuration |

## Design choices and limitations

The events are normalized JSONL, not direct Windows EVTX records or a disk image. The manifest is untrusted if an adversary can alter both it and the input; a matching hash alone is not origin authentication or a real chain of custody. Preserve the original input and a separately trusted manifest during real authorized work. The program loads its input into memory; it is not designed for large-scale production logs. The rules use exact correlation keys and strict temporal order and do not distinguish approved administrative changes from malicious events.

The project is a starter lab prepared with AI assistance. Before presenting it as your own work, complete the personal validation tasks in `docs/development-disclosure.md`, document your actual contributions, and review every finding. No open-source license is selected in this starter; the repository owner should decide and add one before inviting reuse or contribution.
