---
id: TASK-0002
requirement: REQ-SEOS-002
kind: implementation
risk: T1
owner: implementation-engineer
status: DONE
files: [scripts/seos.py]
depends_on: []
acceptance_criteria: [A T1/T2 implementation task cannot be IN_PROGRESS or DONE while its requirement is below APPROVED, Two IN_PROGRESS tasks cannot own the same file, DONE tasks require tests or a waiver; evidence and a structured task report, DESIGNED needs acceptance criteria and a design document; unaccepted ADRs block APPROVED]
tests: [tests/test_seos.py]
evidence: [python3 -m unittest discover tests; python3 scripts/seos.py all]
---
# TASK-0002: Designer-led process is enforced for T1/T2 work

## Scope
Build-time task for the AI-SEOS framework itself.
