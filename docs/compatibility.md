# Compatibility

## Design

The skill follows the open **[Agent Skills specification](https://agentskills.io/specification)**, the `SKILL.md` format that most major coding agents and autonomous agents have adopted. To stay portable, it uses only these features:

- Frontmatter: `name`, `description`, `license`, `compatibility`, and `metadata` (string values only). These are the spec's standard fields, and they're also the only fields Claude.ai uploads accept.
- No `allowed-tools`, hooks, scripts, or platform-specific keys. The skill is pure instructions, so it never asks for tool permissions.
- `SKILL.md` stays well under the spec's 500-line guideline. Detail lives in `references/`, one level deep, and is loaded only when needed (progressive disclosure).
- Relative links only. No `{baseDir}`-style placeholders.

## Support matrix

| Platform | Native `SKILL.md` | Auto-trigger by description | Manual invoke | Notes |
|---|---|---|---|---|
| Claude Code | ✅ | ✅ | `/ai-prompt-master` | Unknown frontmatter keys are ignored |
| Claude.ai / Desktop / API | ✅ (upload) | ✅ | n/a | Strict frontmatter allow-list; this skill complies |
| OpenAI Codex | ✅ | ✅ | `$ai-prompt-master` | Reads `.agents/skills` from cwd up to the repo root |
| Google Antigravity | ✅ | ✅ | ✅ | Legacy `.agent/skills` is still read |
| Gemini CLI | ✅ | ✅ | ✅ | `gemini skills install` supports `--path` |
| Cursor | ✅ | ✅ | ✅ | `.cursor/skills` |
| Windsurf / Devin Local | ✅ | ✅ | ✅ | Name and description are shown by default; the body is loaded on demand |
| OpenClaw | ✅ | ✅ | ✅ | `metadata.openclaw` gating not needed (no binaries or env required) |
| Hermes Agent | ✅ | ✅ | `/ai-prompt-master` | Project skills load after `hermes skills trust` |
| ChatGPT / Gemini app / other chat UIs | ❌ | n/a | n/a | Use [`dist/ai-prompt-master.md`](../dist/ai-prompt-master.md) as instructions or knowledge |
| Any agent that reads `AGENTS.md` only | ❌ | partial | n/a | See [adapters/agents-md.md](../adapters/agents-md.md) |

## Sources

Checked against official documentation in December 2026:

- Agent Skills spec: https://agentskills.io/specification
- Claude Code: https://code.claude.com/docs/en/skills
- OpenAI Codex: https://developers.openai.com/codex/skills
- Google Antigravity: https://antigravity.google/docs/skills
- Gemini CLI: https://geminicli.com/docs/cli/skills/
- Cursor: https://cursor.com/docs/skills (the page redirected during the December 2026 check, so the Cursor paths are confirmed from secondary sources only; reports welcome)
- Windsurf / Devin Local: https://docs.devin.ai/desktop/cascade/skills
- OpenClaw: https://docs.openclaw.ai/tools/skills
- Hermes Agent: https://hermes-agent.nousresearch.com/docs/user-guide/features/skills

Platforms change their paths over time. If a path in [installation.md](installation.md) stops working, check the source above and [open an issue](../CONTRIBUTING.md#reporting-platform-changes).
