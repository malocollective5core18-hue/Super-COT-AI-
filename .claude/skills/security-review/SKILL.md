---
name: security-review
description: Review T2 work against its threat model and production-readiness controls, recording prioritized security findings and release blockers.
---

# Security review

Role: Security Engineer. Apply this to T2 work and release security sign-off. Use `templates/threat-model.md`, `docs/production-readiness.md`, the approved design/ADR, `AGENTS.md`, and the requirement/task records.

## Procedure
1. Confirm the T2 requirement, approved design, threat model, scope, trust boundaries, and assigned task. Review code and tests within the declared scope; coordinate before editing files owned by another task.
2. Compare actual entry points, actors, assets, trust boundaries, threats, mitigations, and tests with the threat model. Check authentication, authorization, tenant isolation, input validation, secrets, API controls, uploads, logging, data integrity, failure handling, and dependencies as applicable.
3. Review `docs/production-readiness.md`. A checked item must include `(evidence: ...)`; N/A items need a reason. Do not convert an unchecked item into a claim.
4. Write findings to a task report or security review document. For each include ID, location, evidence, risk (Critical/High/Medium/Low), impact, likelihood or rationale, remediation, and verification needed. State explicitly when there are no findings and what was not in scope.
5. Raise findings as owned tasks. Hold security sign-off while any High/Critical finding remains open. Run relevant tests/gates and include exact results; do not set VERIFIED.

## Never
- Never claim security from a checklist alone; inspect implementation and tests.
- Never mark a readiness item complete without evidence or N/A with a reason.
- Never patch code owned by another task without coordination.
- Never sign off while a High/Critical finding is open or unverified.
