---
name: release-checklist
description: Run Gate G7 by checking production-readiness evidence, security sign-off, and the release-mode AI-SEOS readiness gate.
---

# Release checklist

Role: Release Engineer, with Security Engineer sign-off. Follow `AGENTS.md`, `docs/process.md`, `templates/production-readiness.md`, and `docs/production-readiness.md`.

## Procedure
1. Read the ledger, task reports, security findings, and readiness checklist. Confirm evidence references point to real reviewable results.
2. Check every production-readiness item. `[x]` requires `(evidence: ...)`; `[~]` requires `N/A` plus a specific reason. Do not tick items based on plans or unsupported assertions.
3. Confirm security review/sign-off exists and no High/Critical findings remain open. Record unresolved gaps and owners.
4. Run `python3 scripts/seos.py readiness --release` and preserve the exact output. Fix project-owned checklist or decision issues within task scope; do not waive a failure by editing the validator.
5. Report G7 as passed only when the command exits successfully, all checklist claims have evidence, and security sign-off is present. Otherwise report blocked items and evidence needed.

## Never
- Never claim release readiness from `seos.py all`; G7 specifically needs release mode.
- Never fabricate or reuse stale evidence for a changed control.
- Never set `production_ready: true` unless its ledger prerequisites and evidence are satisfied.
- Never hide a failed command or unresolved security finding.
