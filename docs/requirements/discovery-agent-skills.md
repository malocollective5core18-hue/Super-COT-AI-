---
type: discovery
topic: reusable-agent-skills-and-commands
---
# Discovery: reusable agent skills and commands

## Business problem
Agents have a strong governance process but lack task-focused entry points for role switching, requirements, review, integration, security, release, conflict handling, and project setup. This slows onboarding and makes process execution inconsistent across future projects.

## Stakeholders and users
| Who | Need | Influence |
|---|---|---|
| Repository maintainer | Repeatable, stack-neutral workflows for future projects | High |
| Coding agents | Focused instructions and invocable command wrappers | High |

## Objectives and success measures
- Add eight focused skills and twelve commands, including wrappers for existing skills and a status overview.
- Preserve the existing governance, validator behavior, and non-overwrite installer guarantees.
- `python3 scripts/seos.py all` passes after the additions.

## Scope
In: Agent skills, Claude command wrappers, skill/command inventory documentation, task traceability.
Out: Changes to existing skill behavior, seos.py validators, role definitions, installer behavior, or stack adapters.

## Open questions
| # | Question | Owner | Blocks gate |
|---|---|---|---|
| 1 | None identified for the requested scope | Product Analyst | No |

## Assumptions (unverified)
- Command files are lightweight wrappers that invoke the corresponding skill; `seos-status` can invoke read-only ledger and gate commands.
- This feature is T1 because it changes project workflows and documentation but does not change runtime application behavior or security boundaries.
