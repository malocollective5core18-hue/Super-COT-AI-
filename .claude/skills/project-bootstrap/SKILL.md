---
name: project-bootstrap
description: Identify a project's stack, select or recommend an AI-SEOS adapter, initialize missing config/ledger/task scaffolding, and install without overwriting files.
---

# Project bootstrap

Use for a project being onboarded to AI-SEOS. Read `docs/install.md`, `docs/customization.md`, `.ai-seos/config.json` if present, `ledger/ledger.json`, `tasks/`, and `scripts/install.py` before changes.

## Procedure
1. Inspect repository manifests, source layout, existing CI, governance files, ledger, and tasks. Identify project type only from evidence. If ambiguous or multiple stacks are present, present the adapter recommendation and its evidence before changing adapter config.
2. Select an existing adapter from `adapters/` that matches the project. Preserve unknown/custom adapter settings. Never invent a stack command; use adapter documentation.
3. Run `python3 scripts/install.py --dry-run` first and inspect its proposed actions. The installer must never overwrite existing files. If the desired project is not the installer target, follow `docs/install.md`; do not point it at a live project without confirming the target.
4. Create `.ai-seos/config.json` only when absent, using the selected adapter and schema-compatible paths/roles. Initialize the ledger with schema and an empty requirements list only when absent. Add a first task only when there is an approved requirement and an assigned scope; do not create placeholder work.
5. Run `python3 scripts/install.py` only after reviewing dry-run actions and confirming the target paths are appropriate. Existing files should be preserved; record skipped/conflicting paths.
6. Run `python3 scripts/seos.py all` in the target project. Report exact output, adapter evidence, files created/skipped, and any manual decisions needed.

## Never
- Never overwrite, truncate, or delete existing project files or configuration.
- Never replace a custom adapter or ledger with defaults.
- Never fabricate requirement approval, acceptance criteria, tasks, or stack commands.
- Never treat installer output as proof that the resulting project gates pass.
