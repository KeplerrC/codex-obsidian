---
name: obsidian-audit
description: Audit and safely improve an Obsidian second-brain Vault. Use for vault health checks, broken wikilinks, orphan notes, duplicate topics, missing provenance, stale claims, oversized notes, index drift, or cautious cleanup planning.
---

# Obsidian Audit

Diagnose before changing anything.

## Audit

1. Run:

   ```bash
   python3 <plugin-root>/scripts/validate_vault.py "<vault>"
   ```

2. Inspect:
   - broken and ambiguous wikilinks,
   - generated notes without source links,
   - orphaned pages,
   - duplicate or near-duplicate subjects,
   - notes over 300 lines,
   - stale `updated` dates,
   - index entries pointing nowhere,
   - files present in the manifest but missing on disk.
3. Classify findings:
   - error: structural corruption or missing required data,
   - warning: likely maintenance problem,
   - suggestion: optional improvement.
4. Write a dated report under `wiki/meta/` only if the user requests a persisted
   report or asks to fix the Vault.

## Repairs

- Make the smallest safe edits.
- Never delete or mass-move notes without explicit approval.
- Never merge two notes solely because their titles look similar.
- Preserve both sides of contradictions and their source history.
- Re-run validation after repairs.
