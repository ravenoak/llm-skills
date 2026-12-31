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

No benefit over using no skill has been measured. On 2026-12-30, with Sonnet under test, 12 answers a row on four tasks:

| | Planted points mentioned | Wrong claims and broken steps | Cost a run |
|---|---|---|---|
| No skill | 95.8% | 7 | $0.152 |
| `reasoning-framework` 0.4.0 | 99.2% | 9 | $0.183 |
| `reasoning-framework` 0.5.0 | 96.2% | 14 | $0.181 |

By the rule fixed beforehand, 0.4.0 shows no clear difference from no skill. The 0.5.0 row was run later, and its 14 was one task short of the line for doing harm. A rerun of no skill and the final 0.5.0 text together gave 5 defects each, so that gap did not hold. The measure is that noisy. `reasoning-swarm` was not compared. Method and limits are in [`bank/README.md`](./bank/README.md).

The cases are in each plugin's `evals/` folder. Each one runs with and without the plugin:

```bash
task eval SKILL=reasoning-framework
```

## Contributing

`task check` is the gate. See [`CONTRIBUTING.md`](./CONTRIBUTING.md) and [`docs/authoring.md`](./docs/authoring.md).

## License

MIT, see [`LICENSE`](./LICENSE).
