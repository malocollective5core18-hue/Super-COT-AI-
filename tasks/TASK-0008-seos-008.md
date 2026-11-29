---
id: TASK-0008
requirement: REQ-SEOS-008
kind: implementation
risk: T1
owner: implementation-engineer
status: DONE
files: [AGENTS.md, CLAUDE.md, docs/requirements/discovery-agent-skills.md, docs/design/agent-skills.md, ledger/ledger.json, tasks/TASK-0008-seos-008.md, .claude/skills/role-switch/SKILL.md, .claude/skills/new-requirement/SKILL.md, .claude/skills/code-review/SKILL.md, .claude/skills/integration-check/SKILL.md, .claude/skills/security-review/SKILL.md, .claude/skills/release-checklist/SKILL.md, .claude/skills/conflict-resolver/SKILL.md, .claude/skills/project-bootstrap/SKILL.md, .claude/commands/]
depends_on: []
acceptance_criteria: [Eight new focused skills have valid metadata and actionable rules, twelve requested command files delegate correctly, CLAUDE.md inventories all skills and commands, AGENTS.md points to the skill set, ownership and approval boundaries are explicit, seos.py all passes]
tests: [scripts/seos.py]
evidence: [python3 scripts/seos.py all: PASS; 0 failures and 1 existing readiness warning]
---
# TASK-0008: Complete reusable Agent Skills layer

## Scope
Add the requested skills and command wrappers, update inventories, and preserve existing governance and validators.

## Out of scope
Changing existing skills, seos.py, role definitions, install behavior, or adapter-specific behavior.

## Notes
REQ-SEOS-008 is approved by the requesting human for this scoped documentation/workflow change.
