# Installation

`ai-prompt-master` is a standard [Agent Skills](https://agentskills.io/specification) folder: `skills/ai-prompt-master/` (a `SKILL.md` plus `references/`). To install it, put that folder where your agent looks for skills.

- [Quick install (script)](#quick-install-script)
- [Manual install by platform](#manual-install-by-platform)
- [Native installers](#native-installers)
- [Chat apps and agents without skill support](#chat-apps-and-agents-without-skill-support)
- [Verify it works](#verify-it-works)
- [Update and uninstall](#update-and-uninstall)

## Quick install (script)

macOS, Linux, and WSL:

```bash
git clone https://github.com/md-naimul-hassan/ai-prompt-master.git
cd ai-prompt-master
./scripts/install.sh --agent all            # every supported agent, user-wide
```

Common variations:

```bash
./scripts/install.sh --agent claude --agent cursor           # only these agents
./scripts/install.sh --agent agents                          # ~/.agents/skills (read by Codex, Gemini CLI, OpenClaw, Hermes, Windsurf/Devin)
./scripts/install.sh --agent claude --scope project --project-dir ~/code/my-app   # one repo only
./scripts/install.sh --agent all --link                      # symlink, so `git pull` updates every agent
./scripts/install.sh --agent all --dry-run                   # show what would happen
```

By default the script never overwrites an existing install; pass `--force` to replace one.

## Manual install by platform

Copy (or symlink) `skills/ai-prompt-master` into the directory shown for your platform. Project paths are relative to your repository root.

| Platform | User-wide (all projects) | Project only |
|---|---|---|
| **Claude Code** | `~/.claude/skills/` | `.claude/skills/` |
| **OpenAI Codex** | `~/.agents/skills/` | `.agents/skills/` |
| **Google Antigravity** | `~/.gemini/config/skills/` | `.agents/skills/` |
| **Gemini CLI** | `~/.gemini/skills/` or `~/.agents/skills/` | `.gemini/skills/` or `.agents/skills/` |
| **Cursor** | `~/.cursor/skills/` | `.cursor/skills/` |
| **Windsurf / Devin Local** | `~/.config/devin/skills/` (also reads `~/.agents/skills/`) | `.devin/skills/` (also `.agents/skills/`, legacy `.windsurf/skills/`) |
| **OpenClaw** | `~/.openclaw/skills/` | `<workspace>/skills/` or `.agents/skills/` |
| **Hermes Agent** | `~/.hermes/skills/` | `.hermes/skills/` or `.agents/skills/` |
| **Claude.ai / Claude Desktop** | Upload a zip of the folder under *Settings → Capabilities → Skills* | n/a |

Example (macOS/Linux):

```bash
mkdir -p ~/.claude/skills
cp -R skills/ai-prompt-master ~/.claude/skills/
```

Example (Windows PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force .\skills\ai-prompt-master "$HOME\.claude\skills\"
```

> **Tip:** many agents read `.agents/skills/`. To share one project install across agents, put the skill in `.agents/skills/` and commit it. Your teammates get it automatically.

Claude.ai zip:

```bash
cd skills && zip -r ../ai-prompt-master.zip ai-prompt-master && cd ..
```

## Native installers

Some platforms can install straight from GitHub:

```bash
# Gemini CLI
gemini skills install https://github.com/md-naimul-hassan/ai-prompt-master.git --path skills/ai-prompt-master

# OpenClaw (from a local clone)
openclaw skills install ./skills/ai-prompt-master            # add --global for ~/.openclaw/skills

# Cross-agent installer by Vercel Labs (third-party; detects installed agents)
npx skills add md-naimul-hassan/ai-prompt-master
```

Antigravity loads skills from plugins (`agy plugin install https://github.com/<owner>/<repo>`), so for a standalone skill, use the manual copy above. Hermes's `hermes skills install <url>` fetches one `SKILL.md` without the `references/` folder, so copy the whole folder into `~/.hermes/skills/` instead.

## Chat apps and agents without skill support

For ChatGPT (Custom GPTs and Projects), Gemini Gems, Claude Projects, or any agent that only accepts one instruction file, use the generated single-file bundle:

- **[`dist/ai-prompt-master.md`](../dist/ai-prompt-master.md)**: the whole skill, references included, in one file.

Details for each surface are in [adapters/](../adapters/README.md).

## Verify it works

1. Restart your agent, or run its reload command (`/skills reload` in Gemini CLI and Antigravity CLI).
2. Check that the skill is listed: `/skills` in Claude Code, Gemini CLI, and Hermes; `gemini skills list`; `openclaw skills list`.
3. Try a prompt that should trigger it:

   > Improve this prompt: "write a blog post about kubernetes, make it good"

   You should get a fenced, structured prompt, under **Refined Prompt**, followed by **Why this works** and **Assumptions made**. You can also call it by name, e.g. `/ai-prompt-master` in Claude Code or `$ai-prompt-master` in Codex.

## Update and uninstall

- **Update:** `git pull`. Symlinked installs (`--link`) update immediately; copied installs need `./scripts/install.sh --agent <name> --force`.
- **Uninstall:** delete the `ai-prompt-master` folder from the skills directory (see the table above).
