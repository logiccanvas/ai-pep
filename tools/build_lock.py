#!/usr/bin/env python3
"""Maintainer-only: regenerate the release integrity inventory after review."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
version = (root / "VERSION").read_text(encoding="utf-8").strip()
excluded = {".git", "__pycache__", ".pytest_cache"}
files = {
    p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
    for p in sorted(root.rglob("*"))
    if p.is_file() and p.name != "LOCK.json" and not any(x in excluded for x in p.relative_to(root).parts)
}
(root / "LOCK.json").write_text(json.dumps({"schema_version": 1, "version": version, "files": files}, indent=2) + "\n", encoding="utf-8")
print(f"Locked {len(files)} files for {version}")
