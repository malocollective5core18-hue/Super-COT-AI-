# Customization

- **Stack adapter:** copy `adapters/generic.md`, fill in test, lint, migration and security commands, and set `"adapter"` in `.ai-seos/config.json`. Governance rules in `AGENTS.md` stay unchanged.
- **Roles:** add `roles/<id>.md` with the four required sections, then add the role to `roles` in `.ai-seos/config.json`. Remove a role by deleting both. `seos.py docs` verifies.
- **Required files:** edit `required_files` in the config.
- **Task report sections:** edit `report_sections`.
- **Risk tiers and gates:** edit `docs/process.md` and AGENTS.md together; the validator only requires that G0-G7 are mentioned in AGENTS.md. Changing the gate list in the config requires updating both documents in one change with an ADR.
- **Scanner rules:** edit the `RULES` list in `scripts/unslop_scan.py`; add a unit test for each new rule.
- **CI:** the workflow is plain `python3` commands; copy them into any CI system.
- **Strictness:** run `python3 scripts/seos.py all --release` in release pipelines to turn readiness WARNs and proposed ADRs into FAILs.
