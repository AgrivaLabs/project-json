# Forensic Triage Lab

[![Forensic Triage Lab Validation](https://github.com/MJPhelps86/project-json/actions/workflows/forensic-triage.yml/badge.svg?branch=main)](https://github.com/MJPhelps86/project-json/actions/workflows/forensic-triage.yml)

Three failed logins, a successful sign-in, then a privilege change four minutes later. What would you check before calling it an incident?

This offline Python lab reconstructs that sequence from nine synthetic events. It flags two leads, links each finding to its source records, and documents alternative explanations. The evidence leaves one important question open. Was the privilege change authorized?

[Read the investigation](docs/case-report.md) · [Inspect the code](src/forensic_triage/core.py) · [Review the tests](tests/test_core.py) · [See the contributions](docs/contributions.md)

## What the evidence shows

| Finding | Evidence | Interpretation |
|---|---|---|
| FT-001 · Medium | E001–E004 | Three failed attempts within ten minutes preceded a successful sign-in. A legitimate user could have mistyped a password. |
| FT-002 · High | E004–E005 | The same account, host and source appear in a privilege change four minutes later. Check the approval record and affected privileges. |
| Comparison | E006–E008 | A different account had just one failure before success. This sequence falls below the alert threshold. |

The analyzer checks the input against a SHA-256 manifest, rejects duplicate IDs and timestamps without time zones, and orders events in UTC. A matching digest establishes agreement with the supplied manifest. It cannot establish who collected the records or whether the manifest itself is trustworthy.

## Reproduce the case

Run these commands from the forensic-triage-lab folder using Python 3.11 or 3.12. The lab uses only the Python standard library. Choose a new output directory for each run.

### Windows PowerShell

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
py -m forensic_triage evidence/auth_events.jsonl --manifest evidence/manifest.json --out run-output
Get-Content run-output/report.md
```

### Linux

```bash
export PYTHONPATH=src
python3 -m unittest discover -s tests -v
python3 -m forensic_triage evidence/auth_events.jsonl --manifest evidence/manifest.json --out run-output
cat run-output/report.md
```

Expect 12 tests, nine events and two alerts. Compare the generated [Markdown](examples/reproduced/report.md) and [JSON](examples/reproduced/report.json) reports with the examples.

## Validation and scope

[GitHub Actions](../.github/workflows/forensic-triage.yml) runs the tests and reproduces the case on Ubuntu and Windows with Python 3.11 and 3.12. All four jobs passed in run #2 at commit 3d7c885.

The input is synthetic JSONL. The lab does not collect live data or parse native Windows EVTX files. The [rules](docs/rules.md) use exact matches and fixed time windows. Missing events and shared accounts can affect the results. No employer or customer information is included.

## Maintainer

**Michael Phelps** · U.S. Army veteran · IT and cybersecurity

I start with what the evidence supports, look for another explanation, and document what would change my assessment.

AI assisted with the initial implementation, test suite and documentation. The [contribution record](docs/contributions.md) separates repository work from automated and local verification.
