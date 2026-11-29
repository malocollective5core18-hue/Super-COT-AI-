# Example: adding "password reset by email" (T2)

1. **G0** Product Analyst writes `docs/requirements/discovery-password-reset.md`; open question: token lifetime (owner: security-engineer).
2. **G1** Requirements Engineer adds `REQ-AUTH-001` to the ledger (status DISCOVERY -> DESIGNED) with criteria: token expires in the agreed time; token is single use; response is identical for known and unknown emails.
3. **G2** Solution Architect writes `docs/design/password-reset.md`; Security Engineer writes the threat model; ADR-0003 (token storage) goes proposed -> accepted. A reviewer sets the requirement APPROVED with `approved_by`.
4. **G3** Architect creates TASK-0010 (implementation, files: `auth/reset.*`), TASK-0011 (integration with the mail provider, depends_on TASK-0010).
5. **G4** Implementation Engineer sets TASK-0010 IN_PROGRESS. `seos.py tasks` now enforces the design gate and file ownership. Done: tests added, report in `tasks/reports/TASK-0010.md`, status DONE.
6. **G5** Integration Engineer wires the real mail provider, removes the stub, sets `integrated: true` after the integration test passes.
7. **G6** QA supplies evidence; Engineering Auditor (a different agent) re-runs `seos.py all`, `/unslop audit` and the tests, then sets VERIFIED with `verified_by` and evidence.
8. **G7** Release Engineer completes the readiness checklist; `seos.py readiness --release` passes.
