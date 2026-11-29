#!/usr/bin/env python3
"""/unslop audit scanner. READ-ONLY: it reports suspects, it never edits or deletes.

Findings are heuristics. Each one must be inspected by an agent or human and classified
(ACCIDENTAL, INTENTIONAL_LEGACY, UNKNOWN) before anything is changed. See
.claude/skills/unslop/SKILL.md for the full audit / remediation / verification procedure.

Usage:
  python3 scripts/unslop_scan.py [--root .] [--format md|json] [--fail-on high|medium|low|none]
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "vendor", "dist", "build", ".next"}
CODE_EXT = {".py", ".js", ".jsx", ".ts", ".tsx", ".php", ".rb", ".go", ".java", ".rs", ".vue", ".html", ".sh", ".cs", ".kt"}
SEVERITY = {"high": 3, "medium": 2, "low": 1, "none": 99}
MAX_BYTES = 1_000_000

# (rule id, severity, regex, message, only-extensions or None, skip test files)
RULES = [
    ("empty-except", "high", re.compile(r"except\b[^\n:]*:[ \t]*(?:\n[ \t]*)?pass\b"),
     "Exception swallowed silently; errors are hidden", {".py"}, False),
    ("empty-catch", "high", re.compile(r"catch\s*(?:\([^)]*\))?\s*\{\s*\}"),
     "Empty catch block; errors are hidden", {".js", ".jsx", ".ts", ".tsx", ".php", ".java", ".cs", ".kt", ".vue"}, False),
    ("hardcoded-credential", "high",
     re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key|token)\b\s*[:=]\s*['\"][^'\"\s]{6,}['\"]"),
     "Possible hardcoded credential or temporary value", None, True),
    ("tls-verify-off", "high", re.compile(r"verify\s*=\s*False|rejectUnauthorized\s*:\s*false"),
     "TLS certificate verification disabled", None, False),
    ("bare-except", "medium", re.compile(r"except\s*:"),
     "Bare except catches everything including KeyboardInterrupt", {".py"}, False),
    ("not-implemented", "medium", re.compile(r"(?i)NotImplementedError|not implemented"),
     "Placeholder behaviour; confirm it is not presented as complete (abstract methods are fine)", None, True),
    ("todo-marker", "medium", re.compile(r"\b(TODO|FIXME|HACK|XXX)\b"),
     "Unresolved work marker", None, False),
    ("mock-in-prod", "medium", re.compile(r"(?i)\b(mock|fake|dummy|stub)[_-]?(data|response|user|api|client)\b"),
     "Mock/fake data outside tests; confirm it cannot reach production", None, True),
    ("localhost-url", "medium", re.compile(r"https?://(?:localhost|127\.0\.0\.1)"),
     "Hardcoded local URL; confirm it is configuration, not production code", None, True),
    ("placeholder-text", "medium", re.compile(r"(?i)lorem ipsum|coming soon"),
     "Placeholder content; confirm it is not user-visible", None, True),
    ("debug-leftover", "low", re.compile(r"\bconsole\.log\(|\bdebugger;|\bvar_dump\(|\bdd\(|\bbreakpoint\(\)"),
     "Debug statement left in code", None, True),
]


def is_test_path(rel):
    parts = {p.lower() for p in Path(rel).parts}
    name = Path(rel).name.lower()
    return bool(parts & {"tests", "test", "__tests__", "spec", "fixtures"}) or name.startswith("test_") \
        or ".test." in name or ".spec." in name


def scan(root, extra_skip=()):
    root = Path(root).resolve()
    findings = []
    skip = SKIP_DIRS | set(extra_skip)
    self_name = Path(__file__).name
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in skip]
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix not in CODE_EXT or fn == self_name:
                continue
            try:
                if p.stat().st_size > MAX_BYTES:
                    continue
                text = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            rel = str(p.relative_to(root))
            test = is_test_path(rel)
            for rule, sev, rx, msg, exts, skip_tests in RULES:
                if exts and p.suffix not in exts:
                    continue
                if skip_tests and test:
                    continue
                for m in rx.finditer(text):
                    line = text.count("\n", 0, m.start()) + 1
                    snippet = text.splitlines()[line - 1].strip()[:120] if text else ""
                    if rule == "hardcoded-credential" and re.search(r"(?i)environ|getenv|env\(|process\.env|config\(", snippet):
                        continue
                    findings.append({"rule": rule, "severity": sev, "file": rel, "line": line,
                                     "message": msg, "snippet": snippet})
    findings.sort(key=lambda f: (-SEVERITY[f["severity"]], f["file"], f["line"]))
    return findings


def to_markdown(findings):
    if not findings:
        return ("# /unslop audit scan\n\nNo heuristic findings. This does not prove the code is clean: "
                "the scanner cannot see duplicate logic, fake integrations or contradicting docs.\n")
    L = ["# /unslop audit scan", "",
         "%d heuristic finding(s). Each needs inspection and classification before any change." % len(findings), "",
         "| Severity | Rule | Location | Note |", "|---|---|---|---|"]
    for f in findings:
        L.append("| %s | %s | `%s:%d` | %s |" % (f["severity"], f["rule"], f["file"], f["line"], f["message"]))
    return "\n".join(L) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description="/unslop read-only audit scanner")
    ap.add_argument("--root", default=".")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--fail-on", choices=list(SEVERITY), default="none")
    args = ap.parse_args(argv)
    findings = scan(args.root)
    print(json.dumps(findings, indent=2) if args.format == "json" else to_markdown(findings))
    threshold = SEVERITY[args.fail_on]
    return 1 if any(SEVERITY[f["severity"]] >= threshold for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
