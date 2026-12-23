# Investigation report — LAB-001

**Classification:** public synthetic lab, not an actual organization or security incident  
**Purpose:** demonstrate defensible, reproducible triage and analysis.

## Executive summary

The input comprises nine fabricated authentication and privilege-related records. The supplied SHA-256 manifest matched the byte sequence analyzed. Two heuristic findings were produced by the analyzer: repeated login failures followed by success, and privilege change after that flagged login. These findings warrant additional investigation but do not establish compromise. A separate administrative sequence did not satisfy the repeated-failure threshold.

## Evidence register

| ID | Artifact | Handling | Notes |
|---|---|---|---|
| LAB-E01 | evidence/auth_events.jsonl | Read once and hash prior to parsing | Nine synthetic records |
| LAB-E02 | evidence/manifest.json | Read for integrity comparison | SHA-256, filename, expected digest |
| LAB-O01 | examples/reproduced/report.json | Derived output | Machine-readable findings |
| LAB-O02 | examples/reproduced/report.md | Derived output | Human-readable findings |

Verified SHA-256:
```
576e056ab5126a3c6f02eb4f7ee7f5a3c568259b76c17beb7387b70b57db9690
```

This is a training evidence register, not a signed chain-of-custody record. A separately trusted digest is needed to establish integrity relative to a known reference. No personal or company data is present.

## Timeline (UTC)

| Time | Event | Observation |
|---|---|---|
| 10:00 | E001 | Failed login, lab-analyst, LAB-WS01 |
| 10:01 | E002 | Failed login, same account, host and source |
| 10:02 | E003 | Failed login, same account, host and source |
| 10:04 | E004 | Successful login, same correlation key |
| 10:08 | E005 | Privilege change for the same correlation key |
| 10:09–10:12 | E006–E008 | Separate account: failure, success and privilege change; below failure threshold |
| 10:20 | E009 | Session end |

All records are dated 2026-01-15. Dates and identities are fictional and network addresses are documentation examples.

## Analysis and evidence

### FT-001 — medium: repeated failures followed by success

E001, E002 and E003 occurred within ten minutes before E004. The events match on account, host and source. A credential-misuse hypothesis is plausible but unconfirmed; forgotten or mistyped credentials are also plausible.

### FT-002 — high: correlated privilege change

E005 followed E004 by four minutes, within the configured 15-minute correlation window. Prioritize corroboration of the privilege change, including whether approval existed and which principal was affected. The input does not contain the old/new privilege level, authentication method or authorization ticket. Legitimate administration remains a competing explanation.

### Negative control

E006–E008 are a different correlation key with only one preceding failure. No finding is produced. A lack of a finding does not mean the activity is safe.

## Recommended follow-up in an authorized environment

1. Preserve original logs, capture provenance, record hashes and separate working copies.
2. Verify time synchronization and correlate with the identity provider and endpoint logs.
3. Verify account ownership, authentication method, source context and approved changes.
4. Review the identity and scope of the affected privilege change.
5. Escalate according to incident policy if corroborating evidence supports the hypothesis. Obtain authorization before any containment action.
6. Record competing explanations, new evidence, confidence and resolution.

## Scope and conclusion

The lab demonstrates reproducible alert triage, not a full live incident-response exercise, malware investigation, or forensic acquisition. The rule thresholds are pedagogical choices, not calibrated production detection metrics. The strongest conclusion is that the two event correlations merit review.
