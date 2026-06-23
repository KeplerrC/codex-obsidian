#!/usr/bin/env python3
"""Small deterministic lexical search for Markdown vaults."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def tokens(text: str) -> list[str]:
    return [item.lower() for item in re.findall(r"[\w\u4e00-\u9fff-]+", text) if len(item) > 1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("vault", type=Path)
    parser.add_argument("query")
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()

    root = args.vault.expanduser().resolve()
    query_tokens = tokens(args.query)
    results = []

    for path in root.rglob("*.md"):
        if ".obsidian" in path.parts or ".git" in path.parts or ".raw" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        lower = text.lower()
        title = path.stem.lower()
        score = sum(title.count(token) * 8 + lower.count(token) for token in query_tokens)
        if not score:
            continue
        first = min((lower.find(token) for token in query_tokens if token in lower), default=0)
        start = max(0, first - 120)
        end = min(len(text), first + 360)
        snippet = re.sub(r"\s+", " ", text[start:end]).strip()
        results.append(
            {
                "path": path.relative_to(root).as_posix(),
                "score": score,
                "snippet": snippet,
            }
        )

    results.sort(key=lambda item: (-item["score"], item["path"]))
    print(json.dumps(results[: max(1, args.limit)], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
