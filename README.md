# Project Json

Investigate a synthetic Windows-style authentication sequence with Python. The offline Command Center checks the evidence against its SHA-256 manifest, runs the [Forensic Triage Lab](forensic-triage-lab/) rules and builds a local HTML timeline.

## Run on Windows

Extract the ZIP. Open PowerShell in the folder containing this README. Use Python 3.11 or 3.12. No additional packages or API key are needed.

```powershell
py -3 command_center.py
```

On Linux use `python3 command_center.py`. If the browser stays closed, open the generated `command-center.html` after a successful run. Rebuild to refresh the snapshot. A failed build can leave an older page on disk.

## Walk through LAB-001

1. Check for nine events and two alerts. Filter the timeline to the five linked events.
2. Trace E001–E004. Three failures preceded a successful login. Verify whether the account owner mistyped a password.
3. Follow E004 to E005. A privilege change came four minutes later. Check for an approved change ticket before escalating.
4. Export the full report as JSON or Markdown. Filtering changes only the view.

The lab uses fictional data. A matching digest verifies consistency with the supplied manifest. The alerts alone cannot establish compromise.

## Verify locally

```powershell
py -3 -m unittest discover -s tests -v
py -3 forensic-triage-lab/verify_lab.py
```

The second command creates a timestamped record in the lab docs. The standalone keyword demo runs with `py -3 tools/log_threat_analyzer.py`.

## Scope

This build has no live endpoint monitoring, Dual Diagnostics, FM-1000 lookup or AI connection. Those remain proposed extensions. See the [audit](AUDIT.md) for test scope and next steps.

Michael Phelps · [MIT license](LICENSE)
