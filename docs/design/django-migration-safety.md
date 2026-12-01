# Design: Django migration safety skill

## Goal
Make future agents investigate Django/PostgreSQL migration drift before editing and prove recovery on an isolated database without risking production data.

## Approach
Add one stack-specific `.claude/skills/django-migration-safety/SKILL.md` and a command wrapper. Link them from the existing AI-SEOS agent inventories. Keep all details in the skill so the generic governance and adapter architecture remain stack-neutral.

## Procedure requirements
1. Read `AGENTS.md`, the active adapter, the task, migration files and dependencies, current models, recovery callers, and deployment configuration. Distinguish checked-in configuration from actual host settings.
2. Map every affected schema (public/shared and registered tenants), applied migration history, relation definitions, defaults, primary keys, constraints, indexes, and live rows using read-only inspection unless an approved task authorizes other access.
3. Design recovery narrowly against historical migration state. Validate semantic compatibility, not just SQL text; accept only known compatible defaults and stronger invariants, and stop on unknown or weaker structures.
4. Never drop/truncate data, reset migration history, overwrite file references, or use `--fake` as a shortcut. Make DDL and migration recording atomic where supported.
5. Exercise fresh, already-present, partial, tenant-isolated, mismatch, history-gap, rollback, and repeated-run scenarios on disposable PostgreSQL matching the target major version. Assert row and external-file-reference preservation.
6. Verify deployment phase and command ordering. For Render, check whether the service is Blueprint-managed and whether the active build/start commands match repository config. Put migrations after build and recovery before all migrations; chain synchronous steps so failure prevents server startup. Treat this as an example only; inspect the target project's actual bootstrap and host behavior.
7. Record exact evidence and remaining blockers. Never claim the live service is fixed from local tests or GitHub CI alone.

## Boundaries
- No production database access or deploy unless an explicit task authorizes it.
- This skill does not replace database-architect, security-engineer, QA, or release-engineer reviews or the G0-G7 process.
- Never transfer UNI-COT-specific commands blindly to a different project.

## Acceptance
See `REQ-SEOS-009` in `ledger/ledger.json` and `TASK-0014`.
