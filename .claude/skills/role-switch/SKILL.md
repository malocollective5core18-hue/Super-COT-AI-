---
name: role-switch
description: Assume one of the eleven repository roles for a task while enforcing that role's boundaries, ownership, and independent-audit rules.
---

# Role switch

Use this before acting in a role or when the task's role changes. Read the selected `roles/<role-id>.md` and follow it together with `AGENTS.md`; this skill does not grant authority beyond the task or role.

## Procedure
1. Select exactly one role from `roles/README.md` and `.ai-seos/config.json`. Read its Responsibilities, Boundaries, Deliverables, and Approval conditions.
2. Read the task file and ledger requirement. Confirm the task is assigned to the selected role, its dependencies are DONE, and the requirement is APPROVED before T1/T2 implementation or integration.
3. Confirm every file to edit is listed in the task's `files`. Check active tasks for file ownership conflicts. Coordinate with the owner or architect rather than editing another task's files.
4. State the active role and its deliverable in your work notes. If asked to change roles, close out or hand off current work and repeat these checks.
5. Record evidence and limitations in the task report. Do not claim approvals, tests, or gate completion without their actual evidence.

## Auditor separation
An agent that authored or owned work for a requirement must not act as that requirement's Engineering Auditor or set it VERIFIED. Assign verification to a different agent or human. A role change cannot erase prior authorship or ownership.

## Never
- Never work outside the selected role's Boundaries or task file list.
- Never infer permission to edit a file from role membership alone.
- Never combine implementation ownership and independent audit of the same requirement.
- Never mark a requirement VERIFIED unless acting as an eligible independent Engineering Auditor with evidence.
