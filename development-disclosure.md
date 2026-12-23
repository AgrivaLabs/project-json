# Development provenance and personal validation

## Current status

This starter project was generated with AI assistance. Its packaged test suite was run successfully in the build environment. Neither this starter nor the test run establishes that the intended portfolio owner has independently implemented the software, performed a real investigation, or earned a professional credential.

## Before publishing under your name

Complete these items yourself, retain the actual results in a new commit, and make the README truthful:

- [ ] Read every Python module and explain its purpose.
- [ ] Run the tests and CLI on your Windows 11 machine.
- [ ] Compare the evidence hash independently using PowerShell Get-FileHash.
- [ ] Copy evidence into a temporary lab folder, alter one byte in that copy, and confirm validation fails without altering the baseline.
- [ ] Add a new named synthetic event case (e.g., a second account outside the rule window).
- [ ] Write one additional test covering the new case. Run all tests and commit the results.
- [ ] Explain a likely false positive and write down what further evidence you would request.
- [ ] Inspect git status and tracked paths to confirm there are no secrets, workplace artifacts or personal data.
- [ ] Decide whether to select a license. Do not claim this starter is open source without a license.
- [ ] Add an accurate authorship and assistance statement identifying what you personally reviewed, tested, modified or authored.

After completing these tasks, an appropriate disclosure could be: "I used AI assistance to scaffold the initial lab. I personally reviewed the logic, reproduced the results, wrote [specific test or extension], and documented the investigative limitations." Replace the bracketed phrase with your real contribution. Do not make this statement until true.

## Interview practice

Be ready to explain:

1. What SHA-256 verifies and what it does not verify.
2. Why a match between login events is correlation rather than proof of compromise.
3. How changing the time window affects false positives and negatives.
4. Why the key includes user, host and source.
5. Why a duplicate event ID or missing timezone should interrupt analysis here.
6. What logs would be needed to verify a suspicious privilege change.
7. Exactly what you added or validated personally.
