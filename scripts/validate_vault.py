#!/usr/bin/env python3
"""Validate structure, links, provenance, and maintainability of a vault."""

from __future__ import annotations

import argparse
import json
import re
from datetime import date, datetime
from pathlib import Path


REQUIRED = [
    ".codex-obsidian.json",
    "AGENTS.md",
    ".raw/.manifest.json",
    "wiki/index.md",
    "wiki/log.md",
    "wiki/hot.md",
    "wiki/overview.md",
]
META_NAMES = {"index", "_index", "log", "hot", "overview"}


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    result = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith((" ", "\t", "-")):
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip().strip('"')
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("vault", type=Path)
    args = parser.parse_args()
    root = args.vault.expanduser().resolve()
    errors: list[str] = []
    warnings: list[str] = []
    suggestions: list[str] = []

    for item in REQUIRED:
        if not (root / item).exists():
            errors.append(f"Missing required path: {item}")

    notes = [
        path
        for path in root.rglob("*.md")
        if ".git" not in path.parts and ".obsidian" not in path.parts and ".raw" not in path.parts
    ]
    title_map: dict[str, list[Path]] = {}
    link_counts: dict[Path, int] = {path: 0 for path in notes}
    for path in notes:
        title_map.setdefault(path.stem.casefold(), []).append(path)

    for key, paths in title_map.items():
        if len(paths) > 1:
            warnings.append(
                "Duplicate note title "
                + repr(key)
                + ": "
                + ", ".join(str(path.relative_to(root)) for path in paths)
            )

    wiki_notes = [path for path in notes if "wiki" in path.relative_to(root).parts]
    for path in notes:
        text = path.read_text(encoding="utf-8", errors="replace")
        if len(text.splitlines()) > 300:
            suggestions.append(f"Oversized note (>300 lines): {path.relative_to(root)}")
        for target in re.findall(r"\[\[([^\]|#]+)", text):
            matches = title_map.get(Path(target.strip()).stem.casefold(), [])
            if not matches:
                warnings.append(f"Broken wikilink in {path.relative_to(root)}: [[{target}]]")
            else:
                for match in matches:
                    link_counts[match] += 1

    today = date.today()
    for path in wiki_notes:
        if path.stem in META_NAMES or path.name.startswith("_"):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        meta = parse_frontmatter(text)
        if not meta:
            warnings.append(f"Missing frontmatter: {path.relative_to(root)}")
            continue
        if path.parent.name not in {"sources", "meta"} and "sources:" not in text[:1200]:
            warnings.append(f"Missing provenance field: {path.relative_to(root)}")
        updated = meta.get("updated")
        if updated:
            try:
                age = (today - datetime.strptime(updated[:10], "%Y-%m-%d").date()).days
                if age > 365:
                    suggestions.append(f"Possibly stale ({age} days): {path.relative_to(root)}")
            except ValueError:
                warnings.append(f"Invalid updated date: {path.relative_to(root)}")
        if link_counts.get(path, 0) == 0:
            suggestions.append(f"Orphan note: {path.relative_to(root)}")

    manifest_path = root / ".raw/.manifest.json"
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            for source in manifest.get("sources", {}):
                if not (root / source).is_file():
                    errors.append(f"Manifest source missing: {source}")
        except (json.JSONDecodeError, OSError) as exc:
            errors.append(f"Invalid manifest: {exc}")

    report = {
        "vault": str(root),
        "summary": {
            "notes": len(notes),
            "errors": len(errors),
            "warnings": len(warnings),
            "suggestions": len(suggestions),
        },
        "errors": sorted(set(errors)),
        "warnings": sorted(set(warnings)),
        "suggestions": sorted(set(suggestions)),
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
