---
name: design-first
description: Run the designer-led sequence G0-G3 (discovery, requirements, system design, technical planning) sized to risk before any substantial implementation. Use when starting a feature or when asked to implement something with no approved design.
---

# Design first

Use before any T1 or T2 implementation. Documentation is proportional to risk; do not add diagrams to trivial work.

1. Classify risk: T0 trivial, T1 standard, T2 high (auth, payments, data model, multi-tenant, public API, file upload).
2. G0: fill `templates/discovery.md`. List open questions; do not invent answers.
3. G1: add ledger entries (`REQ-...`) with testable acceptance criteria. Draft PRD/SRS from `templates/prd.md` and `templates/srs.md` only as far as risk requires.
4. G2: fill `templates/design.md`: user journeys, UX states, domain model and ERD, API contracts, components, sequence or state diagrams where they reduce risk, trust boundaries, failure scenarios. T2 also needs `templates/threat-model.md`. Record each decision as an ADR (`templates/adr.md`).
5. G3: create tasks from `templates/task.md` with file ownership, `depends_on`, tests and acceptance criteria.
6. Ask a human or a different agent to review; set the requirement to APPROVED with `approved_by`.
7. Run `python3 scripts/seos.py all` and fix every FAIL.

Stop and report the blocker if a critical architecture decision is unresolved. Do not start implementation.
