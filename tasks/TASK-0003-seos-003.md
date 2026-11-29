---
id: TASK-0003
requirement: REQ-SEOS-003
kind: implementation
risk: T1
owner: implementation-engineer
status: DONE
files: [.claude/skills/unslop/SKILL.md, scripts/unslop_scan.py, .claude/commands/unslop.md]
depends_on: []
acceptance_criteria: [Skill has valid metadata and documents the three modes and operating rules, Scanner reports empty handlers; hardcoded credentials; TODO markers; mock data and local URLs, Scanner never modifies files and can fail CI on a chosen severity]
tests: [tests/test_seos.py]
evidence: [python3 -m unittest discover tests; python3 scripts/seos.py all]
---
# TASK-0003: /unslop skill with audit, remediation and verification modes plus a read-only scanner

## Scope
Build-time task for the AI-SEOS framework itself.
