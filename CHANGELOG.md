# Changelog

All notable changes to this project are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/).

## [Unreleased]

## [1.1.0] - 2026-12-10

### Changed
- The core skill now centers on a Senior Prompt Engineer role: it turns rough, informal, or mixed Bangla/English ideas into prompts, and it never carries out the task itself.
- A 4-step process (understand → clarify only if needed → write → explain) replaces the internal 9-step listing.
- A 9-section prompt structure: Role, Context, Task, Requirements & Constraints, Input, Steps, Output Format, Examples, Quality Check.
- A fixed response format: Refined Prompt, Why this works, Assumptions made, Optional tweaks.
- New "short" and "advanced" length modifiers; `[PASTE X HERE]` placeholders for one-off prompts; required coding-prompt details.
- Output examples rewritten to the new format, plus a mixed-language example.

## [1.0.0] - 2026-12-10

### Added
- `ai-prompt-master` skill (Agent Skills format): 6 modes, 9-step workflow, writing rules, ambiguity handling, response format.
- References: techniques catalog, task patterns, model/agent adapters, quality checklist, output examples.
- Multi-agent installer (`scripts/install.sh`) and validator (`scripts/validate.py`).
- Single-file bundle for chat apps and APIs (`dist/ai-prompt-master.md`) with adapters.
- Installation and compatibility docs for Claude Code, Codex, Antigravity, Gemini CLI, Cursor, Windsurf/Devin, OpenClaw, and Hermes Agent.
- Six before/after examples.
