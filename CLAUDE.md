# CLAUDE.md

@AGENTS.md

Claude Code notes:
- Skills live in `.claude/skills/`: `unslop`, `design-first`, `task-report`, `completion-audit`, `role-switch`, `new-requirement`, `code-review`, `integration-check`, `security-review`, `release-checklist`, `conflict-resolver`, `project-bootstrap`, and `django-migration-safety`.
- Commands in `.claude/commands/`: `/unslop`, `/seos-check`, `/role-switch`, `/new-requirement`, `/code-review`, `/integration-check`, `/security-review`, `/release-checklist`, `/conflict-resolver`, `/project-bootstrap`, `/django-migration-safety`, `/design-first`, `/task-report`, `/completion-audit`, and `/seos-status`.
- Other coding agents can read the same `SKILL.md` procedures directly; skills do not supersede role definitions, task ownership, or `AGENTS.md`.
- Before editing, find your task in `tasks/` and confirm the design gate with `python3 scripts/seos.py tasks`.
- Stack-specific commands (test, lint, migrate) come from the active adapter in `adapters/`.
- Do not mark a gate as passed unless you ran it in this session.
