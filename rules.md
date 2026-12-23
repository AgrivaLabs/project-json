# Data dictionary and rule register

## Normalized JSONL schema

Each nonempty line contains a JSON object. Required fields:

| Key | Type | Meaning |
|---|---|---|
| event_id | nonempty string | unique evidence-record identifier |
| timestamp | nonempty ISO-8601 string | explicit timezone required |
| kind | string enum | login_failure, login_success, privilege_change, session_end |
| user | nonempty string | synthetic account |
| host | nonempty string | synthetic endpoint |
| source | nonempty string | synthetic source label |

Unrecognized kinds, duplicate identifiers, missing fields and timezone-naive timestamps stop the run. Timestamps are sorted in UTC, then by event ID to make output deterministic. Same-timestamp records are not assumed to occur in causal order. A session_end record is retained in the event count but does not change rule state in this prototype.

## Detection register

| ID | Threshold | Match | Reason for priority |
|---|---|---|---|
| FT-001 | At least 3 failures in the preceding 10 minutes, followed by login success | Exact user + host + source | Possible credential misuse; medium severity |
| FT-002 | Privilege change within 15 minutes after a success flagged by FT-001 | Exact user + host + source | Correlated privilege activity; high severity |

A success closes the preceding failure sequence for that key. Only strictly earlier timestamps are correlated; both windows include their upper time boundary. FT-002 uses the latest prior qualifying success inside its window. Each qualifying privilege change may create a separate lead.

## Limitations and improvement ideas

- Tune thresholds using labeled synthetic and authorized datasets, rather than claiming detection accuracy from a nine-event lab.
- Normalize account identities and source/host representations before exact-key correlation in a future version.
- Use independently authenticated acquisition records; SHA-256 integrity comparison does not establish authenticity.
- Add explicit session and privilege target identifiers to improve linkage.
- Consider bounding historical state and streaming larger data.
- In future work, implement an authorized, offline Windows event-export adapter. Do not represent this synthetic schema as actual EVTX parsing.
