# ai-prompt-master

**A universal prompt-engineering skill for AI agents.** It teaches Claude, Codex, Gemini, Cursor, Antigravity, OpenClaw, Hermes, and any other agent that supports [Agent Skills](https://agentskills.io) how to write, improve, review, and adapt prompts the way an expert prompt engineer would.

[![Validate](https://github.com/md-naimul-hassan/ai-prompt-master/actions/workflows/validate.yml/badge.svg)](https://github.com/md-naimul-hassan/ai-prompt-master/actions/workflows/validate.yml)
[![Agent Skills spec](https://img.shields.io/badge/Agent%20Skills-spec%20compliant-blue)](https://agentskills.io/specification)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

```text
You:   improve this prompt: "write a blog post about kubernetes, make it good"
Agent: (uses ai-prompt-master) → a structured prompt with audience, scope, facts policy,
       output format, and length, plus the assumptions it made and why each change helps
```

---

## Why

Most "prompt templates" are a fill-in-the-blanks form. This skill is a **methodology** an agent follows:

- **It writes the prompt, not the answer.** Describe a task in rough, informal words (mixed Bangla/English is fine) and you get a production-ready prompt for it. The skill never carries out the task itself.
- **It understands intent first.** It works out the goal, the audience, the target model, and what "done" means.
- **It asks only when blocked.** Missing details are sorted into *blocking* (ask, at most 3 questions, each with a default) and *defaultable* (assume, then list the assumption). Clear requests get a prompt right away.
- **It picks techniques deliberately.** Few-shot, reasoning scaffolds, grounding, prompt chaining, structured outputs, and agent controls are used only when they change the result.
- **It adapts to the target.** Claude, GPT and reasoning models, Gemini, open-weight models, coding agents, and autonomous agents each get the right adjustments.
- **It validates before delivering.** Every prompt is checked against a rubric and an anti-pattern catalog: contradictions, vague criteria, missing output contracts, unbounded agents.
- **It preserves your intent.** It never silently changes your goal, scope, or hard constraints.

## Features

| | |
|---|---|
| **6 modes** | Create · Improve · Review · Convert (vague idea → spec) · Adapt (port between models) · Design (system prompts and templates) |
| **4-step process** | Understand → clarify only if needed (at most 3 questions) → write (strategy, structure, output format, validate) → explain briefly |
| **9-section prompt structure** | Role · Context · Task · Requirements & Constraints · Input · Steps · Output Format · Examples · Quality Check, using only the sections that are relevant |
| **Length modifiers** | Say "short" for a compact prompt or "advanced" for a detailed one with examples |
| **15 techniques** | Each with when to use it, a pattern, and pitfalls ([techniques.md](skills/ai-prompt-master/references/techniques.md)) |
| **12 task patterns** | Coding, debugging, code review, refactoring, research, analysis, extraction, summarization, writing, automation, system prompts, image generation ([task-patterns.md](skills/ai-prompt-master/references/task-patterns.md)) |
| **Model and agent adapters** | Claude, OpenAI, Gemini, open-weight models, 6 coding agents, autonomous agents ([model-adapters.md](skills/ai-prompt-master/references/model-adapters.md)) |
| **Quality gate** | A Must/Should rubric, a self-test, a conflict scan, and 15 anti-patterns with fixes ([quality-checklist.md](skills/ai-prompt-master/references/quality-checklist.md)) |
| **Lightweight** | `SKILL.md` is about 170 lines; the references load only when needed (progressive disclosure). No scripts, no tools, no network. |

## Supported platforms

| Platform | Support | Install path (user-wide) |
|---|---|---|
| Claude Code | Native skill | `~/.claude/skills/` |
| Claude.ai / Desktop / API | Native skill (upload) | Settings → Capabilities → Skills |
| OpenAI Codex | Native skill | `~/.agents/skills/` |
| Google Antigravity | Native skill | `~/.gemini/config/skills/` |
| Gemini CLI | Native skill | `~/.gemini/skills/` |
| Cursor | Native skill | `~/.cursor/skills/` |
| Windsurf / Devin Local | Native skill | `~/.config/devin/skills/` |
| OpenClaw | Native skill | `~/.openclaw/skills/` |
| Hermes Agent | Native skill | `~/.hermes/skills/` |
| ChatGPT, Gemini app, Claude Projects | [Single-file bundle](adapters/chat-apps.md) | Custom GPT, Gem, or Project knowledge |
| Any `AGENTS.md` agent | [Pointer adapter](adapters/agents-md.md) | `.agents/skills/` + `AGENTS.md` |
| Your own app (API) | [System prompt](adapters/api.md) | `dist/ai-prompt-master.md` |

See [docs/compatibility.md](docs/compatibility.md) for the full matrix and the sources it was checked against.

## Installation

**Script (macOS, Linux, WSL):**

```bash
git clone https://github.com/md-naimul-hassan/ai-prompt-master.git
cd ai-prompt-master
./scripts/install.sh --agent all          # or: --agent claude --agent codex ...
```

**Manual:** copy `skills/ai-prompt-master/` into your agent's skills folder:

```bash
cp -R skills/ai-prompt-master ~/.claude/skills/      # Claude Code
cp -R skills/ai-prompt-master ~/.agents/skills/      # Codex, Gemini CLI, OpenClaw, Hermes, Windsurf/Devin
```

**Native installers:**

```bash
gemini skills install https://github.com/md-naimul-hassan/ai-prompt-master.git --path skills/ai-prompt-master
npx skills add md-naimul-hassan/ai-prompt-master      # third-party cross-agent installer
```

The full guide, covering project scope, Windows, symlinks, updates, and checking that it works, is in [docs/installation.md](docs/installation.md).

## Usage

The skill triggers automatically on prompt-related requests. You can also invoke it by name (`/ai-prompt-master` in Claude Code, `$ai-prompt-master` in Codex).

```text
Write a system prompt for a support bot for our SaaS; it must never guess pricing.
Improve this prompt: <paste>
What's wrong with this prompt? <paste>
Turn these meeting notes into a task brief for Claude Code.
Adapt this GPT-4o prompt for a reasoning model.
Make a reusable prompt template for summarizing sales calls, with variables.
amar bakery shop er facebook post er jonno ekta prompt lagbe, short

```

A typical response:

````markdown
**Refined Prompt**
```text
<the complete prompt in a single code block, ready to copy>
```
**Why this works**: 2–4 bullets on the key improvements
**Assumptions made**: only if any were made, including the placeholders you need to fill in
**Optional tweaks**: 1–3 variations (shorter, stricter format), only if useful
````

## Before and after

**Vague request → coding-agent brief** ([full example](examples/01-coding-feature.md))

```text
Before: add rate limiting to the api
```

```text
After (excerpt):
<task>Add per-client rate limiting to all routes under /api so that one client can't degrade the service for others.</task>
<requirements>
- Limit: {{requests_per_minute}} requests per minute per API key (the x-api-key header), falling back to the client IP.
- Store the counters in Redis, so the limit holds across multiple server instances.
- Over the limit: 429 + {"error": "rate_limited", "retryAfterSeconds": n} + a Retry-After header.
</requirements>
<constraints>If Redis is unreachable, fail open and log a warning. Rate limiting must never take the API down.</constraints>
<done_when>tests/rateLimit.test.ts covers under/at/over the limit, the exemption, and Redis down; `npm test` and `npm run lint` pass.</done_when>
```

**Shouty system prompt → reliable assistant** ([full example](examples/06-system-prompt.md))

```text
Before: You are a helpful customer support bot. ALWAYS be polite. NEVER say anything wrong.
```

```text
After (excerpt):
## Accuracy
Answer from <docs>. If the docs don't cover a question, say "I'm not sure. The docs don't cover this" and suggest
opening a ticket. Never guess at prices, limits, or policies; quote them from the docs.
## What you don't do
You have no access to user accounts. Never claim you checked, changed, or fixed anything.
```

More examples cover [debugging](examples/02-debugging.md), [research](examples/03-research.md), [content writing](examples/04-content-writing.md), and an [autonomous email agent](examples/05-agent-automation.md). All of them are in [examples/](examples/README.md).

## Repository structure

```text
ai-prompt-master/
├── skills/ai-prompt-master/        ← the skill (this is what you install)
│   ├── SKILL.md                    core workflow, modes, rules, response format
│   └── references/                 loaded on demand
│       ├── techniques.md
│       ├── task-patterns.md
│       ├── model-adapters.md
│       ├── quality-checklist.md
│       └── output-examples.md
├── adapters/                       for surfaces without native skill support
├── dist/ai-prompt-master.md        generated single-file bundle (don't edit)
├── docs/                           installation, compatibility, architecture
├── examples/                       before/after transformations
├── scripts/
│   ├── install.sh                  multi-agent installer
│   └── validate.py                 spec, link, bundle, and secret checks
└── .github/                        CI and issue/PR templates
```

The design rationale is in [docs/architecture.md](docs/architecture.md).

## Contributing

Contributions are welcome: new task patterns, model adapters, examples, platform install fixes. Read [CONTRIBUTING.md](CONTRIBUTING.md), then run:

```bash
python3 scripts/validate.py --bundle
```

## License

[MIT](LICENSE)
