# Vault schema

## Core layout

```text
vault/
├── .codex-obsidian.json
├── .raw/                    immutable source material
│   └── .manifest.json       ingestion hashes and generated-page records
├── inbox/                   unprocessed captures
├── daily/                   user-authored daily notes
├── wiki/
│   ├── index.md             catalog and navigation
│   ├── log.md               append-only operation history
│   ├── hot.md               recent context, no more than 500 words
│   ├── overview.md          current high-level synthesis
│   ├── sources/             one note per ingested source
│   ├── entities/            people, organizations, products, projects
│   ├── concepts/            ideas, methods, recurring patterns
│   ├── questions/           durable answers and investigations
│   └── meta/                audits and system notes
└── _templates/
```

## Note requirements

Generated knowledge notes should include:

```yaml
---
type: concept
title: "Example"
status: developing
created: 2026-06-22
updated: 2026-06-22
tags: [example]
sources:
  - "[[Source note]]"
---
```

Use unique filenames and `[[wikilinks]]`. Prefer readable titles over opaque IDs.

## Boundaries

- `.raw/`: source of record; the agent reads but does not rewrite.
- `wiki/`: agent-maintained synthesis; the user may edit at any time.
- `daily/`: user-owned by default; read only when relevant and never bulk rewrite.
- `inbox/`: staging area; move or copy content only with the user's permission.
