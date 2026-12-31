# Contributing

## Prerequisites

- [Claude Code](https://code.claude.com/docs/en/quickstart)
- [go-task](https://taskfile.dev): `brew install go-task`

## Checks

```bash
task check    # validate the marketplace and each plugin
```

After changing a skill's text or description, run its evals and [compare it against no skill and the old text](./docs/authoring.md#changing-a-skill). The PR carries the comparison and the first- and second-order effects of each change.

## Conventions

- Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, `test:`, `refactor:`, `ci:`).
- Bump `version` in the plugin's `.claude-plugin/plugin.json` whenever you change what the plugin ships. Installed copies update only when the version changes.
- Keep `version` out of `.claude-plugin/marketplace.json`.
