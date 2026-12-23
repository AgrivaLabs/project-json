# Forensic Triage Lab

[![Forensic Triage Lab Validation](https://github.com/MJPhelps86/project-json/actions/workflows/forensic-triage.yml/badge.svg)](https://github.com/MJPhelps86/project-json/actions/workflows/forensic-triage.yml)

**Project Json | Digital Forensics & Incident Response**

## Executive Summary

The Forensic Triage Lab is a Python-based cybersecurity project
designed to demonstrate evidence integrity verification,
authentication-event analysis, incident triage, and reproducible
forensic investigations.

The project emphasizes evidence-based decision-making, investigative
accuracy, and the distinction between suspicious activity and
confirmed security incidents.

## Core Capabilities

- SHA-256 evidence integrity verification
- Authentication-event correlation
- Suspicious login pattern identification
- Privilege-change detection
- UTC timestamp normalization
- Automated evidence validation
- Structured JSON and Markdown reporting
- Cross-platform automated testing

## Technical Environment

| Component | Technology |
|---|---|
| Programming Language | Python |
| Tested Versions | 3.11 and 3.12 |
| Operating Systems | Windows and Ubuntu Linux |
| Evidence Format | JSONL |
| Integrity Verification | SHA-256 |
| Continuous Integration | GitHub Actions |
| External Dependencies | None |

## Validation Results

| Validation Metric | Result |
|---|---|
| Automated Test Cases | 12 |
| Testing Environments | 4 |
| Synthetic Events Analyzed | 9 |
| Investigative Findings | 2 |
| Cross-Platform Validation | Passed |

View the [automated validation history](https://github.com/MJPhelps86/project-json/actions/workflows/forensic-triage.yml).

## Investigation Methodology

1. Verify evidence integrity.
2. Validate evidence structure and required fields.
3. Normalize timestamps.
4. Reconstruct the event timeline.
5. Correlate authentication activity.
6. Identify suspicious privilege changes.
7. Evaluate alternative explanations.
8. Document findings and investigative limitations.

## Detection Rules

| Rule ID | Detection | Severity |
|---|---|---|
| FT-001 | Repeated authentication failures followed by success | Medium |
| FT-002 | Privilege change following a flagged login | High |

## Investigation Documentation

- [Technical Case Report](./docs/case-report.md)
- [Detection Rules](./docs/rules.md)
- [Synthetic Evidence](./evidence/)
- [Python Source Code](./src/forensic_triage/)
- [Automated Tests](./tests/)
- [Sample Investigation Report](./examples/reproduced/report.md)
- [Machine-Readable Findings](./examples/reproduced/report.json)

## Reproduce the Investigation

From the forensic-triage-lab directory, execute the following
commands in Windows PowerShell.

```powershell
$env:PYTHONPATH = "src"

py -m unittest discover -s tests -v

py -m forensic_triage evidence/auth_events.jsonl --manifest evidence/manifest.json --out run-output
```

Use a new output directory for subsequent investigations.

## Ethical and Investigative Standards

All evidence is synthetic and developed for educational and
defensive cybersecurity purposes.

No confidential employer information, customer records,
production credentials, or unauthorized system access is involved.

Detection results represent investigative leads requiring
corroboration. Hash verification alone does not establish
evidence authenticity or chain of custody.

## Development Transparency

This project was developed with AI assistance and uses automated
testing to support reproducibility and technical validation.

## Future Development

- Windows Event Log integration
- Expanded forensic correlation rules
- PowerShell evidence collection
- Automated investigation timelines
- False-positive evaluation
- AI-assisted investigative reasoning

## Project Maintainer

**Michael Phelps**

Cybersecurity & IT Professional | U.S. Army Veteran

Focused on digital forensics, incident response, cybersecurity automation, and ethical AI development.

My investigative approach is grounded in questioning assumptions, validating evidence, identifying inconsistencies, and adapting conclusions as new information becomes available.

I believe technology should strengthen human judgment without replacing accountability.

**Progress, not perfection.**

[Project Json](https://github.com/MJPhelps86/project-json)
