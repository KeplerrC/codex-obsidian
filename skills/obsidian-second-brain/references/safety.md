# Safety and change control

## Before bulk writes

1. Inspect `git status` when the Vault is a Git repository.
2. Preserve unrelated user changes.
3. Summarize the intended folders and estimated number of touched files.
4. Prefer a small first batch.

## Writes

- Never mutate original source files.
- Never silently replace a disputed claim. Preserve both claims and add a
  contradiction note with dates and sources.
- Never generate source links that do not exist.
- Do not copy API keys, passwords, private tokens, or hidden configuration into
  wiki notes.
- Keep automatic actions reversible and local.

## Destructive actions

Require explicit user approval before deleting, mass-moving, force-overwriting,
or changing synchronization and Git configuration.

## Git

Recommend Git for version history. Do not initialize, stage, commit, push, or
change remotes unless the user asks.
