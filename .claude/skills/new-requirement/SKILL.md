---
name: new-requirement
description: Turn a feature request into proportionate discovery, risk classification, and traceable ledger requirements with testable acceptance criteria.
---

# New requirement

Use with the Product Analyst and Requirements Engineer role definitions. `AGENTS.md`, `docs/process.md`, `templates/discovery.md`, `templates/design.md`, `templates/prd.md`, `templates/srs.md`, `templates/threat-model.md`, `templates/task.md`, and `ledger/ledger.json` govern the work.

## Procedure
1. Read the request, repository state, existing requirements, tasks, and relevant code/docs. Check status and branch before edits. Confirm the assigned task and file ownership.
2. Classify risk: T0 for no-behavior changes; T1 for ordinary features/bug fixes; T2 for authentication, authorization, payments, data models, multi-tenancy, public APIs, file uploads, or comparable high-risk work.
3. For T1/T2, create `docs/requirements/discovery-<topic>.md` from `templates/discovery.md`, recording problem, stakeholders, scope in/out, measurable outcomes, open questions, and explicit assumptions. T0 may record a compact discovery note in the task.
4. Convert only established needs into ledger entries with unique `REQ-...` IDs, role owner, risk, testable acceptance criteria, relevant tests, and linked design. Keep unresolved facts as open questions; don't fabricate requirements.
5. Use a proportionate design: short design for T1; full design plus threat model and needed ADRs for T2. Create tasks with file ownership, dependencies, acceptance criteria, tests, and evidence expectations.
6. Request review from an authorized human or different role/agent. Only after review record `status: APPROVED` and a truthful `approved_by`. Run `python3 scripts/seos.py all` and fix reported failures.

## Never
- Never start T1/T2 implementation or integration before the requirement is APPROVED.
- Never set VERIFIED; that belongs to an independent Engineering Auditor or human with evidence.
- Never mark open questions as decisions or silently accept an ADR.
- Never claim a gate passed without running it and preserving the result.
