# Contributing

## Prerequisites

- [Claude Code](https://code.claude.com/docs/en/quickstart)
- [go-task](https://taskfile.dev): `brew install go-task`

## Checks

```bash
task check    # validate the marketplace and each plugin
```

After changing a skill's text or description, also run its evals and put the before and after scores in the PR. See [`docs/authoring.md`](./docs/authoring.md).

## Conventions

- Conventional Commits (`feat:`, `fix:`, `chore:`, `docs:`, `test:`, `refactor:`, `ci:`).
- Bump `version` in the plugin's `.claude-plugin/plugin.json` whenever you change what the plugin ships. Installed copies update only when the version changes.
- Keep `version` out of `.claude-plugin/marketplace.json`.
