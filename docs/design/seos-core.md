# Design: AI-SEOS core (risk T1)

## Problem
Agents produce code without agreed design, overlap on files, and report optimistic completion.

## Components
- `AGENTS.md`, `roles/`, `docs/process.md`: governance rules (documents).
- `scripts/seos.py`: gates (docs, skills, ledger, tasks, decisions, readiness) and the completion report.
- `scripts/unslop_scan.py` and `.claude/skills/unslop`: slop detection and remediation procedure.
- `scripts/install.py`: non-destructive installation into other projects.
- `ledger/ledger.json`, `tasks/`, `docs/decisions/`: machine-checked state.
- `.github/workflows/seos.yml`: CI wiring.

## Data
Ledger and config are JSON (stdlib parsing, no dependencies). Tasks, ADRs, roles and skills are Markdown with a small frontmatter subset.

## Failure scenarios
Missing or invalid files produce FAIL with the file name. The validators exit 1 on any FAIL. The scanner is heuristic and reports suspects only; it never edits code.

## Limits
Validators check structure and consistency, not whether a human really reviewed a design. `approved_by` and `verified_by` are recorded claims; independence of the verifier is checked only by owner identity.

## Acceptance criteria
See `ledger/ledger.json` (REQ-SEOS-001 to REQ-SEOS-007).
