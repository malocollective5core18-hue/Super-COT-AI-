import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import seos  # noqa: E402
import unslop_scan  # noqa: E402

CFG = {
    "roles": [{"id": "implementation-engineer", "name": "x"}, {"id": "engineering-auditor", "name": "y"}],
    "gates": ["G0"],
    "paths": {"ledger": "ledger/ledger.json", "tasks": "tasks", "reports": "tasks/reports",
              "decisions": "docs/decisions", "design": "docs/design", "skills": ".claude/skills",
              "readiness": "docs/production-readiness.md", "roles": "roles"},
    "report_sections": ["Objective"],
    "role_sections": [], "required_files": [],
}


def make_repo(tmp, requirements=None, tasks=None, adrs=None, reports=()):
    root = Path(tmp)
    (root / "ledger").mkdir(parents=True)
    (root / "tasks" / "reports").mkdir(parents=True)
    (root / "docs" / "decisions").mkdir(parents=True)
    (root / "docs" / "design").mkdir(parents=True)
    (root / "docs" / "design" / "d.md").write_text("design")
    (root / "t.py").write_text("x = 1")
    (root / "ledger" / "ledger.json").write_text(json.dumps({"requirements": requirements or []}))
    for name, text in (tasks or {}).items():
        (root / "tasks" / name).write_text(text)
    for name, text in (adrs or {}).items():
        (root / "docs" / "decisions" / name).write_text(text)
    for tid in reports:
        (root / "tasks" / "reports" / (tid + ".md")).write_text("# Report\n## Objective\nx\n")
    return root


def req(**kw):
    base = {"id": "REQ-T-1", "title": "t", "status": "NOT_STARTED", "owner": "implementation-engineer"}
    base.update(kw)
    return base


def task(**kw):
    meta = {"id": "TASK-0001", "requirement": "REQ-T-1", "kind": "implementation", "risk": "T1",
            "owner": "implementation-engineer", "status": "PLANNED", "files": "[a.py]",
            "acceptance_criteria": "[works]", "tests": "[t.py]", "evidence": "[out]"}
    meta.update(kw)
    return "---\n" + "\n".join("%s: %s" % kv for kv in meta.items()) + "\n---\nbody\n"


def levels(results):
    return [lv for lv, _ in results]


class FrontmatterTests(unittest.TestCase):
    def test_parse(self):
        meta, body = seos.parse_frontmatter("---\na: 1\nb: [x, y]\nc:\n  - p\n  - q\n---\nhello")
        self.assertEqual(meta, {"a": "1", "b": ["x", "y"], "c": ["p", "q"]})
        self.assertEqual(body, "hello")

    def test_no_frontmatter(self):
        meta, body = seos.parse_frontmatter("just text")
        self.assertIsNone(meta)


class LedgerTests(unittest.TestCase):
    def run_ledger(self, requirements, **kw):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(tmp, requirements, **kw)
            return seos.check_ledger(root, CFG)

    def test_valid_early_status_passes(self):
        self.assertEqual(self.run_ledger([req()]), [])

    def test_designed_requires_acceptance_and_design(self):
        res = self.run_ledger([req(status="DESIGNED")])
        self.assertIn("FAIL", levels(res))

    def test_designed_with_design_and_acceptance_passes(self):
        res = self.run_ledger([req(status="DESIGNED", acceptance=["a"], design="docs/design/d.md")])
        self.assertEqual(res, [])

    def test_blocked_requires_blocker(self):
        self.assertIn("FAIL", levels(self.run_ledger([req(status="BLOCKED")])))
        self.assertEqual(self.run_ledger([req(status="BLOCKED", blocker="need decision X")]), [])

    def test_deferred_requires_reason(self):
        self.assertIn("FAIL", levels(self.run_ledger([req(status="DEFERRED")])))

    def test_verified_requires_evidence_and_independent_verifier(self):
        base = dict(status="VERIFIED", acceptance=["a"], design="docs/design/d.md", approved_by="human:x",
                    tests=["t.py"])
        tasks = {"TASK-0001-a.md": task(status="DONE"), }
        no_evidence = self.run_ledger([req(**base)], tasks=tasks, reports=["TASK-0001"])
        self.assertIn("FAIL", levels(no_evidence))
        good = dict(base, evidence=[{"type": "file", "ref": "t.py"}], verified_by="engineering-auditor/a2")
        self.assertEqual(self.run_ledger([req(**good)], tasks=tasks, reports=["TASK-0001"]), [])
        self_verified = dict(good, verified_by="implementation-engineer")
        res = self.run_ledger([req(**self_verified)], tasks=tasks, reports=["TASK-0001"])
        self.assertTrue(any("verified_by" in m for _, m in res))

    def test_testing_requires_existing_tests(self):
        base = dict(status="TESTING", acceptance=["a"], design="docs/design/d.md", approved_by="h",
                    tests=["missing.py"])
        res = self.run_ledger([req(**base)], tasks={"TASK-0001-a.md": task(status="DONE")})
        self.assertTrue(any("does not exist" in m for _, m in res))

    def test_unaccepted_adr_blocks_approval(self):
        adr = "---\nid: ADR-0001\ntitle: t\nstatus: proposed\n---\n"
        res = self.run_ledger([req(status="APPROVED", acceptance=["a"], design="docs/design/d.md",
                                   approved_by="h", decisions=["ADR-0001"])],
                              adrs={"ADR-0001-x.md": adr})
        self.assertTrue(any("must be 'accepted'" in m for _, m in res))

    def test_production_ready_requires_verified(self):
        res = self.run_ledger([req(production_ready=True)])
        self.assertIn("FAIL", levels(res))

    def test_duplicate_ids_fail(self):
        self.assertIn("FAIL", levels(self.run_ledger([req(), req()])))


class TaskTests(unittest.TestCase):
    def run_tasks(self, requirements, tasks, reports=()):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(tmp, requirements, tasks=tasks, reports=reports)
            return seos.check_tasks(root, CFG)

    def test_design_gate_blocks_unapproved_t1(self):
        res = self.run_tasks([req(status="DESIGNED")], {"TASK-0001-a.md": task(status="IN_PROGRESS")})
        self.assertTrue(any("design gate" in m for _, m in res))

    def test_design_gate_passes_when_approved(self):
        res = self.run_tasks([req(status="APPROVED")], {"TASK-0001-a.md": task(status="IN_PROGRESS")})
        self.assertEqual(res, [])

    def test_t0_skips_design_gate(self):
        res = self.run_tasks([req(status="NOT_STARTED")], {"TASK-0001-a.md": task(status="IN_PROGRESS", risk="T0")})
        self.assertEqual(res, [])

    def test_file_ownership_conflict(self):
        tasks = {"TASK-0001-a.md": task(status="IN_PROGRESS", files="[shared.py]"),
                 "TASK-0002-b.md": task(id="TASK-0002", status="IN_PROGRESS", files="[shared.py]")}
        res = self.run_tasks([req(status="APPROVED")], tasks)
        self.assertTrue(any("also owned by active task" in m for _, m in res))

    def test_done_requires_report_tests_evidence(self):
        res = self.run_tasks([req(status="APPROVED")],
                             {"TASK-0001-a.md": task(status="DONE", tests="[]", evidence="[]")})
        text = " ".join(m for _, m in res)
        self.assertIn("tests", text)
        self.assertIn("evidence", text)
        self.assertIn("task report", text)

    def test_done_with_everything_passes(self):
        res = self.run_tasks([req(status="APPROVED")], {"TASK-0001-a.md": task(status="DONE")},
                             reports=["TASK-0001"])
        self.assertEqual(res, [])

    def test_unknown_requirement_and_owner(self):
        res = self.run_tasks([req()], {"TASK-0001-a.md": task(requirement="REQ-NOPE", owner="wizard")})
        text = " ".join(m for _, m in res)
        self.assertIn("not found in ledger", text)
        self.assertIn("known role id", text)

    def test_dependency_not_done_blocks_start(self):
        tasks = {"TASK-0001-a.md": task(status="PLANNED"),
                 "TASK-0002-b.md": task(id="TASK-0002", status="IN_PROGRESS", depends_on="[TASK-0001]", files="[b.py]")}
        res = self.run_tasks([req(status="APPROVED")], tasks)
        self.assertTrue(any("is not DONE" in m for _, m in res))

    def test_dependency_cycle(self):
        tasks = {"TASK-0001-a.md": task(depends_on="[TASK-0002]"),
                 "TASK-0002-b.md": task(id="TASK-0002", depends_on="[TASK-0001]", files="[b.py]")}
        res = self.run_tasks([req()], tasks)
        self.assertTrue(any("cycle" in m for _, m in res))


class ReadinessAndDecisionTests(unittest.TestCase):
    def readiness(self, text, release=False):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(tmp)
            (root / "docs" / "production-readiness.md").write_text(text)
            return seos.check_readiness(root, CFG, release)

    def test_checked_needs_evidence(self):
        self.assertIn("FAIL", levels(self.readiness("- [x] done\n")))
        self.assertEqual(self.readiness("- [x] done (evidence: log.txt)\n"), [])

    def test_na_needs_reason(self):
        self.assertIn("FAIL", levels(self.readiness("- [~] N/A\n")))
        self.assertEqual(self.readiness("- [~] N/A: there is no database here\n"), [])

    def test_unchecked_warns_but_fails_in_release(self):
        self.assertEqual(levels(self.readiness("- [ ] todo item\n")), ["WARN"])
        self.assertEqual(levels(self.readiness("- [ ] todo item\n", release=True)), ["FAIL"])

    def test_proposed_adr_warns_then_fails_in_release(self):
        adr = "---\nid: ADR-0001\ntitle: t\nstatus: proposed\n---\n"
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(tmp, adrs={"ADR-0001-x.md": adr})
            self.assertEqual(levels(seos.check_decisions(root, CFG)), ["WARN"])
            self.assertEqual(levels(seos.check_decisions(root, CFG, True)), ["FAIL"])


class ReportTests(unittest.TestCase):
    def test_report_separates_measures(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_repo(tmp, [req(status="IMPLEMENTED"), req(id="REQ-T-2", status="NOT_STARTED")])
            (root / ".ai-seos").mkdir()
            (root / ".ai-seos" / "config.json").write_text(json.dumps(CFG))
            text = seos.build_report(root)
        self.assertIn("Implemented (status >= IMPLEMENTED) | 1 | 50%", text)
        self.assertIn("Verified (independent, evidenced) | 0 | 0%", text)


class UnslopTests(unittest.TestCase):
    def test_unslop_detects_slop(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app.py").write_text(
                "def f():\n    try:\n        g()\n    except ValueError:\n        pass\n"
                "PASSWORD = 'hunter2hunter2'\n# TO" "DO fix\nurl = 'http://localhost:8000'\n")
            (root / "ok.py").write_text("def f():\n    return 1\n")
            findings = unslop_scan.scan(root)
        rules = {f["rule"] for f in findings}
        self.assertTrue({"empty-except", "hardcoded-credential", "todo-marker", "localhost-url"} <= rules)
        self.assertEqual({f["file"] for f in findings}, {"app.py"})

    def test_unslop_never_modifies_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            src = "try:\n    x()\nexcept Exception:\n    pass\n"
            (root / "a.py").write_text(src)
            unslop_scan.scan(root)
            self.assertEqual((root / "a.py").read_text(), src)

    def test_unslop_skips_env_lookups_and_test_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.py").write_text("password = os.environ['PASSWORD_VALUE']\n")
            (root / "tests").mkdir()
            (root / "tests" / "test_a.py").write_text("token = 'abcdefghij'\nurl = 'http://localhost'\n")
            self.assertEqual(unslop_scan.scan(root), [])

    def test_fail_on_threshold(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "a.js").write_text("try { x() } catch (e) {}\n")
            self.assertEqual(unslop_scan.main(["--root", tmp, "--fail-on", "high"]), 1)
            self.assertEqual(unslop_scan.main(["--root", tmp]), 0)


class RepositoryIntegrationTests(unittest.TestCase):
    def test_repo_passes_all_gates(self):
        results = seos.run_all(ROOT)
        fails = [(n, m) for n, r in results.items() for lv, m in r if lv == "FAIL"]
        self.assertEqual(fails, [])

    def test_cli_exit_codes(self):
        ok = subprocess.run([sys.executable, str(ROOT / "scripts" / "seos.py"), "all"], capture_output=True, text=True)
        self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / ".ai-seos").mkdir()
            (Path(tmp) / ".ai-seos" / "config.json").write_text((ROOT / ".ai-seos" / "config.json").read_text())
            bad = subprocess.run([sys.executable, str(ROOT / "scripts" / "seos.py"), "all", "--root", tmp],
                                 capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)
        self.assertIn("FAIL", bad.stdout)

    def test_repo_unslop_has_no_high_findings(self):
        high = [f for f in unslop_scan.scan(ROOT) if f["severity"] == "high"]
        self.assertEqual(high, [])

    def test_installer_is_non_destructive(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            (target / "AGENTS.md").write_text("my rules\n")
            (target / "scripts").mkdir()
            (target / "scripts" / "seos.py").write_text("mine\n")
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / "install.py"), tmp],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertEqual((target / "AGENTS.md").read_text(), "my rules\n")
            self.assertEqual((target / "scripts" / "seos.py").read_text(), "mine\n")
            self.assertTrue((target / "AGENTS.seos.md").exists())
            self.assertTrue((target / ".claude" / "skills" / "unslop" / "SKILL.md").exists())
            self.assertTrue((target / "ledger" / "ledger.json").exists())

    def test_installer_dry_run_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, str(ROOT / "scripts" / "install.py"), tmp, "--dry-run"],
                           capture_output=True, text=True, check=True)
            self.assertEqual(list(Path(tmp).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
