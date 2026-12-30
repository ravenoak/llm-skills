# llm-skills

Two reasoning skills for Claude Code, shipped as a plugin marketplace.

## Skills

| Skill | Use when |
|---|---|
| [`reasoning-framework`](./plugins/reasoning-framework) | Stress-testing a conclusion or claim in one pass, with lenses that feed each other. |
| [`reasoning-swarm`](./plugins/reasoning-swarm) | A decision where you want independent takes from parallel agents, then one synthesis. |

Each plugin's version is in its `.claude-plugin/plugin.json`.

## Install

In a Claude Code session:

```text
/plugin marketplace add ravenoak/llm-skills
/plugin install reasoning-framework@ravenoak-llm-skills
```

Other ways, and how to update or remove, are in [`docs/installing.md`](./docs/installing.md).

## Do they work?

That is measured with the eval cases in each plugin's `evals/` folder. Each case runs with and without the plugin:

```bash
task eval SKILL=reasoning-framework
```

## Contributing

`task check` is the gate. See [`CONTRIBUTING.md`](./CONTRIBUTING.md) and [`docs/authoring.md`](./docs/authoring.md).

## License

MIT, see [`LICENSE`](./LICENSE).
