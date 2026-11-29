---
id: TASK-0010
requirement: REQ-SEOS-007
kind: implementation
risk: T1
owner: implementation-engineer
status: PLANNED
files: [scripts/install.py, tests/test_seos.py, tasks/TASK-0010-install-repeatability.md, tasks/reports/TASK-0010.md]
depends_on: [TASK-0009]
acceptance_criteria: [Installer never overwrites existing files including AGENTS.seos.md and CLAUDE.seos.md merge targets, Regression test proves existing merge targets retain their contents, Existing install and dry-run behavior remains covered]
tests: [tests/test_seos.py]
evidence: []
---
# TASK-0010: Make installer repeatable without overwriting merge targets

## Scope
Skip pre-existing `.seos.md` merge targets safely and add regression coverage for repeated installation.

## Out of scope
Changing install layout, merge semantics for absent files, or deploying into a real project.
