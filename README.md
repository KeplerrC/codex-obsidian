# Codex Obsidian

A Codex-native, source-grounded Obsidian second brain.

## Design

- `.raw/` is immutable source material.
- `wiki/` is the maintained knowledge layer.
- Every durable claim links to a source note.
- `wiki/hot.md` restores lightweight recent context.
- `wiki/index.md` is the navigation layer; search is a fallback, not memory.
- Git is recommended, but this plugin never commits automatically.
- Filesystem access is the default transport. MCP is optional.

## Included skills

- `obsidian-second-brain`: initialize and coordinate the vault.
- `obsidian-ingest`: convert sources into linked, cited knowledge.
- `obsidian-query`: answer from the vault and optionally file durable answers.
- `obsidian-audit`: detect broken links, weak provenance, stale notes, and orphans.

## Quick start

Open the intended Obsidian Vault as the Codex workspace, then ask:

> Use $obsidian-second-brain to initialize this vault for my research and writing.

The initializer is also available directly:

```bash
python3 scripts/init_vault.py /path/to/vault \
  --name "My Second Brain" \
  --purpose "Research, projects, decisions, and writing"
```

Validate an initialized vault:

```bash
python3 scripts/validate_vault.py /path/to/vault
```

## Installation for local development

Validate the plugin first:

```bash
python3 /path/to/plugin-creator/scripts/validate_plugin.py .
```

Then expose this folder through a Codex marketplace or copy it into your local
plugin directory. Start a new Codex thread after installation.

## Safety

Review third-party source files before ingestion. Do not place secrets in the
vault unless the vault's storage, synchronization, backups, and Git remotes are
appropriate for that data.
