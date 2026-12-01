---
name: django-migration-safety
description: Investigate and safely recover Django/PostgreSQL migration drift, including django-tenants schemas and deployment command ordering, without risking existing data.
---

# Django migration safety

Use this skill whenever a task changes Django models or migrations, repairs a database whose schema and migration history disagree, adds startup migrations, or investigates an ORM migration failure. Follow `AGENTS.md`, `docs/process.md`, the approved task/design, the active stack adapter, and the database-architect, QA, security, and release role boundaries. This skill is stack-specific guidance; it does not replace G0-G7 or project-specific design review.

## 1. Establish the facts before editing

1. Read the task, current/historical models, every relevant migration and dependency, recovery command/functions, all callers, tenant router/settings, and deployment configuration. Check branch and `git status`; preserve existing user work.
2. Reproduce the migration plan and exact exception. Separate repository facts, test evidence, operator-provided production evidence, and unverified assumptions. Do not call an operator report an independently verified database fact.
3. Map every relevant schema: public/shared plus every tenant schema registered by the project. Do not assume the failing relation exists only in `public` or that all tenants share one history state.
4. Inspect migration recorder history and PostgreSQL catalog read-only before proposing recovery: columns/types, nullability/lengths, defaults, primary keys, indexes, checks/unique/foreign keys, and data/file references. Use historical migration state for the migration under repair, not only current models.
5. Identify actual deployment settings. A repository `render.yaml` is not proof of the active service command. Determine whether the host service is Blueprint-managed, which repository/branch/path it follows, and whether dashboard overrides exist. Distinguish build, pre-deploy/release, and start phases.

## 2. Design a narrow fail-closed repair

- Do not edit an already released migration to fit a live catalog. Do not use `migrate --fake` as a shortcut.
- Prefer a dedicated, repeatable reconciliation command for a known interrupted schema operation. Validate each affected schema against the migration's historical state before adopting it.
- Compare meaning, not just rendered SQL strings: recognize only explicitly supported equivalents of model defaults, timestamp defaults, and stronger constraints. Confirm required invariants such as singleton keys and positive version/revision ranges remain enforced. Unknown defaults, unknown checks, missing constraints, weaker checks, wrong types, missing columns, unexpected structural objects, and inconsistent migration history must stop with a precise diagnostic.
- When compatible existing tables are adopted, leave tables, rows, primary keys, JSON state, revisions, and external storage references untouched. Create only a specifically missing counterpart when the approved recovery design permits it. Record migration history in the same database transaction as recovery DDL wherever the database supports transactional DDL. Prove rollback on an injected failure.
- Keep public and tenant recovery scoped to the intended schema. Check schema selection/reset behavior on success and failure. Preserve tenant isolation and avoid cross-schema introspection mistakes.

## 3. Verify on disposable PostgreSQL

Use the project dependencies and a disposable PostgreSQL instance compatible with the target major version. Do not point local tests at production credentials or the production database. Do not substitute SQLite for PostgreSQL or django-tenants behavior.

Build tests from the task's acceptance criteria. At minimum cover:

- Fresh schema followed by the ordinary migration.
- Compatible existing public and tenant tables with `0006` recorded and `0007` absent.
- Partial existing tables and registered multi-tenant schemas.
- Compatible explicit defaults, timestamps, singleton constraints, and stronger positive-field checks.
- Missing column, wrong type, missing primary key/required constraint, weaker check, unknown check/default, and unexpected structural changes.
- Missing migration history, missing predecessor, and `0007` recorded without its predecessor.
- Failure during recovery, proving no partial migration record or counterpart table remains.
- Repeated execution, proving idempotency.
- Exact preservation of workbook/object-storage references, JSON state, row IDs, and revisions.
- Command enumeration proving `public` and every registered tenant schema are considered.

Run the focused recovery tests and the full project regression suite. Also run the project's check, migration-drift, compilation, and diff gates when available. Report commands and actual results; do not infer a pass from CI configuration or code inspection.

## 4. Verify deployment command order

Inspect the actual application bootstrap dependencies before choosing order. A common Django pattern is:

1. Build: install dependencies and collect static assets; do not run production database migrations in the build phase.
2. Release/pre-deploy phase, if the host provides one that runs against the intended release database: reconciliation, then required shared migrations, bootstrap operations, tenant migrations, and required provisioning.
3. If there is no suitable release phase, put synchronous initialization in the start command before the application server. Chain required commands with `&&`; use `exec` for the server only after successful initialization.

For a Render/django-tenants service, verify the project's own sequence. Reconciliation must precede every migration that could create the existing relation. Shared migrations may be needed before bootstrap if bootstrap reads shared tables; bootstrap may create or schedule tenants, which affects tenant migration order. Then apply tenant migrations and required provisioning before Gunicorn ASGI starts. Preserve the project's current background-job behavior unless the approved task changes it.

For Render specifically:

- Check service type/plan to determine whether a pre-deploy command is available; do not assume it is.
- Check the linked Blueprint, repo, branch, YAML path, Auto Sync state, and the existing resource mapping. A dashboard-managed service may keep commands that differ from `render.yaml`; a push may not synchronize it. Blueprint sync can apply configuration and trigger a redeploy, so review the diff first.
- If service settings are managed in the Dashboard, update and verify its actual Build and Start Commands explicitly after authorization. Never claim the live service is synchronized based only on a repository diff.
- Do not use a transaction-pooling connection for schema-sensitive DDL if it breaks `search_path`; follow project guidance for an approved direct/session connection without printing credentials.

## 5. Report honestly

Record the confirmed root cause, inferred causes, schemas covered, files changed, exact tests/results, data-preservation evidence, migration-history outcome, deployment configuration checked, and remaining blockers. State explicitly whether production was accessed, migrations were run, or a deployment occurred. Local tests do not prove the live database or host configuration is fixed.

## Never

- Never drop/truncate production tables or timetable data, reset migration history, or overwrite external file references.
- Never access production data for local testing, change credentials, or run production migrations without explicit authorization.
- Never push or deploy without explicit approval.
- Never hide a mismatch by weakening validation, deleting tests, or marking a migration applied without schema proof.
- Never copy a UNI-COT command sequence into another Django project without inspecting its migrations, bootstrap behavior, tenant model, and hosting configuration.
