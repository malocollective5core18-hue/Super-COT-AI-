---
id: TASK-0001
requirement: REQ-SEOS-001
kind: implementation
risk: T1
owner: implementation-engineer
status: DONE
files: [AGENTS.md, CLAUDE.md, roles/, templates/, docs/process.md]
depends_on: []
acceptance_criteria: [AGENTS.md defines gates G0-G7; roles; coordination; /unslop; ledger and readiness rules, All 11 roles have Responsibilities; Boundaries; Deliverables and Approval conditions, CLAUDE.md imports AGENTS.md, seos.py docs fails when a required file or role section is missing]
tests: [tests/test_seos.py]
evidence: [python3 -m unittest discover tests; python3 scripts/seos.py all]
---
# TASK-0001: Governance, roles and templates are present and readable by coding agents

## Scope
Build-time task for the AI-SEOS framework itself.
