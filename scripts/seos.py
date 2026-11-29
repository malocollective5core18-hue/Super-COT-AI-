#!/usr/bin/env python3
"""AI-SEOS quality gates and completion report (Python 3.8+, standard library only).

Usage:
  python3 scripts/seos.py all                 run every gate
  python3 scripts/seos.py <gate>              run one gate (docs, skills, ledger, tasks, decisions, readiness)
  python3 scripts/seos.py readiness --release treat unchecked readiness items and proposed ADRs as failures
  python3 scripts/seos.py report              write ledger/COMPLETION_REPORT.md from the ledger

Exit code is 1 if any gate reports FAIL. A gate is only "passed" when this script ran it.
"""
import argparse
import json
import re
import sys
from pathlib import Path

PROGRESS = ["NOT_STARTED", "DISCOVERY", "DESIGNED", "APPROVED",
            "IMPLEMENTING", "IMPLEMENTED", "TESTING", "VERIFIED"]
RANK = {s: i for i, s in enumerate(PROGRESS)}
SIDE_STATUSES = {"BLOCKED", "DEFERRED"}
TASK_STATUSES = {"PLANNED", "IN_PROGRESS", "DONE", "BLOCKED"}
TASK_KINDS = {"design", "implementation", "integration", "verification", "other"}
RISKS = {"T0", "T1", "T2"}
ADR_STATUSES = {"proposed", "accepted", "superseded", "rejected"}
EVIDENCE_TYPES = {"file", "command", "ci"}


# ---------------------------------------------------------------- helpers
def parse_frontmatter(text):
    """Parse a small YAML subset: `key: value`, `key: [a, b]`, and `- item` blocks."""
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
    if not m:
        return None, text
    meta, key = {}, None
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if re.match(r"^\s+-\s", line) and key is not None:
            if not isinstance(meta.get(key), list):
                meta[key] = []
            meta[key].append(line.strip()[1:].strip().strip("\"'"))
            continue
        k, _, v = line.partition(":")
        key, v = k.strip(), v.strip()
        if v.startswith("[") and v.endswith("]"):
            inner = v[1:-1].strip()
            meta[key] = [x.strip().strip("\"'") for x in inner.split(",") if x.strip()]
        elif v == "":
            meta[key] = []
        else:
            meta[key] = v.strip("\"'")
    return meta, text[m.end():]


def load_config(root):
    p = root / ".ai-seos" / "config.json"
    return json.loads(p.read_text(encoding="utf-8"))


def role_ids(cfg):
    return {r["id"] for r in cfg["roles"]}


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def load_ledger(root, cfg):
    p = root / cfg["paths"]["ledger"]
    if not p.exists():
        return None, [("FAIL", "ledger missing: " + cfg["paths"]["ledger"])]
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return None, [("FAIL", "ledger is not valid JSON: %s" % e)]
    if not isinstance(data.get("requirements"), list):
        return None, [("FAIL", "ledger.requirements must be a list")]
    return data, []


def load_tasks(root, cfg):
    """Return list of (relative_path, meta_or_None)."""
    out = []
    d = root / cfg["paths"]["tasks"]
    if not d.is_dir():
        return out
    for p in sorted(d.glob("*.md")):
        if p.name.lower() == "readme.md":
            continue
        meta, _ = parse_frontmatter(p.read_text(encoding="utf-8"))
        out.append((str(p.relative_to(root)), meta))
    return out


def load_adrs(root, cfg):
    out = {}
    d = root / cfg["paths"]["decisions"]
    if not d.is_dir():
        return out
    for p in sorted(d.glob("ADR-*.md")):
        meta, _ = parse_frontmatter(p.read_text(encoding="utf-8"))
        out[(meta or {}).get("id", p.stem)] = (str(p.relative_to(root)), meta)
    return out


def headings(text):
    return {m.group(1).strip().lower() for m in re.finditer(r"^#{1,6}\s+(.+?)\s*$", text, re.M)}


# ---------------------------------------------------------------- gates
def check_docs(root, cfg, release=False):
    res = []
    for rel in cfg["required_files"]:
        if not (root / rel).exists():
            res.append(("FAIL", "required file missing: " + rel))
    for role in cfg["roles"]:
        p = root / cfg["paths"]["roles"] / (role["id"] + ".md")
        if not p.exists():
            res.append(("FAIL", "role definition missing: roles/%s.md" % role["id"]))
            continue
        text = p.read_text(encoding="utf-8")
        have = headings(text)
        for sec in cfg["role_sections"]:
            if sec.lower() not in have:
                res.append(("FAIL", "roles/%s.md lacks section '%s'" % (role["id"], sec)))
        meta, _ = parse_frontmatter(text)
        if not meta or meta.get("name") != role["id"]:
            res.append(("FAIL", "roles/%s.md frontmatter name must be '%s'" % (role["id"], role["id"])))
    agents = root / "AGENTS.md"
    if agents.exists():
        text = agents.read_text(encoding="utf-8")
        for g in cfg["gates"]:
            if g not in text:
                res.append(("FAIL", "AGENTS.md does not mention gate " + g))
    return res


def check_skills(root, cfg, release=False):
    res = []
    d = root / cfg["paths"]["skills"]
    if not d.is_dir():
        return [("FAIL", "skills directory missing: " + cfg["paths"]["skills"])]
    skills = [p for p in sorted(d.iterdir()) if p.is_dir()]
    if not skills:
        res.append(("FAIL", "no skills found"))
    names = {p.name for p in skills}
    if "unslop" not in names:
        res.append(("FAIL", "the unslop skill is required"))
    for s in skills:
        f = s / "SKILL.md"
        if not f.exists():
            res.append(("FAIL", "%s has no SKILL.md" % s.name))
            continue
        meta, body = parse_frontmatter(f.read_text(encoding="utf-8"))
        if not meta:
            res.append(("FAIL", "%s/SKILL.md has no frontmatter" % s.name))
            continue
        if meta.get("name") != s.name:
            res.append(("FAIL", "%s/SKILL.md name must equal directory name" % s.name))
        if not str(meta.get("description", "")).strip():
            res.append(("FAIL", "%s/SKILL.md needs a description" % s.name))
        if len(body.strip()) < 200:
            res.append(("FAIL", "%s/SKILL.md body is too thin to be usable" % s.name))
    return res


def _path_exists(root, rel):
    return bool(rel) and (root / rel).exists()


def check_ledger(root, cfg, release=False):
    data, res = load_ledger(root, cfg)
    if data is None:
        return res
    tasks = [(p, m) for p, m in load_tasks(root, cfg) if m]
    adrs = load_adrs(root, cfg)
    roles = role_ids(cfg)
    seen = set()
    for r in data["requirements"]:
        rid = str(r.get("id", "<no id>"))

        def fail(msg, rid=rid):
            res.append(("FAIL", "%s: %s" % (rid, msg)))

        if not re.match(r"^REQ-[A-Z0-9-]+$", rid):
            fail("id must match REQ-<LETTERS/DIGITS/DASH>")
        if rid in seen:
            fail("duplicate requirement id")
        seen.add(rid)
        if not str(r.get("title", "")).strip():
            fail("missing title")
        status = r.get("status")
        if status not in RANK and status not in SIDE_STATUSES:
            fail("invalid status %r" % (status,))
            continue
        rank = RANK.get(status, -1)
        req_tasks = [(p, m) for p, m in tasks if m.get("requirement") == rid]
        acceptance = as_list(r.get("acceptance"))
        tests = as_list(r.get("tests"))

        if status == "BLOCKED" and not str(r.get("blocker", "")).strip():
            fail("BLOCKED requires a 'blocker' describing the exact blocker and the decision needed")
        if status == "DEFERRED" and not str(r.get("reason", "")).strip():
            fail("DEFERRED requires a 'reason'")

        if rank >= RANK["DESIGNED"]:
            if not acceptance:
                fail("status %s requires acceptance criteria" % status)
            if not _path_exists(root, r.get("design")):
                fail("status %s requires an existing 'design' document (got %r)" % (status, r.get("design")))
        if rank >= RANK["APPROVED"]:
            if not str(r.get("approved_by", "")).strip():
                fail("status %s requires 'approved_by'" % status)
        if r.get("risk") == "T2" and rank >= RANK["APPROVED"]:
            if not _path_exists(root, r.get("threat_model")):
                fail("risk T2 requires an existing 'threat_model' before APPROVED")
        if rank >= RANK["APPROVED"]:
            for adr_id in as_list(r.get("decisions")):
                adr = adrs.get(adr_id)
                if adr is None:
                    fail("references unknown decision %s" % adr_id)
                elif (adr[1] or {}).get("status") != "accepted":
                    fail("decision %s is %r, must be 'accepted' before APPROVED" %
                         (adr_id, (adr[1] or {}).get("status")))
        if rank >= RANK["IMPLEMENTING"] and not req_tasks:
            fail("status %s but no task references this requirement" % status)
        if rank >= RANK["TESTING"]:
            if not tests:
                fail("status %s requires at least one test path" % status)
            for t in tests:
                if not _path_exists(root, t):
                    fail("test path does not exist: %s" % t)
        if status == "VERIFIED":
            ev = r.get("evidence")
            if not isinstance(ev, list) or not ev:
                fail("VERIFIED requires evidence entries")
            else:
                for e in ev:
                    if not isinstance(e, dict) or e.get("type") not in EVIDENCE_TYPES or not str(e.get("ref", "")).strip():
                        fail("each evidence entry needs type (file|command|ci) and ref")
                    elif e["type"] == "file" and not _path_exists(root, e["ref"]):
                        fail("evidence file does not exist: %s" % e["ref"])
            vb = str(r.get("verified_by", ""))
            vrole = vb.split("/")[0]
            if not (vrole == "engineering-auditor" or vb.startswith("human:")):
                fail("VERIFIED requires 'verified_by' to be engineering-auditor[/agent] or human:<name>")
            owners = {str(m.get("owner")) for _, m in req_tasks}
            if vb in owners:
                fail("verified_by %r also owns a task for this requirement; verification must be independent" % vb)
            for _, m in req_tasks:
                if m.get("kind") == "integration" and m.get("status") != "DONE":
                    fail("integration task %s is not DONE" % m.get("id"))
                if m.get("status") != "DONE":
                    fail("task %s is %s; all tasks must be DONE before VERIFIED" % (m.get("id"), m.get("status")))
        if r.get("integrated") and rank < RANK["IMPLEMENTED"]:
            fail("integrated=true requires status IMPLEMENTED or later")
        if r.get("production_ready") and not (status == "VERIFIED" and r.get("integrated")):
            fail("production_ready=true requires VERIFIED and integrated=true")
        if str(r.get("owner", "")).split("/")[0] not in roles:
            fail("owner must be a known role id (got %r)" % r.get("owner"))
    return res


def check_tasks(root, cfg, release=False):
    res = []
    data, _ = load_ledger(root, cfg)
    reqs = {str(r.get("id")): r for r in (data or {}).get("requirements", [])}
    roles = role_ids(cfg)
    tasks = load_tasks(root, cfg)
    by_id, active_files = {}, {}
    for path, m in tasks:
        if m is None:
            res.append(("FAIL", "%s: missing frontmatter" % path))
            continue
        tid = str(m.get("id", ""))
        if tid in by_id:
            res.append(("FAIL", "%s: duplicate task id %s" % (path, tid)))
        by_id[tid] = (path, m)

    for tid, (path, m) in by_id.items():
        def fail(msg, path=path, tid=tid):
            res.append(("FAIL", "%s (%s): %s" % (tid or "?", path, msg)))

        if not re.match(r"^TASK-\d{4,}$", tid):
            fail("id must look like TASK-0001")
        elif not Path(path).name.startswith(tid):
            fail("file name must start with the task id")
        status, kind, risk = m.get("status"), m.get("kind"), m.get("risk")
        if status not in TASK_STATUSES:
            fail("status must be one of %s" % sorted(TASK_STATUSES))
        if kind not in TASK_KINDS:
            fail("kind must be one of %s" % sorted(TASK_KINDS))
        if risk not in RISKS:
            fail("risk must be one of T0, T1, T2")
        if str(m.get("owner", "")).split("/")[0] not in roles:
            fail("owner must be a known role id (got %r)" % m.get("owner"))
        files = as_list(m.get("files"))
        if not files:
            fail("missing file ownership list ('files')")
        if not as_list(m.get("acceptance_criteria")):
            fail("missing acceptance_criteria")
        req = reqs.get(str(m.get("requirement")))
        if req is None:
            fail("requirement %r not found in ledger" % m.get("requirement"))
        for dep in as_list(m.get("depends_on")):
            if dep not in by_id:
                fail("depends_on unknown task %s" % dep)
            elif status in ("IN_PROGRESS", "DONE") and by_id[dep][1].get("status") != "DONE":
                fail("dependency %s is not DONE" % dep)
        if status == "IN_PROGRESS":
            for f in files:
                other = active_files.get(f)
                if other and other != tid:
                    fail("file %s is also owned by active task %s; coordinate before editing" % (f, other))
                active_files[f] = tid
        if kind in ("implementation", "integration") and status in ("IN_PROGRESS", "DONE"):
            if risk in ("T1", "T2") and req is not None and RANK.get(req.get("status"), -1) < RANK["APPROVED"]:
                fail("design gate: %s task needs requirement %s at APPROVED or later (is %s)" %
                     (risk, m.get("requirement"), req.get("status")))
        if status == "DONE":
            if kind in ("implementation", "integration"):
                if not as_list(m.get("tests")) and not str(m.get("tests_waiver", "")).strip():
                    fail("DONE implementation/integration tasks need 'tests' or a 'tests_waiver' reason")
                for t in as_list(m.get("tests")):
                    if not _path_exists(root, t):
                        fail("test path does not exist: %s" % t)
            if not as_list(m.get("evidence")):
                fail("DONE requires evidence")
            rp = root / cfg["paths"]["reports"] / (tid + ".md")
            if not rp.exists():
                fail("DONE requires a task report at %s/%s.md" % (cfg["paths"]["reports"], tid))
            else:
                have = headings(rp.read_text(encoding="utf-8"))
                for sec in cfg["report_sections"]:
                    if sec.lower() not in have:
                        fail("task report lacks section '%s'" % sec)

    state = {}

    def visit(t, stack):
        if state.get(t) == 2 or t not in by_id:
            return
        if state.get(t) == 1:
            res.append(("FAIL", "dependency cycle: %s" % " -> ".join(stack + [t])))
            return
        state[t] = 1
        for d in as_list(by_id[t][1].get("depends_on")):
            visit(d, stack + [t])
        state[t] = 2

    for t in by_id:
        visit(t, [])
    return res


def check_decisions(root, cfg, release=False):
    res = []
    for adr_id, (path, meta) in load_adrs(root, cfg).items():
        if not meta:
            res.append(("FAIL", "%s: missing frontmatter" % path))
            continue
        for k in ("id", "title", "status"):
            if not str(meta.get(k, "")).strip():
                res.append(("FAIL", "%s: missing '%s'" % (path, k)))
        st = meta.get("status")
        if st not in ADR_STATUSES:
            res.append(("FAIL", "%s: status must be one of %s" % (path, sorted(ADR_STATUSES))))
        elif st == "proposed":
            res.append(("FAIL" if release else "WARN", "%s: decision %s is still proposed (unresolved)" % (path, adr_id)))
    return res


CHECK_LINE = re.compile(r"^\s*-\s\[( |x|X|~)\]\s*(.*)$")


def check_readiness(root, cfg, release=False):
    p = root / cfg["paths"]["readiness"]
    if not p.exists():
        return [("FAIL", "readiness checklist missing: " + cfg["paths"]["readiness"])]
    res, items = [], 0
    for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        m = CHECK_LINE.match(line)
        if not m:
            continue
        items += 1
        mark, text = m.group(1), m.group(2)
        if mark in "xX" and "(evidence:" not in text:
            res.append(("FAIL", "line %d: checked item has no '(evidence: ...)': %s" % (n, text[:60])))
        elif mark == "~":
            if "N/A" not in text or len(text.split("N/A", 1)[1].strip(" :-—")) < 10:
                res.append(("FAIL", "line %d: N/A item needs a reason after 'N/A'" % n))
        elif mark == " ":
            res.append(("FAIL" if release else "WARN", "line %d: unchecked: %s" % (n, text[:70])))
    if items == 0:
        res.append(("FAIL", "readiness checklist has no checklist items"))
    return res


CHECKS = {
    "docs": check_docs,
    "skills": check_skills,
    "ledger": check_ledger,
    "tasks": check_tasks,
    "decisions": check_decisions,
    "readiness": check_readiness,
}


def run_all(root, release=False):
    cfg = load_config(root)
    return {name: fn(root, cfg, release) for name, fn in CHECKS.items()}


# ---------------------------------------------------------------- report
def build_report(root):
    cfg = load_config(root)
    data, errs = load_ledger(root, cfg)
    if data is None:
        return "# Completion report\n\nLedger could not be read: %s\n" % errs[0][1]
    reqs = data["requirements"]
    total = len(reqs)
    count = {s: 0 for s in PROGRESS + sorted(SIDE_STATUSES)}
    for r in reqs:
        count[r.get("status")] = count.get(r.get("status"), 0) + 1
    implemented = [r for r in reqs if RANK.get(r.get("status"), -1) >= RANK["IMPLEMENTED"]]
    tested = [r for r in reqs if RANK.get(r.get("status"), -1) >= RANK["TESTING"] and as_list(r.get("tests"))]
    verified = [r for r in reqs if r.get("status") == "VERIFIED"]
    integrated = [r for r in reqs if r.get("integrated")]
    prod = [r for r in reqs if r.get("production_ready")]
    scope = [r for r in reqs if r.get("status") != "DEFERRED"]

    def pct(n, d):
        return "n/a" if d == 0 else "%d%%" % round(100.0 * n / d)

    L = ["# Completion report", "",
         "Generated from `%s`. Percentages count requirements by evidence-backed status, not lines of code." % cfg["paths"]["ledger"],
         "Gate checks are NOT executed by this report; run `python3 scripts/seos.py all` for that.", "",
         "## Summary", "",
         "| Measure | Count | Share of in-scope |", "|---|---|---|",
         "| Requirements in scope (excl. DEFERRED) | %d | |" % len(scope),
         "| Implemented (status >= IMPLEMENTED) | %d | %s |" % (len(implemented), pct(len(implemented), len(scope))),
         "| Tested (status >= TESTING with test paths) | %d | %s |" % (len(tested), pct(len(tested), len(scope))),
         "| Integrated (flag) | %d | %s |" % (len(integrated), pct(len(integrated), len(scope))),
         "| Verified (independent, evidenced) | %d | %s |" % (len(verified), pct(len(verified), len(scope))),
         "| Production-ready (flag) | %d | %s |" % (len(prod), pct(len(prod), len(scope))), "",
         "## By status", "", "| Status | Count |", "|---|---|"]
    for s in PROGRESS + sorted(SIDE_STATUSES):
        L.append("| %s | %d |" % (s, count.get(s, 0)))
    L += ["", "## Requirements", "", "| ID | Title | Status | Integrated | Prod-ready | Gap to VERIFIED |", "|---|---|---|---|---|---|"]
    for r in reqs:
        gaps = []
        st = r.get("status")
        if st == "BLOCKED":
            gaps.append("blocked: " + str(r.get("blocker", "")))
        elif st == "DEFERRED":
            gaps.append("deferred: " + str(r.get("reason", "")))
        elif st != "VERIFIED":
            gaps.append("needs independent verification with evidence" if st == "TESTING" else "next: advance past %s" % st)
        L.append("| %s | %s | %s | %s | %s | %s |" % (
            r.get("id"), r.get("title"), st, "yes" if r.get("integrated") else "no",
            "yes" if r.get("production_ready") else "no", "; ".join(gaps) or "none"))
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- CLI
def main(argv=None):
    ap = argparse.ArgumentParser(description="AI-SEOS quality gates")
    ap.add_argument("command", choices=list(CHECKS) + ["all", "report"])
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--release", action="store_true", help="release mode: unchecked readiness items and proposed ADRs fail")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()

    if args.command == "report":
        out = root / "ledger" / "COMPLETION_REPORT.md"
        out.write_text(build_report(root), encoding="utf-8")
        print("wrote %s" % out.relative_to(root))
        return 0

    cfg = load_config(root)
    names = list(CHECKS) if args.command == "all" else [args.command]
    fails = warns = 0
    for name in names:
        results = CHECKS[name](root, cfg, args.release)
        f = sum(1 for lv, _ in results if lv == "FAIL")
        w = sum(1 for lv, _ in results if lv == "WARN")
        fails, warns = fails + f, warns + w
        print("[%s] %s" % ("FAIL" if f else "PASS", name) + ("  (%d warning%s)" % (w, "" if w == 1 else "s") if w else ""))
        for lv, msg in results:
            print("    %s %s" % (lv, msg))
    print("\nresult: %d failure(s), %d warning(s)" % (fails, warns))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
