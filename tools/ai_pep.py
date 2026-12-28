#!/usr/bin/env python3
"""AI-PEP: local, read-only context routing and non-overwriting setup."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shlex
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ("lite", "standard", "high-assurance")
ADAPTERS = ("codex", "claude", "cursor", "all")
STANDARD = {
    "ENG": "standards/engineering-standards.md",
    "SEC": "standards/security-standards.md",
    "AI": "standards/ai-engineering-standards.md",
    "DOD": "standards/definition-of-done.md",
}
ROW = re.compile(r"^\| ((?:ENG|SEC|AI|DOD)-\d{2}) \|")
LITE_ROLES = ("product_brief", "product_requirements", "solution_design", "active_task", "gate_decisions")


class FrameworkError(Exception):
    pass


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise FrameworkError(f"{path}: expected a JSON object")
    return value


def dump(value: dict) -> str:
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


def contained(root: Path, relative: str) -> Path:
    p = Path(relative)
    if p.is_absolute() or not relative or ".." in p.parts:
        raise FrameworkError(f"Expected a safe project/framework-relative path: {relative}")
    resolved = (root / p).resolve()
    if not resolved.is_relative_to(root.resolve()):
        raise FrameworkError(f"Path escapes its root: {relative}")
    return resolved


class Framework:
    def __init__(self, root: Path = ROOT):
        self.root = root.resolve()
        self.lock_file = self.root / "LOCK.json"
        lock = load_json(self.lock_file)
        if lock.get("schema_version") != 1:
            raise FrameworkError("Unsupported lock schema")
        self.version = lock["version"]
        self.files = lock["files"]
        self.lock_sha256 = digest(self.lock_file)
        if self.checked("VERSION").read_text(encoding="utf-8").strip() != self.version:
            raise FrameworkError("Framework version and lock disagree")
        self.routing = load_json(self.checked("routing/routes.json"))
        if self.routing.get("schema_version") != 1:
            raise FrameworkError("Unsupported routing schema")

    def checked(self, rel: str) -> Path:
        p = contained(self.root, rel)
        if rel not in self.files or not p.is_file() or digest(p) != self.files[rel]:
            raise FrameworkError(f"Framework file missing, unpinned or changed: {rel}")
        return p

    def controls(self, ids: list[str], include: bool) -> list[dict]:
        groups: dict[str, dict[str, tuple[int, str]]] = {}
        output = []
        for identifier in dict.fromkeys(ids):
            prefix = identifier.split("-")[0]
            if prefix not in STANDARD:
                raise FrameworkError(f"Unknown control: {identifier}")
            source = STANDARD[prefix]
            if source not in groups:
                rows = {}
                for number, line in enumerate(self.checked(source).read_text(encoding="utf-8").splitlines(), 1):
                    match = ROW.match(line)
                    if match:
                        if match[1] in rows:
                            raise FrameworkError(f"Duplicate control: {match[1]}")
                        rows[match[1]] = (number, line)
                groups[source] = rows
            if identifier not in groups[source]:
                raise FrameworkError(f"Unknown control: {identifier}")
            number, line = groups[source][identifier]
            item = {"id": identifier, "path": source, "line": number}
            if include:
                item["row"] = line
            output.append(item)
        return output

    def validate(self) -> dict:
        for rel in self.files:
            self.checked(rel)
        ids = []
        for group in ("routes", "surfaces"):
            for entry in self.routing[group].values():
                ids += entry["controls"]
                missing = entry["records"].keys() - entry["templates"].keys()
                if missing:
                    raise FrameworkError(f"Missing record templates: {', '.join(sorted(missing))}")
                for skill in entry["skills"]:
                    self.checked(f"skills/{skill}/SKILL.md")
                for template in entry["templates"].values():
                    self.checked(f"templates/{template}")
                for gate in entry.get("gates", []):
                    self.checked(self.routing["gates"][gate])
        self.controls(ids, False)
        hints = load_json(self.checked("routing/suggestions.json"))
        for group in ("routes", "surfaces"):
            if hints[group].keys() != self.routing[group].keys():
                raise FrameworkError(f"Suggestion keys must match routing {group}")
        note = self.checked("templates/lite.md").read_text(encoding="utf-8")
        if not set(LITE_ROLES).issubset(note_sections(note)):
            raise FrameworkError("Missing Lite note section")
        return {"status": "verified", "version": self.version,
                "files": len(self.files), "routes": len(self.routing["routes"]),
                "surfaces": len(self.routing["surfaces"]),
                "routed_control_ids": len(set(ids))}


def project_manifest(project: Path, fw: Framework) -> tuple[dict, dict]:
    manifest = contained(project, ".ai-pep/manifest.json")
    mapping = contained(project, ".ai-pep/context-map.json")
    if not manifest.is_file() or not mapping.is_file():
        raise FrameworkError(
            f"Missing AI-PEP settings in {project}. Check --project. For a new project use init. "
            "For an existing project see starter/README.md."
        )
    m = load_json(manifest)
    c = load_json(mapping)
    if m.get("schema_version") != 1 or c.get("schema_version") != 1:
        raise FrameworkError("Unsupported project manifest/context map schema")
    pin = m["framework"]
    if (project / pin["location"]).resolve() != fw.root:
        raise FrameworkError("Invoke the framework checkout pinned by this project, not a different copy")
    if pin["version"] != fw.version or pin["lock_sha256"] != fw.lock_sha256:
        raise FrameworkError("Framework pin mismatch; obtain the pinned release or explicitly review an upgrade")
    if m["profile"] not in PROFILES or not isinstance(c["records"], dict):
        raise FrameworkError("Invalid project profile or record map")
    return m, c


def record_status(project: Path, name: str, value: str | None) -> str:
    if value is None or value == "":
        return "unmapped"
    if not isinstance(value, str) or not value.strip() or any(ord(c) < 32 for c in value):
        raise FrameworkError(f"Invalid record location: {name}")
    if value.startswith("https://"):
        u = urlsplit(value)
        if not u.hostname or u.username or u.password or any(c.isspace() for c in value):
            raise FrameworkError(f"Invalid external record URI: {name}")
        return "external-unverified"
    if "://" in value:
        raise FrameworkError(f"Use a local path or HTTPS link for {name}")
    return "present" if contained(project, value).is_file() else "missing"


def init(fw: Framework, args: argparse.Namespace) -> dict:
    project = Path(args.project).expanduser().resolve()
    if project == fw.root or project.is_relative_to(fw.root) or fw.root.is_relative_to(project):
        raise FrameworkError("Framework and product must be separate, non-overlapping directories")
    if project.exists() and not project.is_dir():
        raise FrameworkError("Project path is not a directory")
    fw.validate()
    selected = set(args.adapter or ["codex"])
    if "all" in selected:
        selected = {"codex", "claude", "cursor"}
    try:
        location = os.path.relpath(fw.root, project)
    except ValueError:  # Windows paths on different drives.
        location = str(fw.root)
    manifest = load_json(fw.checked("starter/project/.ai-pep/manifest.json"))
    manifest.update(product=args.name or project.name, profile=args.profile,
                    adapters=sorted(selected))
    manifest["framework"] = {
        "location": location, "version": fw.version, "lock_sha256": fw.lock_sha256,
    }
    files = {
        "AGENTS.md": fw.checked("starter/project/AGENTS.md").read_text(encoding="utf-8"),
        ".ai-pep/manifest.json": dump(manifest),
        ".ai-pep/context-map.json": fw.checked("starter/project/.ai-pep/context-map.json").read_text(encoding="utf-8"),
    }
    if args.lite or args.map:
        mapping = json.loads(files[".ai-pep/context-map.json"])
        assigned = set()
        if args.lite:
            files["PROJECT.md"] = fw.checked("templates/lite.md").read_text(encoding="utf-8")
            mapping["records"].update(dict.fromkeys(LITE_ROLES, "PROJECT.md"))
            assigned.update(LITE_ROLES)
        for entry in args.map or []:
            keys, _, value = entry.partition("=")
            for name in keys.split(","):
                if name in assigned or name not in mapping["records"]:
                    raise FrameworkError(f"Duplicate or unknown record: {name}")
                if record_status(project, name, value) == "unmapped":
                    raise FrameworkError("Expected --map role=path")
                assigned.add(name)
                mapping["records"][name] = value
        files[".ai-pep/context-map.json"] = dump(mapping)
    if "claude" in selected:
        files["CLAUDE.md"] = fw.checked("adapters/claude/CLAUDE.md").read_text(encoding="utf-8")
    if "cursor" in selected:
        files[".cursor/rules/ai-pep.mdc"] = fw.checked("adapters/cursor/ai-pep.mdc").read_text(encoding="utf-8")

    collisions = []
    for rel in files:
        target = project / rel
        contained(project, rel)
        if target.exists() or target.is_symlink():
            collisions.append(rel)
        for parent in target.parents:
            if parent == project:
                break
            if parent.is_symlink() or (parent.exists() and not parent.is_dir()):
                collisions.append(str(parent.relative_to(project)))
    if collisions:
        raise FrameworkError("Refusing to overwrite or cross conflicting paths: " + ", ".join(sorted(set(collisions))))
    created: list[Path] = []
    if not args.dry_run:
        try:
            for rel, content in files.items():
                target = project / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("x", encoding="utf-8", newline="\n") as handle:
                    created.append(target)
                    handle.write(content)
        except OSError:
            for target in reversed(created):
                target.unlink(missing_ok=True)
            raise
    return {"status": "dry-run" if args.dry_run else "initialized",
            "project": str(project), "framework": str(fw.root), "version": fw.version,
            "files": list(files), "profile": args.profile,
            "next": ("Draft PROJECT.md one section at a time. Start with discovery. No approvals recorded."
                     if args.lite else "Map existing product records; start with discovery for a new product. No git repository or application code created.")}


def route(fw: Framework, args: argparse.Namespace) -> dict:
    project = Path(args.project).expanduser().resolve()
    manifest, context = project_manifest(project, fw)
    routes, overlays = fw.routing["routes"], fw.routing["surfaces"]
    if args.task not in routes:
        raise FrameworkError(f"Unknown task {args.task}; choose: {', '.join(routes)}")
    config = routes[args.task]
    surfaces = list(dict.fromkeys(args.surface or []))
    if args.task == "ai" or any(s.startswith("ai-") for s in surfaces):
        if "ai" not in surfaces:
            surfaces.insert(0, "ai")
    if config["surface_required"] and not surfaces:
        raise FrameworkError(f"{args.task} needs --surface (repeat for each affected area). Choose: {', '.join(overlays)}")
    invalid = set(surfaces) - set(overlays)
    if invalid:
        raise FrameworkError(f"Unknown surface(s): {', '.join(sorted(invalid))}. Choose: {', '.join(overlays)}")
    risk = args.risk or manifest["profile"]
    if PROFILES.index(risk) < PROFILES.index(manifest["profile"]):
        raise FrameworkError("Risk may escalate per task, not silently downgrade the product profile")
    skills, ids = list(config["skills"]), list(config["controls"])
    records, templates = dict(config["records"]), dict(config["templates"])
    for surface in surfaces:
        o = overlays[surface]
        skills.extend(o["skills"])
        ids.extend(o["controls"])
        for k, v in o["records"].items():
            records.setdefault(k, v)
        templates.update(o["templates"])
    if "ai" in surfaces:
        if args.task in ("feature", "review", "release"):
            records["runtime_ai"] = "required"
        elif args.task in ("ai", "architecture"):
            records["runtime_ai"] = "create-or-update"
    if args.record and "active_task" not in records:
        raise FrameworkError("This task has no active_task route; map the relevant canonical record instead")
    locations = dict(context["records"])
    if args.record:
        locations["active_task"] = args.record
    missing, mapped = [], []
    for name, mode in records.items():
        value = locations.get(name)
        entry = {"record": name, "mode": mode, "location": value}
        entry["status"] = record_status(project, name, value)
        if entry["status"] in ("missing", "unmapped"):
            if mode == "required":
                missing.append(name)
            # A draft hint never changes the record's mode, location or gate status.
            path = f"templates/{templates[name]}"
            fw.checked(path)
            entry["template_if_creating"] = path
        mapped.append(entry)
    selected_skills = [f"skills/{skill}/SKILL.md" for skill in dict.fromkeys(skills)]
    for p in selected_skills:
        fw.checked(p)
    gates = []
    for gate in config["gates"]:
        f = fw.routing["gates"][gate]
        fw.checked(f)
        gates.append({"gate": gate, "path": f, "read_only_relevant_section": True})
    out = {
        "task": args.task, "profile": risk, "surfaces": surfaces,
        "framework_root": str(fw.root), "framework_version": fw.version,
        "project_root": str(project), "skills": selected_skills,
        "controls": fw.controls(ids, args.include_controls),
        "gate_sections": gates, "project_records": mapped,
        "missing_required_records": missing,
        "optional_template_catalog": "templates/README.md",
        "decision": "routing-only; not approval or permission. Inspect actual evidence and current gate status.",
        "review": "Independent qualified review required for high assurance; apply applicable controls and stop on required missing context." if risk == "high-assurance" else "Escalate risk and load additional controls when scope changes.",
    }
    if missing and args.require_records:
        out["status"] = "blocked-missing-records"
    else:
        out["status"] = "context-plan"
    return out


def draft_hint(fw: Framework, item: dict, profile: str) -> str:
    """Prefer a shared note for Lite, but keep the dedicated incident workflow."""
    path = item.get("template_if_creating", "")
    name = item["record"]
    if path and profile == "lite" and name in LITE_ROLES and path != "templates/incident.md":
        fw.checked("templates/lite.md")
        # Keep the current draft's heading separate from shared prerequisites.
        return "templates/lite.md#" + name if item["mode"] == "create-or-update" else "templates/lite.md"
    return path


def compact_plan(plan: dict, fw: Framework) -> str:
    """Group the verified JSON plan by file. Keep decisions and missing inputs visible."""
    lite = plan["profile"] == "lite"
    lines = [
        " / ".join([plan["task"], plan["profile"], *plan["surfaces"], plan["status"]]),
        "Plan only, not approval. Verify evidence and human decisions before proceeding.",
        plan["review"],
    ]
    if plan["missing_required_records"]:
        lines.append("Missing required records (resolve first): " + ", ".join(plan["missing_required_records"]))

    # A shared draft needs just one path. Keep each role's mode on the same line.
    records = {}
    for item in plan["project_records"]:
        if lite and item["mode"] == "if-present" and item["status"] == "unmapped":
            continue
        template = draft_hint(fw, item, plan["profile"])
        key = (item["status"], item["location"], template)
        records.setdefault(key, []).append(f"{item['record']} ({item['mode']})")
    lines.append("Project " + json.dumps(plan["project_root"], ensure_ascii=False))
    for (status, location, hint), roles in records.items():
        path = " " + json.dumps(location, ensure_ascii=False) if location else ""
        suffix = f" draft from {hint}" if hint else ""
        lines.append(f"  {status}{path}: {', '.join(roles)}{suffix}")

    lines.append(f"Framework {plan['framework_version']} " + json.dumps(plan["framework_root"], ensure_ascii=False))
    lines.extend("  Read " + skill for skill in plan["skills"])
    adr = fw.routing["routes"][plan["task"]]["templates"].get("adr")
    if adr:
        fw.checked(f"templates/{adr}")
        lines.append(f"  For material design decisions only: templates/{adr}")
    gates = {}
    for section in plan["gate_sections"]:
        gates.setdefault(section["path"], []).append(section["gate"])
    for path, names in gates.items():
        lines.append(f"  {path} sections {', '.join(names)}")

    controls = {}
    for control in plan["controls"]:
        controls.setdefault(control["path"], []).append(control)
    for path, group in controls.items():
        group.sort(key=lambda c: c["line"])
        if "row" in group[0]:
            lines.append(path)
            lines.extend(f"{c['line']} {c['row']}" for c in group)
        else:
            refs = " ".join(f"{c['id']}@{c['line']}" for c in group)
            lines.append(f"  {path} (ID@line) {refs}")
    return "\n".join(lines) + "\n"


def note_sections(text: str) -> dict[str, str]:
    parts = re.split(r"^##[ \t]+(.+?)[ \t]*$", text, flags=re.MULTILINE)
    return {name: body.strip() for name, body in zip(parts[1::2], parts[2::2])}


def inspect_files(fw: Framework, project: Path, records: list[dict]) -> dict[str, str]:
    """Bounded local checks. Never return document contents or fetch external records."""
    issues = {}
    cache = {}
    blank_note = note_sections(fw.checked("templates/lite.md").read_text(encoding="utf-8"))
    templates = {value for key, value in fw.files.items() if key.startswith("templates/")}
    for record in records:
        name, status = record["record"], record["status"]
        if status != "present":
            if status != "unmapped" or record["mode"] == "required":
                issues[name] = status
            continue
        path = contained(project, record["location"])
        if path not in cache:
            with path.open("rb") as stream:
                data = stream.read(65537)
            text = data.decode("utf-8-sig", errors="replace").replace("\r\n", "\n").strip()
            cache[path] = (text, len(data) > 65536, hashlib.sha256(data).hexdigest())
        text, truncated, fingerprint = cache[path]
        if not text:
            issues[name] = "empty" if not truncated else "check large file"
        elif fingerprint in templates:
            issues[name] = "untouched template"
        elif "\x00" in text:
            issues[name] = "inspect binary manually"
        else:
            sections = note_sections(text)
            body = sections.get(name, "" if text.startswith("# Low-risk change\n") and name in LITE_ROLES else text)
            if not body or body == blank_note.get(name) or re.fullmatch(
                    r"(?i)<?(?:pending|todo|tbd|fill me in)>?", body):
                issues[name] = "unfinished section"
            elif re.search(r"(?i)<(?:pending[^>\n]*|todo|tbd|owner|date|id)>|\b(?:TODO|TBD)\b", body):
                issues[name] = "check placeholders"
            elif truncated:
                issues[name] = "check large file"
    return issues


BLOCKERS = {"missing", "unmapped", "empty", "untouched template", "unfinished section"}


def doctor(fw: Framework, args: argparse.Namespace) -> int:
    project = Path(args.project).expanduser().resolve()
    manifest, context = project_manifest(project, fw)
    fw.validate()
    errors, warnings = [], []
    if not isinstance(manifest.get("product"), str) or not manifest["product"].strip():
        errors.append("Set a product name in the manifest")
    adapters = manifest.get("adapters", [])
    if not isinstance(adapters, list) or any(a not in ADAPTERS[:-1] for a in adapters):
        errors.append("Check adapters in the manifest")
        adapters = []
    for adapter, rel in (("codex", "AGENTS.md"), ("claude", "CLAUDE.md"), ("cursor", ".cursor/rules/ai-pep.mdc")):
        if adapter != "codex" and adapter not in adapters:
            continue
        path = contained(project, rel)
        content = path.read_text(encoding="utf-8") if path.is_file() else ""
        if not content.strip():
            errors.append(f"Restore {rel}")
        elif rel == "AGENTS.md" and "<pending" in content:
            warnings.append("Fill the owner links in AGENTS.md before implementation")
    known = load_json(fw.checked("starter/project/.ai-pep/context-map.json"))["records"]
    for key in sorted(context["records"].keys() - known.keys()):
        warnings.append(f"Unknown record key {json.dumps(key)}")
    if args.task:
        plan = route(fw, args)
        records = plan["project_records"]
    else:
        if args.surface or args.risk or args.record:
            raise FrameworkError("Specify --task to check a particular route")
        records = [{"record": name, "location": value, "mode": "if-present",
                    "status": record_status(project, name, value)}
                   for name, value in context["records"].items()]
        if not any(item["status"] != "unmapped" for item in records):
            warnings.append("No records mapped yet. Start with discovery or map existing work")
    issues = inspect_files(fw, project, records)
    for item in records:
        name = item["record"]
        issue = issues.get(name)
        if issue:
            required = not args.task or item["mode"] == "required"
            target = errors if required and issue in BLOCKERS else warnings
            hint = draft_hint(fw, item, plan["profile"]) if args.task else ""
            target.append(f"{name}: {issue}" + (f" (draft from {hint})" if hint else ""))
    for label, problems in (("Fix", errors), ("Review", warnings)):
        for problem in problems:
            print(f"{label}  {problem}")
    print(f"Errors {len(errors)} | Warnings {len(warnings)}. Local checks only. Verify evidence and approvals.")
    return 2 if errors else 0


def smart_plan(fw: Framework, plan: dict) -> tuple[str, int]:
    required = [item for item in plan["project_records"] if item["mode"] == "required"]
    issues = inspect_files(fw, Path(plan["project_root"]), required) if required else {}
    if any(issue in BLOCKERS for issue in issues.values()):
        lines = [f"{plan['task']} / {plan['profile']} / blocked. No approval."]
        grouped = {}
        for record in required:
            name = record["record"]
            if name in issues:
                hint = draft_hint(fw, record, plan["profile"])
                drafts = grouped.setdefault((issues[name], record["location"]), {})
                drafts.setdefault(hint, []).append(name)
        for (issue, location), drafts in grouped.items():
            target = ".ai-pep/context-map.json" if issue == "unmapped" else json.dumps(location, ensure_ascii=False)
            lines.append(f"{issue} {target}")
            for hint, names in drafts.items():
                lines.append("  " + ", ".join(names) + (f" -> {hint}" if hint else ""))
        lines.append("Link or complete these records and rerun. Checks deferred.")
        if plan["profile"] == "high-assurance":
            lines.append(plan["review"])
        return "\n".join(lines) + "\n", 2
    warnings = [f"Review {name}: {issue}\n" for name, issue in issues.items() if issue != "external-unverified"]
    plan["controls"] = fw.controls([c["id"] for c in plan["controls"]], True)
    return "".join(warnings) + compact_plan(plan, fw), 0


def suggest(fw: Framework, args: argparse.Namespace) -> str:
    """Match phrases locally. Do not execute suggestions or treat them as scope decisions."""
    hints = load_json(fw.checked("routing/suggestions.json"))
    text = " " + re.sub(r"[^a-z0-9]+", " ", args.description.lower()).strip() + " "

    def matches(terms):
        return any(f" {term} " in text for term in terms)

    tasks = [name for name, terms in hints["routes"].items() if matches(terms)]
    surfaces = [name for name, terms in hints["surfaces"].items() if matches(terms)]
    # More specific phrases can contain a generic action ("post release", "new app").
    if "outcome-review" in tasks:
        tasks = [t for t in tasks if t not in ("review", "release")]
    if re.search(r"\b(?:build|create|develop) (?:an? |my )(?:\w+ ){0,4}(?:app|application|website|product|platform)\b", text):
        if "discovery" not in tasks:
            tasks.append("discovery")
    if "discovery" in tasks:
        tasks = [t for t in tasks if t != "feature"]
    if "ai" in tasks and "architecture" in tasks and matches(["ai design"]):
        tasks.remove("architecture")
    if any(s.startswith("ai-") for s in surfaces) and "ai" in surfaces:
        surfaces.remove("ai")
    if not tasks and any(s.startswith("ai") for s in surfaces):
        tasks.append("ai")
    lines = ["Suggestion only. Confirm task, areas and risk. Nothing executed."]
    if any(ord(c) < 32 for c in args.project):
        raise FrameworkError("Invalid project path")
    if len(tasks) != 1:
        lines.append("Choose one task: " + ", ".join(tasks or fw.routing["routes"]))
    if not surfaces and any(fw.routing["routes"][t]["surface_required"] for t in tasks):
        if len(tasks) == 1:
            lines.append(f"Likely task: {tasks[0]}")
        lines.append("Choose affected areas: " + ", ".join(fw.routing["surfaces"]))
    elif len(tasks) == 1:
        command = ["python3", sys.argv[0], "route", "--project", args.project,
                   "--task", tasks[0], "--format", "smart"]
        for surface in surfaces:
            command.extend(["--surface", surface])
        if matches(hints["high_assurance"]):
            command.extend(["--risk", "high-assurance"])
        lines.append(shlex.join(command))
    elif surfaces:
        lines.append("Possible areas: " + ", ".join(surfaces))
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    p = subs.add_parser("init", help="Initialize a separate project without overwriting files")
    p.add_argument("--project", required=True, help="Product folder outside the framework directory")
    p.add_argument("--name", help="Product name (defaults to the folder name)")
    profiles = p.add_mutually_exclusive_group(required=True)
    profiles.add_argument("--profile", choices=PROFILES)
    profiles.add_argument("--lite", action="store_true", help="Start Lite with one linked PROJECT.md draft")
    p.add_argument("--map", action="append", metavar="ROLE=PATH", help="Link a record or comma-separated roles. Repeat as needed")
    p.add_argument("--adapter", choices=ADAPTERS, action="append")
    p.add_argument("--dry-run", action="store_true", help="Check destinations without creating files")
    p = subs.add_parser("suggest", help="Suggest a route from a short description, offline")
    p.add_argument("description", help="Brief, non-sensitive English task description")
    p.add_argument("--project", default="." if Path(".ai-pep/manifest.json").is_file() else "../my-product",
                   help="Product path for the example command")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--project", default=".", help="Product folder (defaults to the current directory)")
    common.add_argument("--surface", action="append", help="Repeat for each affected area, e.g. frontend or backend")
    common.add_argument("--risk", choices=PROFILES, help="Raise the review level for this task only")
    common.add_argument("--record", help="Override active_task with a project-relative file or external reference")
    p = subs.add_parser("doctor", parents=[common], help="Check the local setup and mapped records")
    p.add_argument("--task", help="Limit record checks to this task and include missing prerequisites")
    p.set_defaults(include_controls=False, require_records=True)
    p = subs.add_parser("route", parents=[common], help="Return a task-specific context plan, never execute actions")
    p.add_argument("--task", required=True, help="Start with discovery for a new idea or feature for a scoped change")
    p.add_argument("--format", choices=("json", "compact", "smart"), default="json",
                   help="smart defers checks if blocked, compact groups references, json is the default")
    p.add_argument("--include-controls", action="store_true", help="Print full selected rows in json or compact mode")
    p.add_argument("--require-records", action="store_true", help="Exit 2 for missing required locations")
    p.epilog = "For task names, affected areas and commands see guides/commands.md."
    subs.add_parser("validate", help="Verify release lock and routing references")
    args = parser.parse_args()
    try:
        fw = Framework()
        if args.command == "init":
            if args.lite:
                args.profile = "lite"
            result = init(fw, args)
        elif args.command == "suggest":
            print(suggest(fw, args))
            return 0
        elif args.command == "doctor":
            return doctor(fw, args)
        elif args.command == "route":
            if args.format == "smart" and args.include_controls:
                parser.error("Smart mode already expands checks when ready. Use compact for unconditional rows.")
            result = route(fw, args)
            if args.format == "smart":
                output, code = smart_plan(fw, result)
                print(output, end="")
                return code
        else:
            result = fw.validate()
        if args.command == "route" and args.format == "compact":
            print(compact_plan(result, fw), end="")
        else:
            print(dump(result), end="")
        return 2 if result.get("status") == "blocked-missing-records" else 0
    except (FrameworkError, OSError, ValueError, KeyError, TypeError) as exc:
        print(f"AI-PEP: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
