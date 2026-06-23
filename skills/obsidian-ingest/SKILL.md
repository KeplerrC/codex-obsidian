---
name: obsidian-ingest
description: Ingest local files, URLs, transcripts, PDFs, images, or inbox notes into a source-grounded Obsidian wiki. Use when the user asks to process, file, summarize, connect, or add material to an Obsidian second brain while preserving raw sources and provenance.
---

# Obsidian Ingest

Compile sources into maintained knowledge instead of creating isolated summaries.

## Workflow

1. Read the Vault's `AGENTS.md`, marker file, hot cache, and index.
2. Resolve the source:
   - Existing `.raw/` file: read it without modification.
   - File outside `.raw/`: copy it into an appropriate `.raw/` subfolder only
     when the user authorized ingestion.
   - URL: browse the current page, preserve its URL and retrieval date, and save
     a Markdown capture under `.raw/web/`.
   - Image/PDF: use the relevant image or PDF capability to extract content,
     while preserving the original file.
3. Run `scripts/update_manifest.py check` before processing. Skip unchanged
   sources unless the user requested re-ingestion.
4. Search `wiki/index.md` and existing filenames before creating pages.
5. Create or update:
   - one `wiki/sources/` note,
   - only the entities and concepts that will remain useful,
   - relevant indexes and overview sections.
6. Cite the source note from every generated page. Distinguish source claims,
   agent synthesis, and unresolved uncertainty.
7. Record the operation with `scripts/update_manifest.py record`.
8. Add a newest-first entry to `wiki/log.md`.
9. Rewrite `wiki/hot.md` as a factual context cache under 500 words.
10. Run `scripts/validate_vault.py` and report warnings.

## Editorial rules

- Prefer updating an existing concept page over creating near-duplicates.
- Do not atomize every noun into a note.
- Preserve disagreements; use a `> [!warning] Contradiction` callout.
- Keep quotations short and clearly attributed.
- Never present a summary as if it were the original source.
- For batches larger than ten sources, process a representative first batch and
  inspect the resulting structure before continuing.

Read the shared schema at
`../obsidian-second-brain/references/vault-schema.md` when uncertain.
