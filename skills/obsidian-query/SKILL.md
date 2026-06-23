---
name: obsidian-query
description: Search and answer questions from an Obsidian second-brain Vault with traceable wikilink citations. Use for vault-grounded questions, synthesis across notes, finding prior decisions, comparing sources, or filing a durable answer back into the wiki.
---

# Obsidian Query

Answer from the Vault, and state clearly when the Vault lacks evidence.

## Retrieval ladder

1. Read `wiki/hot.md`.
2. Read `wiki/index.md` or the narrowest relevant sub-index.
3. Run:

   ```bash
   python3 <plugin-root>/scripts/search_vault.py "<vault>" "<query>" --limit 8
   ```

4. Read the three to five most relevant pages.
5. Follow links one level deeper only when they can materially change the answer.

## Answer

- Cite Vault pages as `[[Page Name]]`.
- Separate facts, interpretations, contradictions, and missing evidence.
- Do not fill Vault-specific gaps from model memory.
- Browse externally only when the user requests current information or agrees to
  fill a documented gap.

## Persistence

For a reusable synthesis, offer to save it under `wiki/questions/`. If the user
already asked to save or document it, write it without asking again, then update
the index, log, and hot cache. Do not file trivial lookups.
