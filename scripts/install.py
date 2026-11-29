#!/usr/bin/env python3
"""Install AI-SEOS into another project WITHOUT overwriting anything.

  python3 scripts/install.py /path/to/project [--dry-run]

Existing files are never replaced. If AGENTS.md or CLAUDE.md already exist, the AI-SEOS
version is written next to them as AGENTS.seos.md / CLAUDE.seos.md for you to merge by hand.
The ledger and tasks directory are created empty (no requirements are invented).
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
COPY_DIRS = ["roles", "templates", "scripts", "adapters", ".claude/skills", ".claude/commands", ".ai-seos"]
COPY_FILES = [".github/workflows/seos.yml", "docs/process.md", "docs/install.md", "docs/customization.md",
              "docs/workflow-example.md"]
MERGE_FILES = ["AGENTS.md", "CLAUDE.md"]
SKIP_NAMES = {"__pycache__", ".pyc"}


def plan(target):
    actions = []
    for d in COPY_DIRS:
        for p in sorted((SRC / d).rglob("*")):
            if p.is_file() and not (SKIP_NAMES & set(p.parts)) and p.suffix != ".pyc":
                actions.append(("copy", p.relative_to(SRC)))
    for f in COPY_FILES:
        actions.append(("copy", Path(f)))
    for f in MERGE_FILES:
        actions.append(("merge", Path(f)))
    actions.append(("seed", Path("ledger/ledger.json")))
    actions.append(("seed", Path("docs/production-readiness.md")))
    for d in ("tasks/reports", "docs/requirements", "docs/design", "docs/decisions"):
        actions.append(("mkdir", Path(d)))
    return actions


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    target = Path(args.target).resolve()
    if target == SRC:
        print("target is the framework repo itself; nothing to do")
        return 1
    if not target.is_dir():
        print("target directory does not exist: %s" % target)
        return 1
    created = skipped = merged = 0
    for kind, rel in plan(target):
        dst = target / rel
        if kind == "mkdir":
            if not args.dry_run:
                dst.mkdir(parents=True, exist_ok=True)
            continue
        if kind == "merge":
            if dst.exists():
                dst = target / (rel.stem + ".seos" + rel.suffix)
                merged += 1
                print("MERGE  %s exists -> wrote %s (merge by hand)" % (rel, dst.name))
            else:
                created += 1
            if not args.dry_run:
                shutil.copy2(SRC / rel, dst)
            continue
        if dst.exists():
            skipped += 1
            print("SKIP   %s (already exists)" % rel)
            continue
        created += 1
        if args.dry_run:
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        if kind == "seed" and rel.name == "ledger.json":
            dst.write_text(json.dumps({"schema": 1, "requirements": []}, indent=2) + "\n", encoding="utf-8")
        elif kind == "seed":
            shutil.copy2(SRC / "templates" / "production-readiness.md", dst)
        else:
            shutil.copy2(SRC / rel, dst)
    print("%s: %d created, %d skipped, %d need manual merge" %
          ("dry-run" if args.dry_run else "installed", created, skipped, merged))
    return 0


if __name__ == "__main__":
    sys.exit(main())
