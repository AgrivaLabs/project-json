# Publish the portfolio project — Windows-first walkthrough

## Step 1 — Prepare your account

Use your GitHub account and review its public profile. Keep the profile professional; avoid posting service records, private contact information, unpublished manuscript content or employer details. Confirm that your intended email privacy settings are configured before making commits. A GitHub-provided no-reply address can be used for Git commits; retrieve the exact address from your own account settings.

## Step 2 — Extract and verify the starter

Extract the ZIP. Open PowerShell in the forensic-triage-lab folder. Confirm Python and Git:

```powershell
py --version
git --version
Get-ChildItem -Force
```

Run the following from that same folder:

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
py -m forensic_triage evidence/auth_events.jsonl --manifest evidence/manifest.json --out run-output
Get-Content run-output/report.md
Get-FileHash evidence/auth_events.jsonl -Algorithm SHA256
```

Expected baseline: 12 passing tests, nine records, two rule matches. Verify the digest against evidence/manifest.json. Do not publish if you cannot independently reproduce the baseline or explain discrepancies.

## Step 3 — Make a meaningful personal contribution

Follow docs/development-disclosure.md. For example, add a synthetic scenario and a unit test for an account whose privilege change occurs outside the time window. Alternatively add a reporting feature with tests. Explain the design and revise the README to identify what you did. Preserve the pristine baseline if comparing new evidence.

## Step 4 — Initialize Git

Before staging, choose the commit name and email you actually want published. Configure repository-local settings rather than unnecessarily changing global settings.

```powershell
git init -b main
git config --local user.name "Your display name"
git config --local user.email "Your chosen GitHub commit email"
git status --short
git add .
git diff --cached --stat
git diff --cached
git commit -m "Add reproducible synthetic forensic triage lab"
```

Review all staged files before the commit. Replace both placeholders. If you already created a Git repository, use its existing branch and history rather than reinitializing it.

## Step 5 — Create and push the public repository

On GitHub, create a new empty repository named forensic-triage-lab. Suggested description: "Reproducible offline cybersecurity lab for evidence integrity, authentication-event triage, and incident-response documentation." Review the files before making the repository public. Do not initialize a remote README when pushing this existing local history. Select a license only after reviewing the terms and ownership implications.

Copy the exact HTTPS remote URL displayed by your repository, then run:

```powershell
git remote add origin https://github.com/YOUR-USERNAME/forensic-triage-lab.git
git push -u origin main
```

Replace YOUR-USERNAME, or paste the exact URL instead. Authenticate through GitHub's normal secure Git credential flow if prompted; do not place tokens in your code or remote URL. If origin already exists, inspect it with git remote -v before changing anything.

## Step 6 — Verify the public proof

- View the repository without signing in (or use a private browser window).
- Confirm the README and case report render, and that the source and example results are available.
- Review the Actions results. CI configuration is included but its remote execution is not yet verified; resolve errors before claiming a green build.
- Pin the repository to your GitHub profile.
- Keep the published link and test evidence.
- Do not claim the synthetic case was an employer incident or a published peer-reviewed study.

## Step 7 — Submit with the job application

Once published and personally validated, include the verified public repository URL alongside the description below, revised to reflect actual contributions:

"Reproducible digital-forensics lab: Python-based offline authentication-event triage with SHA-256 evidence verification, documented correlation rules, automated tests, structured findings and a synthetic incident-response case study."

If you have completed the personal validation tasks, you may also describe your specific tested enhancements. Distinguish AI-assisted work from your independent contributions.

## Suggested follow-on projects

1. Independent PowerShell evidence integrity tool: create and verify file manifests in a local test directory; test modified and missing files.
2. Windows event-export analysis: create authorized VM events and document a read-only export and normalization workflow.
3. Reproducible incident-response case study: new fabricated dataset, evidence register, confidence assessment and report.
4. CTF write-up: participate in a permitted public challenge and publish only an allowed retrospective after verifying its disclosure rules.
5. Open-source contribution: reproduce a documented issue, write a regression test, submit a focused pull request, and retain the link.
6. Project Json Light public demo: publish a deliberately limited, lawful training prototype only when ready; preserve the FM-750 manuscript and proprietary cross-reference database privately.
7. Vulnerability research: use explicitly authorized labs or published research scopes and follow responsible disclosure. Do not claim a CVE unless it has actually been assigned.

Actual results, public links, and accepted contributions—not hypothetical achievements—are the evidence.
