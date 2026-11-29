---
name: code-review
description: Perform a structured, evidence-based review against AI-SEOS governance, approval gates, task ownership, tests, and unslop criteria.
---

# Code review

Review the submitted diff and its context read-only. Follow `AGENTS.md`, the task and role files, `ledger/ledger.json`, relevant design/ADRs, and `.claude/skills/unslop/SKILL.md`.

## Review procedure
1. Read current status/branch, task, requirement, design, ADRs, and changed files plus relevant callers/tests. Identify whether you are independent of the implementation.
2. Check the requirement is APPROVED for T1/T2 implementation/integration; task scope and file ownership match; dependencies are DONE; no two active tasks own the same file.
3. Compare behavior with acceptance criteria and approved design. Check validation, permissions, error handling, backward compatibility, docs/traceability, and applicable role boundaries.
4. Inspect tests and evidence. Confirm commands and results exist; do not treat a listed command or self-report as proof. Check reports and evidence locations.
5. Apply unslop audit criteria: duplicates, dead code, fake integrations, production mocks, placeholders, weak validation, empty exception handlers, unused dependencies, and docs that contradict behavior. Classify uncertain findings rather than changing them.
6. Report findings first, ordered by severity, with file/line, evidence, impact, and a concrete recommendation. Then note approval/ownership/test/evidence gaps and a concise summary. If there are no findings, say what was reviewed and what was not verified.

## Never
- Never edit reviewed code in review mode.
- Never approve work you authored or owned as its independent auditor.
- Never infer passing tests from code inspection.
- Never mark VERIFIED or integrated without the evidence required by the governing role and ledger.
