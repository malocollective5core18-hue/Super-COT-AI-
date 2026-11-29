---
name: integration-check
description: Execute Gate G5 by checking connected components, production-path mocks, integration evidence, and ledger integration state.
---

# Integration check

Role: Integration Engineer. Follow `AGENTS.md`, `docs/process.md`, the approved design/contracts, integration task, and `ledger/ledger.json`.

## Procedure
1. Confirm the requirement is APPROVED, implementation tasks/dependencies are DONE, contracts and ADRs are accepted, and the integration task owns every file to be edited. Stop on ownership conflicts or unresolved contract changes.
2. Trace component connections against the approved design. Search production paths for temporary mocks/stubs and determine whether each is reachable; test fixtures may remain when clearly isolated.
3. Run the integration and contract tests named by the adapter/task. Record exact commands and output; diagnose failures without hiding them.
4. Replace mocks only within owned scope and only where the real or contract-faithful integration exists. File contract mismatches as architect decisions/ADRs rather than silently changing contracts.
5. Set a requirement's `integrated: true` only after components are connected, production-path mocks are absent, and passing integration evidence is recorded in the task report and ledger evidence. Otherwise leave it false and report blockers.
6. Run relevant gates and file `tasks/reports/<TASK-ID>.md` using `templates/task-report.md`.

## Never
- Never equate implemented or unit-tested with integrated.
- Never set `integrated: true` without executed passing integration evidence.
- Never remove test doubles that are intentionally isolated in tests.
- Never change API contracts unilaterally or edit unowned files.
