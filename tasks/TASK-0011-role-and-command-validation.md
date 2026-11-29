---
id: TASK-0011
requirement: REQ-SEOS-008
kind: implementation
risk: T1
owner: implementation-engineer
status: PLANNED
files: [scripts/seos.py, tests/test_seos.py, .claude/skills/role-switch/SKILL.md, templates/task-report.md, tasks/TASK-0011-role-and-command-validation.md, tasks/reports/TASK-0011.md]
depends_on: [TASK-0010]
acceptance_criteria: [Command skill references are validated where present and missing targets fail the skills gate, Current commands retain valid references or explicitly identify reference-free commands, Single-agent task reports identify the active role, Self-audit does not satisfy independent verification]
tests: [tests/test_seos.py]
evidence: []
---
# TASK-0011: Enforce role reporting and validate command skill references

## Scope
Add a compact command reference check and regression tests; require the active role in structured task reports and document single-agent auditor limits.

## Out of scope
Changing existing role definitions or weakening the auditor independence rule.
