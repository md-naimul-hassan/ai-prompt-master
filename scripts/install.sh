#!/usr/bin/env bash
# Install the ai-prompt-master skill into one or more AI agents.
#
# Usage:
#   scripts/install.sh [--agent NAME]... [--scope user|project] [--project-dir DIR] [--link] [--force] [--dry-run]
#
# Agents: claude, codex, cursor, antigravity, gemini, windsurf, openclaw, hermes, agents (generic .agents/skills), all
# Default: --agent agents --scope user   (~/.agents/skills is read by Codex, Gemini CLI, OpenClaw, Hermes, Windsurf/Devin)

set -euo pipefail

SKILL_NAME="ai-prompt-master"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="$REPO_ROOT/skills/$SKILL_NAME"

agents=()
scope="user"
project_dir="$PWD"
link=0
force=0
dry=0

usage() { sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'; exit "${1:-0}"; }

while [[ $# -gt 0 ]]; do
  case "$1" in
    --agent) agents+=("${2:?--agent needs a value}"); shift 2 ;;
    --scope) scope="${2:?--scope needs a value}"; shift 2 ;;
    --project-dir) project_dir="${2:?--project-dir needs a value}"; shift 2 ;;
    --link) link=1; shift ;;
    --force) force=1; shift ;;
    --dry-run) dry=1; shift ;;
    -h|--help) usage 0 ;;
    *) echo "Unknown option: $1" >&2; usage 1 ;;
  esac
done

[[ ${#agents[@]} -eq 0 ]] && agents=("agents")
[[ "$scope" == "user" || "$scope" == "project" ]] || { echo "--scope must be user or project" >&2; exit 1; }
[[ -f "$SRC/SKILL.md" ]] || { echo "Skill not found at $SRC" >&2; exit 1; }

# Prints the skills directory for an agent and scope (empty = unsupported).
skills_dir() {
  local agent="$1" base
  if [[ "$scope" == "user" ]]; then base="$HOME"; else base="$project_dir"; fi
  case "$agent:$scope" in
    claude:*)            echo "$base/.claude/skills" ;;
    cursor:*)            echo "$base/.cursor/skills" ;;
    codex:*|agents:*)    echo "$base/.agents/skills" ;;
    antigravity:user)    echo "$HOME/.gemini/config/skills" ;;
    antigravity:project) echo "$base/.agents/skills" ;;
    gemini:*)            echo "$base/.gemini/skills" ;;
    windsurf:user)       echo "$HOME/.config/devin/skills" ;;
    windsurf:project)    echo "$base/.devin/skills" ;;
    openclaw:user)       echo "$HOME/.openclaw/skills" ;;
    openclaw:project)    echo "$base/skills" ;;
    hermes:*)            echo "$base/.hermes/skills" ;;
    *) echo "" ;;
  esac
}

expand_all() {
  local out=()
  for a in "${agents[@]}"; do
    if [[ "$a" == "all" ]]; then
      out+=(claude cursor agents antigravity gemini windsurf openclaw hermes)
    else
      out+=("$a")
    fi
  done
  # De-duplicate by target directory so shared paths are written once.
  local seen="" dir
  for a in "${out[@]}"; do
    dir="$(skills_dir "$a")"
    [[ -z "$dir" ]] && { echo "Unknown agent: $a" >&2; exit 1; }
    case "$seen" in *"|$dir|"*) continue ;; esac
    seen="$seen|$dir|"
    echo "$a"
  done
}

run() { if [[ $dry -eq 1 ]]; then echo "  [dry-run] $*"; else "$@"; fi; }

targets="$(expand_all)" || exit 1

status=0
for agent in $targets; do
  dir="$(skills_dir "$agent")"
  dest="$dir/$SKILL_NAME"
  echo "→ $agent ($scope): $dest"
  if [[ -e "$dest" || -L "$dest" ]]; then
    if [[ $force -eq 1 ]]; then
      run rm -rf "$dest"
    else
      echo "  exists; skipping (use --force to replace)"
      status=2
      continue
    fi
  fi
  run mkdir -p "$dir"
  if [[ $link -eq 1 ]]; then
    run ln -s "$SRC" "$dest"
  else
    run cp -R "$SRC" "$dest"
  fi
done

[[ $dry -eq 0 ]] && echo "Done. Restart or reload your agent to pick up the skill."
exit $status
