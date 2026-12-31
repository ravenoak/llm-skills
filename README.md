# llm-skills

Two reasoning skills for Claude Code, shipped as a plugin marketplace.

## Skills

| Skill | Use when |
|---|---|
| [`reasoning-framework`](./plugins/reasoning-framework) | Stress-testing a conclusion: check what would overturn it, then look from a few angles. |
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

No benefit has been measured. On 2026-12-30, with Sonnet under test and Opus as judge:

| Skill and cases | With the skill | Without |
|---|---|---|
| `reasoning-framework` 0.5.0, five quality cases | 49/50 | 50/50 |
| `reasoning-swarm` 0.3.0, one quality case | 5/5 | 5/5 |

Plain Sonnet solved every case in that run, so the cases can catch a regression but cannot show a gain. The one miss with the skill was an answer that would not choose between two options.

The cases are in each plugin's `evals/` folder. Each one runs with and without the plugin:

```bash
task eval SKILL=reasoning-framework
```

## Contributing

`task check` is the gate. See [`CONTRIBUTING.md`](./CONTRIBUTING.md) and [`docs/authoring.md`](./docs/authoring.md).

## License

MIT, see [`LICENSE`](./LICENSE).
