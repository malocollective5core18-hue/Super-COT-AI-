# Discovery: Django migration and schema drift safety

## Problem
A prior Django multi-tenant deployment attempted a schema migration before a recovery command. The repository deployment file and the live Render dashboard commands also diverged. Once recovery was added, its validator rejected compatible PostgreSQL server defaults and stronger checks. The result was a failed deployment despite existing timetable tables containing data.

## Users and stakeholders
- Developers and AI agents changing Django models, migrations, tenant schema setup, or deployment commands.
- Database operators responsible for PostgreSQL data and migration history.
- Service owners who depend on safe deploys and preserved tenant data.

## Scope
Create an actionable reusable skill and command that guide Django migration investigation, PostgreSQL compatibility validation, multi-tenant recovery testing, deployment-order verification, and evidence-based release reporting.

## Out of scope
- Running migrations against production.
- Changing a project's migration history, credentials, or deployment settings without explicit task authorization.
- Assuming all Django projects use django-tenants, Render, Supabase, or the UNI-COT command sequence.

## Acceptance signals
- The skill says how to inspect current and historical model state, migration history, callers, schemas, and actual deployment command configuration.
- The skill requires disposable PostgreSQL scenarios, data-preservation assertions, fail-closed handling of unknown catalog differences, and truthful reporting.
- Render-specific guidance distinguishes Blueprint config from dashboard-managed settings and build/start/pre-deploy phases.
- The skill and command are discoverable in AI-SEOS inventories and pass repository gates.
