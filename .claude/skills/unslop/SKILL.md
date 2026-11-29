---
name: unslop
description: Audit, remediate and verify AI-generated slop (duplicate or dead code, fake integrations, placeholders, mock data in production, empty error handlers, weak validation, missing authorization, docs that contradict behaviour). Use for /unslop, code-quality reviews, and before verification or release.
---

# /unslop

Permanent quality-control skill. Three modes: **audit** (read-only), **remediate** (change code), **verify** (prove nothing broke). Default to audit when the mode is not given.

## What counts as slop
Duplicate implementations; dead code; unnecessary abstractions; placeholder functionality presented as complete; fake API integrations; hardcoded temporary values; mock data reachable in production; broken navigation; unused dependencies; inconsistent naming; unnecessary complexity; misleading comments; empty exception handlers; weak validation; incomplete error handling; missing authorization checks; unverified assumptions; documentation that contradicts behaviour.

## Operating rules
1. Inspect before modifying. Read the code, its callers and its tests.
2. Classify every finding: **ACCIDENTAL** (debt, safe to fix), **INTENTIONAL_LEGACY** (looks odd but preserves required behaviour; leave it, document why) or **UNKNOWN** (do not touch; ask or investigate).
3. Odd or old is not slop. Critical infrastructure often looks unconventional. Never delete code just because it looks unusual.
4. Find dependents (imports, routes, templates, config, migrations, scripts, external consumers) before removing anything.
5. Preserve behaviour unless a correction is explicitly justified in the report.
6. No cosmetic rewrites that add risk. Smallest change that removes the problem.
7. Run the relevant tests after every meaningful change. If no test covers it, write one first or say so.
8. Report unresolved issues honestly. Never claim a clean result you did not check.

## Mode 1: audit (read-only)
1. `python3 scripts/unslop_scan.py --format md` for heuristic suspects (the scanner never edits anything and misses semantic slop).
2. Review beyond the scanner: duplicate logic, fake or stubbed integrations (do calls reach a real service?), navigation targets that do not exist, unused dependencies (compare manifest to imports), authorization on every protected route, validation at boundaries, docs vs behaviour.
3. Write findings to `docs/audit/unslop-<date>.md`: id, location, evidence, classification, risk, proposed fix, dependents found.
4. Do not edit source in this mode.

## Mode 2: remediate
1. Start from an audit report; confirm each ACCIDENTAL item still reproduces.
2. Work through items one at a time, each in its own small change with its own test run. Respect task file ownership (see AGENTS.md); if the file is owned by another active task, stop and coordinate.
3. Record each change and test result in the report. Items you chose not to change stay open with the reason.
4. Never reset, force-push or delete unrelated work.

## Mode 3: verify
1. Re-run the full test suite and `python3 scripts/seos.py all`.
2. Re-run the scanner and compare with the audit: every finding is fixed, justified as INTENTIONAL_LEGACY, or still open.
3. Spot-check behaviour for changed areas (run the app or the specific command, do not only read the diff).
4. Output a short verdict: counts fixed / justified / open, test output, and any regression risk.

## Report format
Objective, Files inspected, Files changed, Findings (with classification), Tests executed, Test results, Unresolved issues, Evidence. Use the same sections as `templates/task-report.md`.
