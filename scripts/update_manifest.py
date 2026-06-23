#!/usr/bin/env python3
"""Check and record immutable source ingestion in .raw/.manifest.json."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_manifest(path: Path) -> dict:
    if not path.exists():
        return {"schema_version": 1, "sources": {}}
    data = json.loads(path.read_text(encoding="utf-8"))
    data.setdefault("schema_version", 1)
    data.setdefault("sources", {})
    return data


def relative_source(root: Path, source: Path) -> str:
    source = source.resolve()
    raw = (root / ".raw").resolve()
    if raw not in source.parents:
        raise SystemExit("Source must be stored under .raw/")
    try:
        return source.relative_to(root).as_posix()
    except ValueError as exc:
        raise SystemExit(f"Source must be inside the vault: {exc}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["check", "record"])
    parser.add_argument("vault", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("--created", nargs="*", default=[])
    parser.add_argument("--updated", nargs="*", default=[])
    args = parser.parse_args()

    root = args.vault.expanduser().resolve()
    source = args.source.expanduser()
    if not source.is_absolute():
        source = root / source
    if not source.is_file():
        raise SystemExit(f"Source not found: {source}")

    key = relative_source(root, source)
    manifest_path = root / ".raw/.manifest.json"
    manifest = load_manifest(manifest_path)
    sha = digest(source)
    old = manifest["sources"].get(key)

    if args.action == "check":
        unchanged = bool(old and old.get("sha256") == sha)
        print(json.dumps({"source": key, "sha256": sha, "unchanged": unchanged}, indent=2))
        return 0 if unchanged else 10

    manifest["sources"][key] = {
        "sha256": sha,
        "ingested_at": datetime.now(timezone.utc).isoformat(),
        "pages_created": args.created,
        "pages_updated": args.updated,
    }
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(manifest["sources"][key], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
