---
id: TASK-0007
requirement: REQ-SEOS-007
kind: implementation
risk: T1
owner: implementation-engineer
status: DONE
files: [scripts/install.py, adapters/]
depends_on: []
acceptance_criteria: [Governance contains no stack-specific assumptions; adapters supply stack commands, install.py never overwrites existing files and writes AGENTS.seos.md/CLAUDE.seos.md when they exist, install.py --dry-run writes nothing]
tests: [tests/test_seos.py]
evidence: [python3 -m unittest discover tests; python3 scripts/seos.py all]
---
# TASK-0007: Reusable across stacks and installable without overwriting files

## Scope
Build-time task for the AI-SEOS framework itself.
