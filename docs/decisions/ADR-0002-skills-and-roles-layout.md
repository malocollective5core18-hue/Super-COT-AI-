---
id: ADR-0002
title: Roles as plain documents, skills in .claude/skills
status: accepted
date: 2026-11-29
---
# ADR-0002
## Context
Agents other than Claude Code must be able to read the roles; Claude Code discovers skills only in `.claude/skills`.
## Options considered
Everything under `.claude`; everything under `roles/`; roles in `roles/` plus skills in `.claude/skills/`.
## Decision
Role definitions are tool-neutral Markdown in `roles/`; procedural skills live in `.claude/skills/` with commands in `.claude/commands/`. `AGENTS.md` is authoritative and `CLAUDE.md` imports it.
## Consequences
Roles are portable. Skills are specific to Claude Code's layout, but remain readable Markdown for other tools.
