# AI-SEOS: AI Software Engineering Operating System

One authoritative, stack-neutral engineering process for AI agents and humans: designer-led gates (G0-G7), eleven governed roles, multi-agent coordination rules, a permanent `/unslop` quality skill, automated quality gates and an evidence-based completion ledger.

It is a working mechanism, not only documents: `scripts/seos.py` fails the build when a substantial task starts before its design is approved, when two active tasks own the same file, when a task is "done" without tests, evidence and a report, or when a requirement is "verified" without independent evidence.

## Quick start
```
python3 scripts/seos.py all                 # run all gates (Python 3.8+, no dependencies)
python3 -m unittest discover tests          # run the framework's own tests
python3 scripts/unslop_scan.py              # read-only slop scan
python3 scripts/seos.py report              # write ledger/COMPLETION_REPORT.md
```
Add to another project without overwriting anything: `python3 scripts/install.py /path/to/project --dry-run`. Publish this repo: see `docs/install.md`.

## Layout
| Path | Purpose |
|---|---|
| `AGENTS.md` / `CLAUDE.md` | Authoritative governance (CLAUDE.md imports it) |
| `roles/` | 11 role definitions |
| `docs/process.md` | Gates, risk tiers, field reference |
| `templates/` | Discovery, PRD, SRS, design, ADR, task, task report, threat model, readiness |
| `ledger/ledger.json` | Requirement ledger (single source of truth) |
| `tasks/`, `tasks/reports/` | Task ownership and structured reports |
| `docs/decisions/` | Architecture decision records |
| `.claude/skills/`, `.claude/commands/` | Reusable workflows including `django-migration-safety`; `/django-migration-safety` invokes the Django/PostgreSQL migration recovery procedure |
| `scripts/` | `seos.py` gates and report, `unslop_scan.py`, `install.py` |
| `adapters/` | Stack-specific commands (generic, Django, Laravel, Node/React) |
| `.github/workflows/seos.yml` | CI |

## Honest status
See `docs/audit/BUILD_REPORT.md` and `ledger/COMPLETION_REPORT.md`. Nothing is marked VERIFIED: the framework was written and self-reviewed by one agent, so independent verification is still outstanding.
