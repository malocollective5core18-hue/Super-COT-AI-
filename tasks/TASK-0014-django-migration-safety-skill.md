---
id: TASK-0014
requirement: REQ-SEOS-009
kind: implementation
risk: T1
owner: implementation-engineer
status: DONE
files: [.claude/skills/django-migration-safety/SKILL.md, .claude/commands/django-migration-safety.md, AGENTS.md, CLAUDE.md, docs/design/django-migration-safety.md, docs/requirements/discovery-django-migration-safety.md, ledger/ledger.json, tasks/TASK-0014-django-migration-safety-skill.md, tasks/reports/TASK-0014.md]
depends_on: []
acceptance_criteria: [Skill guides evidence-first Django/PostgreSQL drift investigation across all schemas, Skill requires isolated PostgreSQL and regression coverage for preservation/history/rollback/idempotency, Skill documents safe deployment phase ordering and dashboard versus Blueprint drift, Skill forbids unapproved production access/destructive fixes/blind fake migrations, Skill is indexed and passes AI-SEOS skills/docs/tasks/ledger gates]
tests: [scripts/seos.py, tests/test_seos.py]
evidence: [python3 scripts/seos.py all: 0 failures, python3 -m unittest discover tests: 35 passed]
---
# TASK-0014: Add reusable Django migration-safety guidance

## Scope
Create one focused Django migration safety skill and command, link them from agent inventory, and record discovery/design/task traceability.

## Out of scope
Changing application migrations, running a production migration, accessing production databases, editing Render service settings, or deploying.
