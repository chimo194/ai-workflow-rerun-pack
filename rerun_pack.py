#!/usr/bin/env python3
"""Verify and replay a portable, recorded AI workflow run pack."""
from __future__ import annotations
import argparse
import hashlib
import json
import sys
from pathlib import Path

FORMAT = "ai-workflow-rerun-pack/v1"

class PackError(Exception):
    pass

def load_pack(root: Path) -> dict:
    manifest_path = root / "run.json"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise PackError(f"cannot read run.json: {exc}") from exc
    if manifest.get("format") != FORMAT:
        raise PackError(f"unsupported format: {manifest.get('format')!r}")
    files = manifest.get("files")
    if not isinstance(files, dict) or not files:
        raise PackError("files must be a non-empty path-to-sha256 object")
    for rel, expected in files.items():
        path = Path(rel)
        if path.is_absolute() or ".." in path.parts or rel == "run.json":
            raise PackError(f"unsafe or reserved file path: {rel!r}")
        target = root / path
        try:
            actual = hashlib.sha256(target.read_bytes()).hexdigest()
        except OSError as exc:
            raise PackError(f"missing/unreadable {rel}: {exc}") from exc
        if actual != expected:
            raise PackError(f"SHA-256 mismatch for {rel}: expected {expected}, got {actual}")
    for required in ("workflow.json", "input.txt", "prompt.txt", "response.txt"):
        if required not in files:
            raise PackError(f"required file not covered by hashes: {required}")
    return manifest

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("verify", "replay"))
    parser.add_argument("pack", type=Path, help="directory containing run.json")
    args = parser.parse_args(argv)
    try:
        manifest = load_pack(args.pack)
        if args.command == "verify":
            print(f"OK: {manifest['run_id']} ({len(manifest['files'])} hashed files)")
            print("Verified integrity only; this does not call a model or prove output correctness.")
            return 0
        print((args.pack / "response.txt").read_text(encoding="utf-8"), end="")
        return 0
    except (PackError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
