---
name: conflict-resolver
description: Find active task file-ownership conflicts and dependency deadlocks, then recommend a safe owner or dependency resolution.
---

# Conflict resolver

Use `tasks/`, `ledger/ledger.json`, `AGENTS.md`, role definitions, and `python3 scripts/seos.py tasks` as sources of truth. Begin read-only.

## Procedure
1. Read every task frontmatter. Group `IN_PROGRESS` tasks by each path in `files`; report any path claimed by more than one active task with task IDs, owners, and status.
2. Build the dependency graph from `depends_on`. Identify unknown task IDs, dependencies not DONE for active/completed work, and cycles (deadlocks). Run `python3 scripts/seos.py tasks` and capture the result.
3. For each conflict, recommend a safe resolution: agree a single file owner, split ownership by concrete paths, sequence tasks using a dependency, or ask the Solution Architect/human to resolve scope. Do not change ownership or status without authorization from the task owners/architect.
4. For a cycle, explain the cycle and propose a valid ordering or scope change; dependencies must reflect real prerequisites. Do not delete dependencies just to make the gate pass.
5. Record findings, evidence, recommended decision-maker, and any edits authorized in a task report. Re-run the task gate after an approved correction.

## Never
- Never edit files owned by another active task.
- Never silently reassign ownership, mark tasks DONE, or remove a genuine dependency.
- Never describe a proposed resolution as applied until owners approve and the task/gate output confirms it.
