# Design: AI-SEOS stabilization

## Context
The existing architecture is Python standard-library scripts, JSON ledger, Markdown governance, stack adapters, and Agent Skills/commands. Preserve it. Existing requirements REQ-SEOS-001 through REQ-SEOS-008 are the traceability source.

## Findings and response
- Completion report is stale at seven requirements while ledger has eight; regenerate from `scripts/seos.py report` and review the report.
- Installer overwrites an existing `AGENTS.seos.md`/`CLAUDE.seos.md` merge target; skip existing merge targets and add a regression test.
- Skill directory metadata passes `seos.py skills`, but command-to-skill references need explicit validation and regression coverage.
- Single-agent role switching does not require active role in the structured task report; add a report field and keep self-audit separate from independent verification.
- Four adapters exist. Generic is a fill-in template; Django and Laravel have core commands; Node/React is partial. No project fixtures or framework installations exist to prove their commands. Document limits and unsupported priorities without guessing commands.
- CI is configured but no GitHub run evidence is available in this session; keep readiness unchecked and release status blocked.

## Work plan
| Task | Requirement | Risk | Scope |
|---|---|---|---|
| TASK-0010 | REQ-SEOS-007 | T1 | Installer merge-target no-overwrite correction and regression test |
| TASK-0011 | REQ-SEOS-008 | T1 | Single-agent active-role reporting; command-to-skill validation and tests |
| TASK-0012 | REQ-SEOS-007 | T1 | Adapter inventory, detection/applicability and verification limitations |
| TASK-0013 | REQ-SEOS-005 | T1 | Regenerate completion report, correct readiness wording, write final engineering report |

Tasks are sequenced to keep one authoritative file owner active at a time. Each follow-up task names its own files, dependencies, tests or waiver, acceptance criteria, and evidence requirements.

## Constraints
- Do not promote any requirement to VERIFIED; the executor is not independent.
- Do not mark integrated or production-ready without evidence.
- Do not claim CI success, framework adapter execution, or production readiness without direct evidence.
- Do not alter external GitHub state or push commits.

## Verification
Run `python3 -m unittest discover tests -v`, each `seos.py` gate, `python3 scripts/unslop_scan.py --fail-on high`, installer dry-run against an isolated temporary directory, and `python3 scripts/seos.py readiness --release`. Preserve failures as findings.
