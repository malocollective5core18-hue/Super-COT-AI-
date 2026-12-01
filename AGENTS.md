# AGENTS.md — AI-SEOS governance (authoritative)

This file is the single authoritative engineering process for every AI agent and human working in this repository. If another document contradicts it, this file wins until an ADR changes it. Detailed process lives in `docs/process.md`; role definitions live in `roles/`.

Principle: understand first, design second, plan third, implement fourth, integrate fifth, verify everything. Code existing is not the same as software being done.

## 1. Before you touch anything
1. Read this file, `docs/process.md`, the ledger (`ledger/ledger.json`) and the existing code you will change.
2. Check `git status` and the current branch. Never reset, force-push, discard changes or do destructive cleanup.
3. Find your task in `tasks/`. No task, no edit (T0 trivial fixes still need a task file).

## 2. Roles
Eleven roles, one file each in `roles/`: product-analyst, requirements-engineer, solution-architect, ui-ux-designer, database-architect, implementation-engineer, integration-engineer, security-engineer, qa-engineer, release-engineer, engineering-auditor. Each role file defines Responsibilities, Boundaries, Deliverables and Approval conditions. Act only within your role. One agent may play several roles over time, but never the author and the auditor of the same work.

## 3. Gates (designer-led sequence)
| Gate | Name | Exit condition |
|---|---|---|
| G0 | Discovery | Problem, stakeholders, scope in/out, open questions recorded |
| G1 | Requirements | REQ ids in ledger with testable acceptance criteria |
| G2 | System Design | Design doc reviewed; ADRs accepted; threat model for T2 |
| G3 | Technical Planning | Tasks with file ownership, dependencies, tests defined |
| G4 | Implementation | Code and tests meet acceptance criteria; task report filed |
| G5 | Integration | Components connected; integration tests pass; mocks removed |
| G6 | Verification | Independent auditor re-ran tests, gates and /unslop audit |
| G7 | Production Readiness | `seos.py readiness --release` passes; security sign-off |

Documentation is proportional to risk: T0 trivial (typo, config tweak, no behaviour change) skips G0-G3; T1 standard feature uses a short design; T2 high risk (auth, payments, data model, multi-tenant, public API, file upload) needs the full set including threat model. Do not add diagrams to trivial changes.

**Enforcement rule:** no T1/T2 implementation or integration task may be IN_PROGRESS or DONE until its requirement is APPROVED (design and acceptance criteria reviewed, `approved_by` recorded). `python3 scripts/seos.py tasks` checks this.

## 4. Implementation protocol
- Understand existing code before editing; follow the established architecture; reuse existing components.
- No speculative abstractions, no unnecessary dependencies, no replacing a working system without written justification.
- Keep backward compatibility where required. Handle errors explicitly. Validate inputs and permissions.
- Add tests for changed behaviour. Update docs and traceability in the same change.
- Every task has: scope, file ownership, dependencies, acceptance criteria, test requirements, completion evidence.

## 5. Multi-agent coordination
- One authoritative owner per task. The ledger is the single source of truth for requirements.
- Explicit file ownership: two IN_PROGRESS tasks may not list the same file. Need a file someone else owns? Ask the owner or the architect; do not edit it.
- Dependencies are declared in `depends_on`; a task cannot start until they are DONE.
- No silent API-contract changes and no undocumented architecture changes: both need an ADR (`docs/decisions/`).
- Integration checkpoint at G5; independent verification at G6 by a different agent.
- Report with a structured task report (`tasks/reports/<TASK-ID>.md`, template `templates/task-report.md`): Objective, Files inspected, Files changed, Decisions made, Tests executed, Test results, Known limitations, Remaining dependencies, Evidence. Vague progress statements are not reports.
- When blocked: stop, write the exact blocker and the decision needed, set the status to BLOCKED. Do not continue past an unresolved critical architecture decision.

## 6. /unslop
Permanent quality-control skill (`.claude/skills/unslop/SKILL.md`, command `/unslop [audit|remediate|verify]`). It finds duplicate code, dead code, placeholders presented as complete, fake integrations, hardcoded temporary values, mock data in production paths, broken navigation, unused dependencies, empty exception handlers, weak validation, missing authorization checks, unverified assumptions and docs that contradict behaviour. Rules: inspect before modifying; separate intentional legacy from accidental debt; find dependents before removing anything; preserve behaviour unless a correction is justified; no cosmetic rewrites; run tests after every meaningful change; report unresolved items honestly. Unusual or old code is not evidence of slop.

## 7. Quality gates
Run `python3 scripts/seos.py all` (docs, skills, ledger, tasks, decisions, readiness) and `python3 -m unittest discover tests`. CI runs them. Never write that a gate passed unless you ran it and saw the output.

## 8. Completion ledger
Statuses: NOT_STARTED, DISCOVERY, DESIGNED, APPROVED, IMPLEMENTING, IMPLEMENTED, TESTING, VERIFIED, BLOCKED, DEFERRED. Rules enforced by `seos.py ledger`:
- VERIFIED needs evidence entries and an independent `verified_by` (engineering-auditor or human), never a task owner of that requirement.
- Implemented, tested, integrated and production-ready are separate measures; `python3 scripts/seos.py report` writes `ledger/COMPLETION_REPORT.md` from evidence only.
- Only the Engineering Auditor (or a human) sets VERIFIED.

## 9. Security and production readiness
Before release complete `docs/production-readiness.md` (template `templates/production-readiness.md`): authentication, authorization, tenant isolation, input validation, secrets, database integrity, API security, file uploads, logging and monitoring, backup and recovery, performance, deployment configuration, failure recovery. A checked item must carry `(evidence: ...)`; N/A items carry a reason.

## 10. Never
Rewrite the repository without need; produce documents without mechanisms; claim tests passed without running them; invent requirements; mark unfinished work complete; change architecture silently; remove code without dependency analysis; hide failures; continue past an unresolved critical decision.

## 11. Stack neutrality
This governance assumes no language, framework, database or host. Stack specifics live in `adapters/` and are selected via `adapter` in `.ai-seos/config.json`.

## Agent skills and commands
Focused, reusable workflows live in `.claude/skills/` with command wrappers in `.claude/commands/`; read the relevant `SKILL.md` when using one. These workflows are subordinate to this file, role boundaries, task ownership, ledger approval, and evidence rules.
For Django model/migration drift, tenant-schema reconciliation, or migration startup ordering, use `.claude/skills/django-migration-safety/SKILL.md` before implementation. `CLAUDE.md` lists the available skills and commands.
