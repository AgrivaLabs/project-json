# Contributions and validation

## Repository work by Michael Phelps

- Reverted a flattened upload that had replaced the Project Json README. Integrated the lab under its own directory using GitHub Desktop (591c5d1).
- Configured the repository-level GitHub Actions workflow for Windows and Ubuntu with Python 3.11 and 3.12 (b86a749).
- Reviewed four runtime warnings, updated the checkout and Python setup actions, and checked the second workflow run (3d7c885).
- Added a live workflow badge and a link to the lab in the Project Json README (0e2d0c9).

AI assisted with code, test cases, documentation, workflow configuration and troubleshooting. The case and its event records are synthetic.

## Automated verification

The first two GitHub Actions runs each completed four jobs successfully. The second run completed in 19 seconds and showed no warnings in the summary. These are four environments running the same suite of 12 tests.

[Workflow history](https://github.com/MJPhelps86/project-json/actions/workflows/forensic-triage.yml) · [Test cases](../tests/test_core.py)

## Local verification

The optional verify_lab.py script runs the suite, compares the input digest with the manifest, checks the report against the expected JSON and tests a modified copy in a temporary directory. It writes a dated Markdown record only after all checks pass. The record identifies the platform and Python version without collecting a username or device name.

A local run is documented separately when the operator publishes its output. The automated workflow alone does not establish that a personal run occurred.
