---
id: TASK-0004
requirement: REQ-SEOS-004
kind: implementation
risk: T1
owner: implementation-engineer
status: DONE
files: [scripts/seos.py]
depends_on: []
acceptance_criteria: [seos.py all runs docs; skills; ledger; tasks; decisions and readiness gates, Any FAIL yields exit code 1; WARN does not unless --release, Release mode fails on unchecked readiness items and proposed ADRs]
tests: [tests/test_seos.py]
evidence: [python3 -m unittest discover tests; python3 scripts/seos.py all]
---
# TASK-0004: Automated quality gates with truthful exit codes

## Scope
Build-time task for the AI-SEOS framework itself.
