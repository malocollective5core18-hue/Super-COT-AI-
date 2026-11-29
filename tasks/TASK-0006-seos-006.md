---
id: TASK-0006
requirement: REQ-SEOS-006
kind: implementation
risk: T1
owner: release-engineer
status: DONE
files: [.github/workflows/seos.yml]
depends_on: []
acceptance_criteria: [Workflow runs seos.py all; the unit tests and unslop_scan.py --fail-on high on push and pull request, Workflow succeeds on GitHub (NOT yet demonstrated: repository has not been pushed)]
tests: []
tests_waiver: CI workflow can only be executed by GitHub Actions; not yet run
evidence: [workflow file written; execution on GitHub pending]
---
# TASK-0006: CI runs the gates, tests and scanner

## Scope
Build-time task for the AI-SEOS framework itself.
