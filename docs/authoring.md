# Authoring a skill

A skill is a Claude Code plugin under `plugins/<id>/`:

```
plugins/<id>/
├── .claude-plugin/plugin.json   # name, description, version
├── skills/<id>/SKILL.md         # frontmatter (name, description) and the instructions
└── evals/                       # cases that show whether the skill helps
```

All three are edited by hand. Add an entry for a new plugin to `.claude-plugin/marketplace.json`.

## Writing the skill

- The `description` is what Claude reads to decide whether to load the skill. Say when to use it and when not to, in at most 1024 characters.
- Keep the description the same in `SKILL.md`, `plugin.json` and `marketplace.json`.
- Every line should change what the model does. Put notes for maintainers here, not in the skill.

See the [skills docs](https://code.claude.com/docs/en/skills) and the [Agent Skills spec](https://agentskills.io/specification).

## Lenses in `reasoning-swarm`

A lens earns a place only if it does something the other lenses cannot, runs blind to them without losing value, and fills a gap that recurs in real use. Drop a lens that rarely fires or only restates another.

## Evals

Each case is a folder in `evals/` with a `prompt.md` and one or more files in `graders/`. See [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals).

```bash
task eval SKILL=<id>
task eval SKILL=<id> -- --case false-premise --runs 1    # while writing a case
```

- A case that needs files creates them in a `context.scaffold_script`. `task eval` passes `--scaffold`, which runs that script on your machine, so read scripts you did not write before running them.
- Grade the outcome. A rubric that rewards naming a method will always favor the skill.
- Include a case where the skill should stay out of the way.
- A case that scores full marks without the plugin measures nothing.
- Never paste real conversation text into a case. This repository is public.
