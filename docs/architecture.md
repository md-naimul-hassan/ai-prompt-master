# Architecture

## Goals

1. **One source of truth.** All the methodology lives in `skills/ai-prompt-master/`. Every platform consumes it either as-is or through a generated bundle.
2. **Portable by default.** The core uses only the [Agent Skills](https://agentskills.io/specification) features that every platform supports.
3. **Cheap to carry.** An agent always sees just the skill's name and description. It reads `SKILL.md` (about 130 lines) only when the skill triggers, and reads a reference file only when the task needs it.

## Layers

```text
┌──────────────────────────────────────────────────────────┐
│ Core: skills/ai-prompt-master/                           │
│   SKILL.md      what to do (modes, workflow, rules)      │
│   references/   how to do it well (loaded on demand)     │
└──────────────┬───────────────────────────────┬───────────┘
               │ installed as-is               │ generated
┌──────────────▼──────────────┐  ┌─────────────▼────────────┐
│ Native skill platforms      │  │ dist/ai-prompt-master.md  │
│ Claude, Codex, Antigravity, │  │ (bundle for chat apps,    │
│ Gemini CLI, Cursor, Devin,  │  │  APIs, AGENTS.md agents)  │
│ OpenClaw, Hermes            │  └─────────────┬────────────┘
└─────────────────────────────┘                │
                                  ┌────────────▼────────────┐
                                  │ adapters/: thin usage    │
                                  │ notes, no methodology    │
                                  └──────────────────────────┘
```

## What goes where

| Content | Location | Rule |
|---|---|---|
| Workflow, modes, core writing rules, response format | `SKILL.md` | Needed on every invocation |
| Technique details, task skeletons, model specifics, the rubric, sample outputs | `references/*.md` | Needed only for some tasks; each file has one topic and a table of contents |
| Install paths and platform quirks | `docs/` | For humans, not the agent |
| Before/after showcases | `examples/` | For humans; the agent's own examples live in `references/output-examples.md` |
| Platform glue | `adapters/` | Pointers and setup steps only |

## Design decisions

- **No platform-specific frontmatter.** Keys such as `metadata.openclaw`, `when_to_use`, or `allowed-tools` would help one platform and break strict parsers on others (Claude.ai rejects unknown keys). The description alone does the triggering on every platform.
- **No scripts inside the skill.** A prompt-engineering skill needs no code execution. Leaving scripts out keeps the skill safe to install anywhere and free of permission prompts.
- **The bundle is generated, not hand-written.** `scripts/validate.py --bundle` builds `dist/`, and CI fails if it's out of date. That keeps the copy and the core in sync.
- **References are one level deep.** The spec recommends this, and it stops agents from chasing chains of links.
