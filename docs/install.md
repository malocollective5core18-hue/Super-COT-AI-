# Installation

## A. Use this repository as your new project base
```
git clone <this repo> my-project && cd my-project
python3 scripts/seos.py all
python3 -m unittest discover tests
```
Requirements: Python 3.8 or newer, git. No third-party packages.

## B. Add AI-SEOS to an existing project (non-destructive)
```
python3 scripts/install.py /path/to/project --dry-run   # preview
python3 scripts/install.py /path/to/project
```
Existing files are never overwritten. If `AGENTS.md` or `CLAUDE.md` already exist, AI-SEOS writes `AGENTS.seos.md` / `CLAUDE.seos.md` beside them; merge by hand (keep your project rules, add the AI-SEOS sections). The ledger and task folders are created empty; no requirements are invented. Then:
```
cd /path/to/project
python3 scripts/seos.py all
```
Expect WARN entries on the fresh readiness checklist (unchecked items) until you complete it.

## C. Publish to GitHub
```
gh repo create <name> --private --source=. --push      # GitHub CLI
# or: create an empty repo on github.com, then
git remote add origin git@github.com:<you>/<name>.git && git push -u origin main
```
CI (`.github/workflows/seos.yml`) runs on the first push.

## D. Claude Code
Open the repo in Claude Code. `CLAUDE.md` imports `AGENTS.md`; skills in `.claude/skills/` and the `/unslop` and `/seos-check` commands are picked up automatically.
