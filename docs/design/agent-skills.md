# Design: reusable agent skills and commands

## Goal
Provide small, stack-neutral playbooks for high-priority AI-SEOS workflows and command wrappers that make those playbooks easy to invoke.

## Components
- Eight new `.claude/skills/<name>/SKILL.md` files using existing two-field frontmatter.
- Twelve `.claude/commands/<name>.md` files that pass user arguments and delegate to a skill or read-only status procedure.
- `CLAUDE.md` inventory; `AGENTS.md` points agents to the skill collection while retaining its authoritative process.
- One ledger requirement and task provide traceability.

## Constraints and failure handling
- Skills defer to `AGENTS.md`, role files, task ownership, approved requirements/designs, and current ledger state.
- Skills must not claim a gate passed without command output or set integration/readiness/verification flags without evidence.
- Project bootstrap must use `scripts/install.py` dry-run first and rely on its no-overwrite behavior; report skipped/conflicting files.
- Existing skills, validators, schemas, and adapters remain unchanged.

## Acceptance and verification
See REQ-SEOS-008 in `ledger/ledger.json`. Run `python3 scripts/seos.py all` and inspect `git diff` for the required inventory and traceability.
