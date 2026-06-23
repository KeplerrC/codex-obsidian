---
name: obsidian-second-brain
description: Initialize, structure, or maintain a local Obsidian Vault as a source-grounded AI second brain. Use for Obsidian vault setup, LLM Wiki workflows, knowledge-base architecture, inbox processing plans, hot-cache maintenance, and routing work to ingest, query, or audit skills.
---

# Obsidian Second Brain

Treat the Vault as a durable knowledge system, not a chat transcript.

## Start

1. Locate the Vault root. Prefer the current workspace when it contains
   `.obsidian/`, `.codex-obsidian.json`, or `wiki/`.
2. Read `AGENTS.md`, `.codex-obsidian.json`, and `wiki/hot.md` when present.
3. If the Vault is uninitialized, run:

   ```bash
   python3 <plugin-root>/scripts/init_vault.py "<vault>" \
     --name "<name>" --purpose "<one-sentence purpose>"
   ```

   Find `<plugin-root>` from this skill's path.
4. Never overwrite an existing non-empty file during initialization.

## Route work

- New source or inbox material: use `$obsidian-ingest`.
- Questions grounded in the Vault: use `$obsidian-query`.
- Health checks and cleanup: use `$obsidian-audit`.

## Operating rules

- Keep `.raw/` immutable except `.raw/.manifest.json`.
- Keep generated pages in `wiki/`.
- Add source links for durable factual claims.
- Search before creating a page with the same subject.
- Make surgical edits; preserve the user's prose and manual annotations.
- Update `wiki/index.md`, `wiki/log.md`, and `wiki/hot.md` after meaningful writes.
- Do not delete notes, rewrite journals, initialize Git, stage files, or commit
  unless the user explicitly requests it.
- Use filesystem operations by default. Add Obsidian MCP only when UI commands,
  active-note state, or remote Vault access materially helps.

Read [vault-schema.md](references/vault-schema.md) when creating or reorganizing
the Vault. Read [safety.md](references/safety.md) before bulk changes.
