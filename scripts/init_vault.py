#!/usr/bin/env python3
"""Initialize a conservative Codex Obsidian vault without overwriting user files."""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path


DIRS = [
    ".raw",
    ".raw/web",
    ".raw/files",
    "inbox",
    "daily",
    "wiki",
    "wiki/sources",
    "wiki/entities",
    "wiki/concepts",
    "wiki/questions",
    "wiki/meta",
    "_templates",
]


def write_new(path: Path, content: str, created: list[str], skipped: list[str]) -> None:
    if path.exists():
        skipped.append(str(path))
        return
    path.write_text(content, encoding="utf-8")
    created.append(str(path))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("vault", type=Path)
    parser.add_argument("--name", default="My Second Brain")
    parser.add_argument("--purpose", default="A source-grounded personal knowledge base")
    args = parser.parse_args()

    root = args.vault.expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    created: list[str] = []
    skipped: list[str] = []
    today = date.today().isoformat()

    for directory in DIRS:
        path = root / directory
        if not path.exists():
            path.mkdir(parents=True)
            created.append(str(path))

    marker = {
        "schema_version": 1,
        "name": args.name,
        "purpose": args.purpose,
        "created": today,
        "raw_policy": "immutable",
        "auto_commit": False,
    }
    write_new(
        root / ".codex-obsidian.json",
        json.dumps(marker, ensure_ascii=False, indent=2) + "\n",
        created,
        skipped,
    )
    write_new(
        root / ".raw/.manifest.json",
        '{\n  "schema_version": 1,\n  "sources": {}\n}\n',
        created,
        skipped,
    )
    write_new(
        root / "AGENTS.md",
        f"""# {args.name}: Codex Obsidian Vault

Purpose: {args.purpose}

## Boundaries

- `.raw/` contains immutable source material. Never modify source files.
- `wiki/` contains maintained synthesis and may be edited cautiously.
- `daily/` is user-authored. Never bulk rewrite it.
- `inbox/` is unprocessed capture. Do not delete after ingestion without approval.

## Required workflow

1. Read `wiki/hot.md`, then `wiki/index.md`.
2. Search before creating a page.
3. Link durable factual claims to a note under `wiki/sources/`.
4. Update `wiki/index.md`, `wiki/log.md`, and `wiki/hot.md` after meaningful writes.
5. Preserve contradictions and uncertainty.
6. Never delete, force-overwrite, stage, commit, push, or change remotes without
   explicit user instruction.

## Skills

- `$obsidian-ingest` for new material.
- `$obsidian-query` for grounded questions.
- `$obsidian-audit` for health checks and cleanup.
""",
        created,
        skipped,
    )
    write_new(
        root / "wiki/index.md",
        f"""---
type: meta
title: "Wiki Index"
updated: {today}
---

# Wiki Index

## Sources

## Entities

## Concepts

## Questions
""",
        created,
        skipped,
    )
    write_new(
        root / "wiki/log.md",
        f"""---
type: meta
title: "Operation Log"
updated: {today}
---

# Operation Log

Newest entries go first.
""",
        created,
        skipped,
    )
    write_new(
        root / "wiki/hot.md",
        f"""---
type: meta
title: "Hot Context"
updated: {today}
---

# Recent Context

## Last Updated

{today}. Vault initialized.

## Key Recent Facts

- Purpose: {args.purpose}

## Recent Changes

- Created the source-grounded Vault structure.

## Active Threads

- No active research thread yet.
""",
        created,
        skipped,
    )
    write_new(
        root / "wiki/overview.md",
        f"""---
type: overview
title: "{args.name}"
status: developing
created: {today}
updated: {today}
sources: []
---

# {args.name}

{args.purpose}

This overview should evolve as sources are ingested.
""",
        created,
        skipped,
    )

    print(json.dumps({"vault": str(root), "created": created, "skipped": skipped}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
