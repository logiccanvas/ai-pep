"""Check the optional guided workflow without modifying a real product."""
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_cli import ROOT, run


class GuidanceTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.project = Path(folder.name) / "demo project"

    def cli(self, command, *args, expected=0):
        result = run(command, "--project", self.project, *args)
        self.assertEqual(result.returncode, expected, result.stderr or result.stdout)
        return result.stdout

    def test_linked_lite_draft(self):
        self.cli("init", "--lite", "--dry-run")
        self.assertFalse(self.project.exists())
        self.cli("init", "--lite")
        note = self.project / "PROJECT.md"
        mapping = json.loads((self.project / ".ai-pep/context-map.json").read_text())
        self.assertEqual(list(mapping["records"].values()).count("PROJECT.md"), 5)
        self.assertIn("SEC-01", self.cli("route", "--task", "discovery", "--format", "smart"))
        self.assertIn("untouched template", self.cli("doctor", expected=2))
        args = ("--task", "feature", "--surface", "frontend")
        note.write_text(note.read_text().replace("Who has the problem?", "Shoppers cannot search."))
        blocked = self.cli("route", *args, "--format", "smart", expected=2)
        self.assertIn("unfinished section", blocked)
        self.assertIn("active_task", blocked)
        self.assertNotIn("ENG-01", blocked)
        self.assertEqual(blocked.count("PROJECT.md"), 1)
        note.write_text("\n".join(f"## {key}\nSynthetic example only." for key, value in
                                  mapping["records"].items() if value))
        ready = self.cli("route", *args, "--format", "smart")
        self.assertEqual(ready, self.cli("route", *args, "--format", "compact", "--include-controls"))
        self.assertIn("not approval", ready)
        self.assertIn("Errors 0", self.cli("doctor", *args))

    def test_collision_and_invalid_mappings_never_write(self):
        for bad in ("unknown=foo", "active_task=../other", "release=", "active_task=http://invalid",
                    "release,release=file.md", "operations=https://user:pass@invalid"):
            self.cli("init", "--profile", "lite", "--map", bad, expected=2)
        self.cli("init", "--lite", "--map", "active_task=file.md", expected=2)
        self.assertFalse(self.project.exists())
        self.project.mkdir()
        note = self.project / "PROJECT.md"
        note.write_text("original")
        self.cli("init", "--lite", expected=2)
        self.assertEqual(note.read_text(), "original")
        self.assertEqual(list(self.project.iterdir()), [note])

    def test_empty_note_and_external_evidence(self):
        self.cli("init", "--profile", "standard", "--map", "active_task,product_requirements=note.md",
                 "--map", "solution_design=design.md", "--map", "gate_decisions=https://example.invalid/gates")
        args = ("--task", "feature", "--surface", "frontend")
        (self.project / "note.md").write_text(" \n\t")
        self.assertIn("solution_design: missing", self.cli("doctor", *args, expected=2))
        (self.project / "design.md").write_text("Private fixture text <pending>")
        checks = self.cli("doctor", *args, expected=2)
        self.assertIn("active_task: empty", checks)
        self.assertIn("check placeholders", checks)
        self.assertIn("external-unverified", checks)
        self.assertNotIn("Private fixture", checks)
        # Existing script behavior checks locations only.
        self.assertEqual(json.loads(self.cli("route", *args, "--require-records"))["status"], "context-plan")
        self.assertIn("Checks deferred", self.cli("route", *args, "--format", "smart", expected=2))
        (self.project / "note.md").write_text("Feature and scope")
        ready = self.cli("route", *args, "--format", "smart")
        self.assertIn("external-unverified", ready)
        self.assertIn("check placeholders", ready)
        self.assertNotIn("Private fixture", ready)

    def test_doctor_respects_scope_and_project_boundaries(self):
        self.cli("init", "--profile", "standard", "--adapter", "all", "--map", "operations=runbook.md")
        self.cli("doctor", "--task", "discovery")
        self.assertIn("operations: missing", self.cli("doctor", expected=2))
        (self.project / "CLAUDE.md").unlink()
        self.assertIn("Restore CLAUDE.md", self.cli("doctor", "--task", "discovery", expected=2))
        (self.project / "runbook.md").symlink_to(ROOT / "README.md")
        self.cli("doctor", expected=2)
        self.cli("route", "--task", "incident", "--format", "smart", expected=2)

    def test_smart_risk_and_incident(self):
        self.cli("init", "--profile", "high-assurance", "--map", "operations=ops.md")
        args = ("--task", "incident", "--format", "smart")
        self.assertIn("Independent qualified review", self.cli("route", *args, expected=2))
        (self.project / "ops.md").write_text("Runbook link")
        ready = self.cli("route", *args)
        self.assertIn("templates/incident.md", ready)
        self.assertNotIn("feature-change", ready)
        self.cli("route", *args, "--risk", "lite", expected=2)
        self.cli("doctor", "--task", "incident", "--risk", "lite", expected=2)
        (self.project / "incident.md").write_text("Incident draft")
        self.assertNotIn("templates/incident.md", self.cli("route", *args, "--record", "incident.md"))

    def test_required_drafts_are_hints_only(self):
        self.cli("init", "--profile", "standard", "--map", "active_task=issue.md")
        args = ("--task", "feature", "--surface", "frontend")
        expected = {
            "active_task": "feature-change.md",
            "product_requirements": "product-requirements.md",
            "solution_design": "solution-design.md",
            "gate_decisions": "gate-decision.md",
        }
        plan = json.loads(self.cli("route", *args, "--require-records", expected=2))
        self.assertCountEqual(plan["missing_required_records"], expected)
        blocked = self.cli("route", *args, "--format", "smart", expected=2)
        doctor = self.cli("doctor", *args, expected=2)
        for item in plan["project_records"]:
            name = item["record"]
            path = "templates/" + expected[name]
            self.assertEqual(item["mode"], "required")
            self.assertEqual(item["template_if_creating"], path)
            self.assertIn(f"{name} -> {path}", blocked)
            self.assertIn(path, doctor)
        self.assertNotIn("ENG-01", blocked)
        self.assertFalse((self.project / "issue.md").exists())
        (self.project / "issue.md").write_text("Existing issue")
        self.assertNotIn("feature-change.md", self.cli("route", *args, "--format", "smart", expected=2))

    def test_optional_drafts_do_not_block_design_or_review(self):
        self.cli("init", "--profile", "standard", "--map",
                 "product_requirements,active_task,solution_design,gate_decisions=spec.md")
        (self.project / "spec.md").write_text("Existing decisions and design")
        args = ("--surface", "data", "--surface", "security")
        design = self.cli("route", "--task", "architecture", *args, "--format", "smart")
        for filename in ("architecture-decision.md", "data-design.md", "security-privacy-design.md"):
            self.assertIn("templates/" + filename, design)
        self.assertNotIn("templates/solution-design.md", design)
        review = self.cli("route", "--task", "review", *args, "--format", "compact")
        self.assertIn("verification (if-present)", review)
        self.assertIn("templates/verification-plan.md", review)
        self.assertNotIn("architecture-decision.md", review)
        self.assertNotIn("runtime-ai-design.md", review)

    def test_lite_groups_hints_and_preserves_escalation_and_incidents(self):
        self.cli("init", "--profile", "lite", "--map", "operations=ops.md")
        args = ("--task", "feature", "--surface", "frontend", "--format", "smart")
        lite = self.cli("route", *args, expected=2)
        self.assertEqual(lite.count("templates/lite.md"), 1)
        self.assertIn("gate_decisions", lite)
        high = self.cli("route", *args, "--risk", "high-assurance", expected=2)
        self.assertNotIn("lite.md", high)
        self.assertIn("templates/feature-change.md", high)
        self.assertIn("Independent qualified review", high)
        (self.project / "ops.md").write_text("Runbook")
        incident = self.cli("route", "--task", "incident", "--format", "smart")
        self.assertIn("templates/incident.md", incident)
        self.assertNotIn("lite.md", incident)

    def test_smart_hides_optional_hints_when_blocked_and_respects_external_links(self):
        self.cli("init", "--profile", "standard", "--map", "gate_decisions=https://example.invalid/gates")
        plan = self.cli("route", "--task", "release", "--surface", "data", "--format", "smart", expected=2)
        self.assertIn("templates/service-operations.md", plan)
        self.assertIn("templates/verification-plan.md", plan)
        self.assertIn("external-unverified", plan)
        for template in ("data-design.md", "gate-decision.md", "release-record.md"):
            self.assertNotIn(template, plan)

    def test_draft_hint_must_be_pinned(self):
        copy = self.project.parent / "framework"
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns("__pycache__"))
        cli = copy / "tools/ai_pep.py"
        self.assertEqual(run("init", "--project", self.project, "--profile", "standard", cli=cli).returncode, 0)
        (copy / "templates/feature-change.md").write_text("Changed after pinning")
        result = run("route", "--project", self.project, "--task", "feature",
                     "--surface", "frontend", "--format", "smart", cli=cli)
        self.assertEqual(result.returncode, 2)
        self.assertIn("templates/feature-change.md", result.stderr)
        self.assertFalse(result.stdout)

    def test_suggestions_are_advisory(self):
        for description, task, areas in [
            ("Build a shop application using Next.js, NestJS and PostgreSQL", "discovery", ["frontend", "backend", "data"]),
            ("Fix the React login button", "feature", ["frontend", "security"]),
            ("Review an API migration", "review", ["backend", "data"]),
            ("Design a database schema", "architecture", ["data"]),
            ("Add privileged MCP tool calls", "feature", ["ai-tools"]),
            ("Evaluate model with RAG", "ai", ["ai-rag"]),
            ("Write acceptance criteria", "requirements", []),
            ("Deploy the API", "release", ["backend", "infrastructure"]),
            ("Production outage", "incident", []),
            ("Post-release review", "outcome-review", []),
            ("Retire service", "retirement", ["backend"]),
        ]:
            with self.subTest(description=description):
                output = self.cli("suggest", description)
                self.assertIn("Suggestion only", output)
                command = shlex.split(output.splitlines()[-1])
                self.assertIn(str(self.project), command)
                self.assertEqual(command[command.index("--task") + 1], task)
                self.assertEqual([command[i + 1] for i, x in enumerate(command) if x == "--surface"], areas)
                if "privileged" in description:
                    self.assertIn("high-assurance", command)
        for unclear in ("fix it", "review and deploy API", "something unclear"):
            self.assertNotIn("--task", self.cli("suggest", unclear))
        self.assertFalse(self.project.exists())

    def test_local_release_exercise(self):
        shutil.copytree(ROOT / "tests/fixtures/catalog", self.project)
        self.cli("init", "--profile", "lite",
                 "--map", "product_brief,product_requirements,solution_design,active_task,gate_decisions=PROJECT.md",
                 "--map", "verification,release,operations=RELEASE.md")
        self.cli("doctor")
        gates = set()
        for task in ("discovery", "requirements", "architecture", "feature", "review", "release", "outcome-review"):
            surface = ["--surface", "backend"] if task in ("architecture", "feature", "review", "release") else []
            plan = self.cli("route", "--task", task, *surface, "--format", "smart")
            for line in plan.splitlines():
                if " sections " in line:
                    gates.update(line.split(" sections ")[1].split(", "))
        self.assertEqual(gates, {f"G{i}" for i in range(1, 9)})
        subprocess.run([sys.executable, "-m", "zipapp", "src", "-m", "catalog:main", "-o", "catalog.pyz"],
                       cwd=self.project, check=True)
        check = subprocess.run([sys.executable, "verify_catalog.py"], cwd=self.project,
                               capture_output=True, text=True)
        self.assertEqual(check.returncode, 0, check.stderr)
        self.assertIn("Ran 5 tests", check.stderr)


class ContextBudgets(unittest.TestCase):
    def test_output_budgets(self):
        # Offline by default. Enable exact token counts in a tokenizer environment.
        options = ["--check"]
        if os.environ.get("AI_PEP_TEST_TOKENS") == "1":
            options.append("--tokens")
        result = run(*options, cli=ROOT / "tools/benchmark.py")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.count("    blocked    "), 3)
        self.assertEqual(result.stdout.count("    smart    "), 4)


if __name__ == "__main__":
    unittest.main()
