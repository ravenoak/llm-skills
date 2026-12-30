# Installing

## From the marketplace (recommended)

In a Claude Code session:

```text
/plugin marketplace add ravenoak/llm-skills
/plugin install reasoning-framework@ravenoak-llm-skills
/plugin install reasoning-swarm@ravenoak-llm-skills
```

Each skill is its own plugin with its own version. To update, run these in a shell, once per skill, then start a new session:

```bash
claude plugin marketplace update ravenoak-llm-skills
claude plugin update reasoning-framework@ravenoak-llm-skills
```

To remove: `/plugin uninstall <skill>@ravenoak-llm-skills`, then `/plugin marketplace remove ravenoak-llm-skills`.

## A single `SKILL.md`

To use one skill without the plugin, copy its file into your skills folder:

```bash
mkdir -p ~/.claude/skills/reasoning-framework
curl -L \
  https://raw.githubusercontent.com/ravenoak/llm-skills/main/plugins/reasoning-framework/skills/reasoning-framework/SKILL.md \
  -o ~/.claude/skills/reasoning-framework/SKILL.md
```

Start a new session to load it. To update, download it again. To remove, delete the folder.

Other tools that read `SKILL.md` have their own skills folders. Check their docs. These skills are only tested in Claude Code.
