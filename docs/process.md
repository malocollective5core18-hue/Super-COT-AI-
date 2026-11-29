# AI-SEOS process

Authoritative rules are in `AGENTS.md`; this file gives the working detail.

## Risk tiers
| Tier | Examples | Required artefacts |
|---|---|---|
| T0 | typo, comment, config value, no behaviour change | task file, tests or `tests_waiver` |
| T1 | normal feature or bug fix | short design (`templates/design.md`), acceptance criteria, ADR only if a decision is made |
| T2 | authentication, authorization, payments, data model change, multi-tenant, public API, file upload | full design, ADRs, threat model, security review |

## Gates in detail
**G0 Discovery** (Product Analyst): business problem, stakeholders and users, scope in/out, open questions. Output: `docs/requirements/discovery-<topic>.md`.

**G1 Requirements** (Requirements Engineer): PRD and SRS; one ledger entry per requirement with id `REQ-...`, functional and non-functional requirements, acceptance criteria. Status DESIGNED is not allowed without acceptance criteria.

**G2 System Design** (Architect, UI/UX, Database, Security): user journeys and interaction specs, domain model, ERD, API contracts, component architecture, sequence and state diagrams where they reduce risk, trust boundaries, failure scenarios. Review sets status APPROVED and `approved_by`.

**G3 Technical Planning** (Architect): break work into tasks (`templates/task.md`) with file ownership, `depends_on`, tests and acceptance criteria.

**G4 Implementation** (Implementation Engineer): follow `AGENTS.md` section 4; file a task report.

**G5 Integration** (Integration Engineer): connect components, replace mocks, run integration tests; set `integrated: true` only after they pass.

**G6 Verification** (QA + Engineering Auditor): QA supplies evidence; the auditor re-runs tests, `seos.py all` and `/unslop audit`, then sets VERIFIED with `verified_by` and evidence.

**G7 Production Readiness** (Release + Security): complete `docs/production-readiness.md`; `seos.py readiness --release` must pass.

## Lifecycle of a requirement
NOT_STARTED -> DISCOVERY -> DESIGNED -> APPROVED -> IMPLEMENTING -> IMPLEMENTED -> TESTING -> VERIFIED. BLOCKED needs a `blocker`; DEFERRED needs a `reason`.

## Source of truth
Requirements: `ledger/ledger.json`. Decisions: `docs/decisions/`. Work: `tasks/`. Reports: `tasks/reports/`. Process: `AGENTS.md`.

## Ledger fields
`id, title, status, owner, risk, design, decisions[], acceptance[], tests[], evidence[{type,ref,note}], integrated, production_ready, approved_by, verified_by, blocker, reason, threat_model`

## Task fields
`id, requirement, kind (design|implementation|integration|verification|other), risk (T0|T1|T2), owner, status (PLANNED|IN_PROGRESS|DONE|BLOCKED), files[], depends_on[], acceptance_criteria[], tests[], tests_waiver, evidence[]`
