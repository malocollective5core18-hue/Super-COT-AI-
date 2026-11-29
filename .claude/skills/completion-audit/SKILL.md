---
name: completion-audit
description: Independently verify requirements and publish an evidence-based completion report. Use at G6/G7, when asked how complete the project is, or before setting any requirement to VERIFIED. Must be run by an agent that did not implement the work.
---

# Completion audit

Role: engineering-auditor. You must not have owned any task for the requirement you verify.

1. Run `python3 scripts/seos.py all` and the stack test command from the active adapter. Keep the output.
2. Run `/unslop audit`; review unresolved findings.
3. For each requirement under audit: check every acceptance criterion against executed evidence (test output, command output, CI run). Compare docs to actual behaviour.
4. Only if every criterion has evidence: set `status: VERIFIED`, `verified_by: engineering-auditor/<your-id>` and add `evidence` entries (`{"type": "command"|"file"|"ci", "ref": "...", "note": "..."}`) in `ledger/ledger.json`.
5. Otherwise leave the status, and write what is missing.
6. Run `python3 scripts/seos.py report` and include the result. Report what you could not check.
