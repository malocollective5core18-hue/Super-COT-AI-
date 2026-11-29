---
name: task-report
description: Produce the structured task report required when finishing any task (objective, files inspected and changed, decisions, tests executed and results, limitations, remaining dependencies, evidence). Use at the end of every task instead of a progress summary.
---

# Task report

Create `tasks/reports/<TASK-ID>.md` from `templates/task-report.md`. A task cannot be DONE without it (`python3 scripts/seos.py tasks` checks).

Rules:
- List files you actually inspected and actually changed (use `git diff --stat`).
- Tests executed: the exact commands. Test results: the real output summary (counts, failures). If you did not run tests, say so; do not write that they passed.
- Known limitations and remaining dependencies must be honest and specific.
- Evidence: commit hash, command output, file paths. Evidence must be re-checkable by someone else.
- Never mark the requirement VERIFIED; hand over to the Engineering Auditor.
