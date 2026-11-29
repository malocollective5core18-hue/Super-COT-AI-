# Completion report

Generated from `ledger/ledger.json`. Percentages count requirements by evidence-backed status, not lines of code.
Gate checks are NOT executed by this report; run `python3 scripts/seos.py all` for that.

## Summary

| Measure | Count | Share of in-scope |
|---|---|---|
| Requirements in scope (excl. DEFERRED) | 7 | |
| Implemented (status >= IMPLEMENTED) | 7 | 100% |
| Tested (status >= TESTING with test paths) | 6 | 86% |
| Integrated (flag) | 0 | 0% |
| Verified (independent, evidenced) | 0 | 0% |
| Production-ready (flag) | 0 | 0% |

## By status

| Status | Count |
|---|---|
| NOT_STARTED | 0 |
| DISCOVERY | 0 |
| DESIGNED | 0 |
| APPROVED | 0 |
| IMPLEMENTING | 0 |
| IMPLEMENTED | 1 |
| TESTING | 6 |
| VERIFIED | 0 |
| BLOCKED | 0 |
| DEFERRED | 0 |

## Requirements

| ID | Title | Status | Integrated | Prod-ready | Gap to VERIFIED |
|---|---|---|---|---|---|
| REQ-SEOS-001 | Governance, roles and templates are present and readable by coding agents | TESTING | no | no | needs independent verification with evidence |
| REQ-SEOS-002 | Designer-led process is enforced for T1/T2 work | TESTING | no | no | needs independent verification with evidence |
| REQ-SEOS-003 | /unslop skill with audit, remediation and verification modes plus a read-only scanner | TESTING | no | no | needs independent verification with evidence |
| REQ-SEOS-004 | Automated quality gates with truthful exit codes | TESTING | no | no | needs independent verification with evidence |
| REQ-SEOS-005 | Completion ledger and evidence-based report | TESTING | no | no | needs independent verification with evidence |
| REQ-SEOS-006 | CI runs the gates, tests and scanner | IMPLEMENTED | no | no | next: advance past IMPLEMENTED |
| REQ-SEOS-007 | Reusable across stacks and installable without overwriting files | TESTING | no | no | needs independent verification with evidence |
