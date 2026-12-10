# Adapters

Use adapters only where the native skill folder can't be installed. Each one is a thin pointer to the same core. None of them duplicates the methodology.

| Surface | Use |
|---|---|
| Agents with `SKILL.md` support | No adapter. Install [`skills/ai-prompt-master`](../skills/ai-prompt-master/SKILL.md) ([guide](../docs/installation.md)) |
| Chat apps (ChatGPT, Gemini app, Claude Projects, Custom GPTs, Gems) | [chat-apps.md](chat-apps.md) + [`dist/ai-prompt-master.md`](../dist/ai-prompt-master.md) |
| Agents that read only `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or rules files | [agents-md.md](agents-md.md) |
| Direct API use (your own app or agent) | [api.md](api.md) |

The bundle in `dist/` is generated from the skill by `python3 scripts/validate.py --bundle`, and CI fails if it's out of date. Edit the files in `skills/`, never the bundle.
