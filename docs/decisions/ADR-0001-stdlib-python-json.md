---
id: ADR-0001
title: Validators in dependency-free Python; ledger and config in JSON
status: accepted
date: 2026-11-29
---
# ADR-0001
## Context
The framework must work in any stack and install without package managers.
## Options considered
Node tooling; YAML ledger with PyYAML; shell scripts; dependency-free Python with JSON.
## Decision
Python 3.8+ standard library for all scripts; JSON for ledger and config; a minimal frontmatter subset for Markdown files.
## Consequences
No install step and no dependency risk. Ledger is less pleasant to hand-edit than YAML. Python must exist on the machine or CI runner.
