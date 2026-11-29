---
description: Run /unslop in audit, remediate or verify mode
argument-hint: [audit|remediate|verify] [path]
---
Use the `unslop` skill (.claude/skills/unslop/SKILL.md) in mode "$1" (default: audit) on "$2" (default: the whole repository). Follow its operating rules exactly: inspect first, classify findings, find dependents before removing anything, run tests after each change, and report unresolved issues honestly.
