# AGENTS.md / rules-file adapter

Use this for an agent that reads a project instruction file (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/*.mdc`, `.devin/rules/*.md`) but can't load skills.

1. Copy the skill into the repository, e.g. at `.agents/skills/ai-prompt-master/`.
2. Add this block to the instruction file:

```markdown
## Prompt engineering

When asked to write, improve, review, or adapt a prompt, system prompt, or agent instructions, first read `.agents/skills/ai-prompt-master/SKILL.md` and follow it. Load its `references/` files only when SKILL.md points to them for the current task.
```

This keeps the instruction file small: the agent reads the methodology only when a prompt task comes up, rather than on every request.

For a Cursor rule file, save the block as `.cursor/rules/prompt-engineering.mdc` with this header:

```markdown
---
description: Prompt engineering. Use when writing, improving, reviewing, or adapting prompts or agent instructions.
alwaysApply: false
---
```
