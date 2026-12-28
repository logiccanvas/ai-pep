"""Synthetic local integration tests; never use a real product or deployment."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "tools" / "ai_pep.py"


def run(*args, cli=CLI):
    return subprocess.run([sys.executable, str(cli), *map(str, args)],
                          capture_output=True, text=True, check=False)


class CliTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.project = self.base / "test-product"

    def tearDown(self):
        self.temp.cleanup()

    def initialize(self, *extra, profile="standard"):
        return run("init", "--project", self.project, "--profile", profile, *extra)

    def route(self, task, *extra, cli=CLI):
        return run("route", "--project", self.project, "--task", task, *extra, cli=cli)

    def success(self, result):
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def map_records(self, **records):
        p = self.project / ".ai-pep/context-map.json"
        data = json.loads(p.read_text())
        for key, loc in records.items():
            data["records"][key] = loc
            if loc and not loc.startswith("https://"):
                target = self.project / loc
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("synthetic evidence, not approval\n")
        p.write_text(json.dumps(data))

    def test_validate_framework(self):
        result = self.success(run("validate"))
        self.assertEqual(result["status"], "verified")
        self.assertEqual(result["routes"], 10)
        self.assertEqual(result["routed_control_ids"], 60)

    def test_uninitialized_project_points_to_setup(self):
        result = self.route("discovery", "--format", "compact")
        self.assertEqual(result.returncode, 2)
        self.assertIn("--project", result.stderr)
        self.assertIn("starter/README.md", result.stderr)
        self.assertFalse(self.project.exists())

    def test_init_all_adapters_and_separation(self):
        result = self.success(self.initialize("--adapter", "all"))
        self.assertEqual(len(result["files"]), 5)
        for rel in ("AGENTS.md", "CLAUDE.md", ".cursor/rules/ai-pep.mdc",
                    ".ai-pep/manifest.json", ".ai-pep/context-map.json"):
            self.assertTrue((self.project / rel).is_file())
        self.assertFalse((self.project / "skills").exists())
        self.assertFalse((self.project / "standards").exists())
        self.assertFalse((self.project / ".git").exists())
        pin = json.loads((self.project / ".ai-pep/manifest.json").read_text())["framework"]
        self.assertEqual((self.project / pin["location"]).resolve(), ROOT)
        self.assertEqual(pin["version"], (ROOT / "VERSION").read_text().strip())
        self.assertLessEqual(len((self.project / "AGENTS.md").read_text().splitlines()), 100)

    def test_dry_run_writes_nothing(self):
        result = self.success(self.initialize("--dry-run"))
        self.assertEqual(result["status"], "dry-run")
        self.assertFalse(self.project.exists())

    def test_existing_instructions_never_overwritten(self):
        self.project.mkdir()
        original = self.project / "AGENTS.md"
        original.write_text("original instructions")
        result = self.initialize("--adapter", "all")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(original.read_text(), "original instructions")
        self.assertFalse((self.project / ".ai-pep").exists())

    def test_refuse_overlapping_framework(self):
        result = run("init", "--project", ROOT / "not-a-product", "--profile", "lite")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse((ROOT / "not-a-product").exists())

    def test_discovery_is_scoped(self):
        self.success(self.initialize())
        plan = self.success(self.route("discovery"))
        self.assertEqual(plan["skills"], ["skills/product-discovery/SKILL.md"])
        self.assertEqual([c["id"] for c in plan["controls"]], ["SEC-01", "SEC-02", "SEC-03"])
        self.assertEqual(plan["gate_sections"][0]["gate"], "G1")
        self.assertEqual(plan["project_records"][0]["template_if_creating"], "templates/product-brief.md")

    def test_frontend_route_excludes_ai_and_data_controls(self):
        self.success(self.initialize())
        self.map_records(active_task="docs/features/feat.md", product_requirements="docs/product/req.md",
                         solution_design="docs/arch.md", gate_decisions="docs/gates.md")
        plan = self.success(self.route("feature", "--surface", "frontend", "--include-controls", "--require-records"))
        ids = {c["id"] for c in plan["controls"]}
        self.assertIn("ENG-05", ids)
        self.assertNotIn("ENG-11", ids)
        self.assertNotIn("DOD-05", ids)
        self.assertTrue(all(not c.startswith("AI-") for c in ids))
        self.assertTrue(all("row" in c for c in plan["controls"]))
        self.assertEqual(plan["skills"], ["skills/feature-development/SKILL.md"])
        self.assertEqual(plan["missing_required_records"], [])
        self.assertFalse(any("template_if_creating" in r for r in plan["project_records"]))

    def test_agent_tools_routes_ai_without_rag(self):
        self.success(self.initialize())
        plan = self.success(self.route("feature", "--surface", "backend", "--surface", "ai-tools",
                                      "--risk", "high-assurance"))
        ids = {c["id"] for c in plan["controls"]}
        self.assertIn("AI-06", ids)
        self.assertIn("AI-07", ids)
        self.assertIn("AI-08", ids)
        self.assertIn("DOD-05", ids)
        self.assertNotIn("AI-09", ids)
        self.assertIn("skills/ai-engineering/SKILL.md", plan["skills"])
        self.assertIn("runtime_ai", plan["missing_required_records"])
        self.assertEqual(plan["profile"], "high-assurance")

    def test_rag_routes_retrieval_control(self):
        self.success(self.initialize())
        plan = self.success(self.route("ai", "--surface", "ai-rag"))
        self.assertIn("AI-09", {c["id"] for c in plan["controls"]})
        self.assertIn("skills/ai-engineering/SKILL.md", plan["skills"])

    def test_missing_required_and_no_surface_errors(self):
        self.success(self.initialize())
        result = self.route("feature", "--surface", "data", "--require-records")
        self.assertEqual(result.returncode, 2)
        self.assertIn("active_task", json.loads(result.stdout)["missing_required_records"])
        self.assertEqual(self.route("feature").returncode, 2)

    def test_invalid_surface_and_risk_downgrade(self):
        self.success(self.initialize(profile="high-assurance"))
        self.assertNotEqual(self.route("feature", "--surface", "nonsense").returncode, 0)
        self.assertNotEqual(self.route("feature", "--surface", "backend", "--risk", "lite").returncode, 0)

    def test_release_route_and_external_record(self):
        self.success(self.initialize())
        self.map_records(verification="https://example.invalid/evidence",
                         operations="docs/runbook.md", gate_decisions="docs/gates.md")
        plan = self.success(self.route("release", "--surface", "data", "--surface", "infrastructure"))
        self.assertEqual([g["gate"] for g in plan["gate_sections"]], ["G6", "G7"])
        self.assertTrue(any(r["status"] == "external-unverified" for r in plan["project_records"]))
        self.assertIn("not approval", plan["decision"])

    def test_path_traversal_rejected(self):
        self.success(self.initialize())
        self.assertNotEqual(self.route("feature", "--surface", "frontend",
                                       "--record", "../other/private.md").returncode, 0)

    def test_compact_matches_json_for_every_task(self):
        self.success(self.initialize())
        routes = json.loads((ROOT / "routing/routes.json").read_text())["routes"]
        for task, config in routes.items():
            with self.subTest(task=task):
                args = [task]
                if config["surface_required"]:
                    args += ["--surface", "frontend"]
                if task == "feature":
                    args += ["--surface", "backend", "--surface", "ai-tools", "--risk", "high-assurance"]
                if task == "release":
                    args += ["--surface", "data", "--surface", "infrastructure"]
                original = self.route(*args)
                plan = self.success(original)
                self.assertEqual(original.stdout, self.route(*args, "--format", "json").stdout)
                compact = self.route(*args, "--format", "compact")
                self.assertEqual(compact.returncode, 0, compact.stderr)
                self.assertLess(len(compact.stdout.encode()), len(original.stdout.encode()))
                for value in [plan["status"], plan["profile"], plan["review"], "not approval",
                              *plan["surfaces"], *plan["skills"], *plan["missing_required_records"]]:
                    self.assertIn(value, compact.stdout)
                for gate in plan["gate_sections"]:
                    self.assertIn(gate["path"], compact.stdout)
                    self.assertIn(gate["gate"], compact.stdout)
                for c in plan["controls"]:
                    self.assertIn(c["path"], compact.stdout)
                    self.assertIn(f"{c['id']}@{c['line']}", compact.stdout)
                full = self.route(*args, "--include-controls")
                rows = self.route(*args, "--format", "compact", "--include-controls")
                self.assertEqual(rows.returncode, 0, rows.stderr)
                self.assertLess(len(rows.stdout.encode()), len(full.stdout.encode()))
                self.assertCountEqual(
                    [line for line in rows.stdout.splitlines() if re.match(r"^\d+ \|", line)],
                    [f"{c['line']} {c['row']}" for c in self.success(full)["controls"]],
                )

    def test_lite_shared_record(self):
        self.success(self.initialize(profile="lite"))
        args = ["feature", "--surface", "frontend", "--format", "compact", "--require-records"]
        missing = self.route(*args)
        self.assertEqual(missing.returncode, 2)
        self.assertIn("blocked-missing-records", missing.stdout)
        roles = ("active_task", "product_requirements", "solution_design", "gate_decisions")
        for role in roles:
            self.assertIn(role, missing.stdout)
        self.map_records(**dict.fromkeys(roles, "search.md"))
        shutil.copyfile(ROOT / "tests/fixtures/catalog/PROJECT.md", self.project / "search.md")
        ready = self.route(*args)
        self.assertEqual(ready.returncode, 0, ready.stderr)
        self.assertEqual(ready.stdout.count("search.md"), 1)
        self.assertEqual(ready.stdout.count("(required)"), 4)
        self.assertEqual(len(re.findall(r"@\d+", ready.stdout)), 22)
        self.assertIn("G4, G5", ready.stdout)
        self.assertIn("not approval", ready.stdout)
        (self.project / "search.md").unlink()
        self.assertEqual(self.route(*args).returncode, 2)

    def test_lite_templates_and_risk_escalation(self):
        self.success(self.initialize(profile="lite"))
        for task, role in (("discovery", "product_brief"), ("requirements", "product_requirements"),
                           ("architecture", "solution_design")):
            args = [task, "--format", "compact"]
            if task == "architecture":
                args.extend(["--surface", "frontend"])
            self.assertIn(f"templates/lite.md#{role}", self.route(*args).stdout)
            self.assertIn(f"## {role}", (ROOT / "templates/lite.md").read_text())
        lite = self.route("discovery", "--format", "compact").stdout
        self.assertNotIn("gate_decisions", lite)
        self.map_records(gate_decisions="https://example.invalid/decisions")
        mapped = self.route("discovery", "--format", "compact").stdout
        self.assertIn("gate_decisions (if-present)", mapped)
        self.assertIn("external-unverified", mapped)
        high = self.route("discovery", "--format", "compact", "--risk", "high-assurance").stdout
        self.assertIn("Independent qualified review", high)
        self.assertIn("templates/product-brief.md", high)
        self.assertNotIn("templates/lite.md", high)

    def test_compact_record_override_and_optional_missing(self):
        self.success(self.initialize(profile="lite"))
        self.map_records(active_task="old.md", data_design="missing.md", solution_design="new.md")
        (self.project / "missing.md").unlink()
        plan = self.route("feature", "--surface", "data", "--record", "new.md", "--format", "compact")
        self.assertIn('missing "missing.md": data_design (if-present)', plan.stdout)
        self.assertNotIn("old.md", plan.stdout)
        self.assertEqual(plan.stdout.count("new.md"), 1)
        self.assertIn("active_task (required)", plan.stdout)

    def test_pin_and_selected_file_tampering(self):
        copied = self.base / "framework-copy"
        shutil.copytree(ROOT, copied, ignore=shutil.ignore_patterns("__pycache__"))
        cli = copied / "tools/ai_pep.py"
        self.success(run("init", "--project", self.project, "--profile", "lite", cli=cli))
        lite = copied / "templates/lite.md"
        lite.write_text(lite.read_text()+"\nchanged")
        self.assertIn("templates/lite.md", self.route("discovery", "--format", "compact", cli=cli).stderr)
        self.success(self.route("discovery", cli=cli))
        skill = copied / "skills/product-discovery/SKILL.md"
        skill.write_text(skill.read_text()+"\nchanged")
        self.assertNotEqual(self.route("discovery", cli=cli).returncode, 0)
        manifest = self.project / ".ai-pep/manifest.json"
        data = json.loads(manifest.read_text())
        data["framework"]["lock_sha256"] = "wrong"
        manifest.write_text(json.dumps(data))
        self.assertIn("pin mismatch", self.route("discovery", cli=cli).stderr)


if __name__ == "__main__":
    unittest.main()
