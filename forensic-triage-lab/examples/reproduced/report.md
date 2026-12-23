# LAB-001 — offline triage report

**Synthetic training evidence; not an actual incident.**

- Verified SHA-256: `576e056ab5126a3c6f02eb4f7ee7f5a3c568259b76c17beb7387b70b57db9690`
- Events examined: 9
- Alerts: 2

## Findings

### FT-001 (medium)

Repeated failures followed by success; investigate possible credential misuse.

- Correlated event IDs: ["E001", "E002", "E003", "E004"]
- Alternative explanation: Legitimate user may have mistyped credentials.

### FT-002 (high)

A privilege change followed a flagged login; prioritize verification.

- Correlated event IDs: ["E004", "E005"]
- Alternative explanation: The change could have been authorized administration.

## Limitations

- Rules identify correlations, not proof of malicious activity.
- No endpoint, identity-provider, or change-ticket evidence is present.
- Matching is exact and time-based; shared sources and missing records may mislead.
