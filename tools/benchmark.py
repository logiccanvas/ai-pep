#!/usr/bin/env python3
"""Measure route text and selected instructions in temporary synthetic projects."""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Per-case ceilings include the smart plan, starter and selected skills.
# Leave modest headroom for wording. Review changes alongside the relevant checks.
CASES = (
    ("discovery", "lite", (), 4450, 910),
    ("feature", "lite", ("frontend",), 9800, 1930),
    ("feature", "high-assurance", ("backend", "ai-tools"), 17750, 3490),
    ("release", "standard", ("data", "infrastructure"), 11300, 2220),
)


def run(project, command, *options, expected=0):
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools/ai_pep.py"), command, "--project", str(project), *options],
        capture_output=True, text=True, encoding="utf-8",
    )
    if result.returncode != expected:
        raise RuntimeError(result.stderr or result.stdout)
    return result.stdout


def measure(project, task, profile, surfaces, count, json_only):
    run(project, "init", "--profile", profile)

    def route(*flags, expected=0):
        args = ["--task", task, "--require-records"]
        for surface in surfaces:
            args.extend(["--surface", surface])
        return run(project, "route", *args, *flags, expected=expected)

    def size(text):
        for path, alias in ((project, "/product"), (ROOT, "/ai-pep")):
            text = text.replace(json.dumps(str(path), ensure_ascii=False)[1:-1], alias)
        return count(text)

    if task != "discovery":
        if not json_only:
            full = route("--format", "compact", "--include-controls", expected=2)
            deferred = route("--format", "smart", expected=2)
            if "Checks deferred" not in deferred:
                raise RuntimeError("Expected a blocked route")
            yield "blocked", (size(full), size(deferred))
        mapping = project / ".ai-pep/context-map.json"
        data = json.loads(mapping.read_text(encoding="utf-8"))
        for name in data["records"]:
            path = "note.md" if profile == "lite" else f"{name}.md"
            (project / path).write_text("Synthetic only\n", encoding="utf-8")
            data["records"][name] = path
        mapping.write_text(json.dumps(data), encoding="utf-8")

    index = route()
    plan = json.loads(index)
    instructions = [project / "AGENTS.md", *(ROOT / name for name in plan["skills"])]
    shared = sum(count(p.read_text(encoding="utf-8")) for p in instructions)
    rows = route("--include-controls")
    yield "json", (size(index), size(rows), shared + size(rows))
    if not json_only:
        refs = route("--format", "compact")
        ready = route("--format", "smart")
        if ready != route("--format", "compact", "--include-controls"):
            raise RuntimeError("Smart output differs from full compact checks on a ready fixture")
        yield "smart", (size(refs), size(ready), shared + size(ready))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tokens", action="store_true", help="Use optional tiktoken with o200k_base")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Fail if the per-case budgets are exceeded")
    mode.add_argument("--json-only", action="store_true", help="Measure a checkout without smart output")
    args = parser.parse_args()
    if args.tokens:
        try:
            import tiktoken
        except ImportError:
            parser.error("Install tiktoken or omit --tokens for UTF-8 bytes")
        encoding = tiktoken.get_encoding("o200k_base")

        def count(text):
            return len(encoding.encode_ordinary(text))
    else:
        def count(text):
            return len(text.encode("utf-8"))

    print("o200k_base tokens" if args.tokens else "UTF-8 bytes")
    print("Ready: references / inline / inline+starter+skills. Blocked: full / deferred.")
    failures = []
    with tempfile.TemporaryDirectory() as folder:
        for i, (task, profile, surfaces, byte_limit, token_limit) in enumerate(CASES):
            name = "/".join([task, profile, *surfaces])
            project = Path(folder).resolve() / f"case-{i}"
            for mode, counts in measure(project, task, profile, surfaces, count, args.json_only):
                print(name, mode, *counts, sep="    ")
                limit = token_limit if args.tokens else byte_limit
                if mode == "blocked":
                    limit = 150 if args.tokens else 600
                if args.check and mode != "json" and counts[-1] > limit:
                    failures.append(f"{name} {mode} used {counts[-1]} (budget {limit})")
    if failures:
        raise SystemExit("\n".join(failures))


if __name__ == "__main__":
    main()
