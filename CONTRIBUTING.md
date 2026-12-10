# Contributing

Thanks for helping make prompt engineering better across every agent.

## Ground rules

1. **Keep the core lean.** `SKILL.md` holds only what's needed on every invocation. Put detail in `references/`.
2. **Stay platform-neutral.** Use only the standard [Agent Skills](https://agentskills.io/specification) frontmatter fields (`name`, `description`, `license`, `compatibility`, `metadata`). Platform-specific advice goes in `references/model-adapters.md` or `docs/`.
3. **No duplication.** Each piece of guidance lives in one place; link to it from elsewhere. Never edit `dist/` by hand.
4. **Practical over theoretical.** Every technique or rule needs a "when to use it" and a concrete pattern or example.
5. **No secrets or personal data,** in examples or anywhere else. Use `{{placeholders}}` and fictional companies.

## Development

```bash
git clone https://github.com/md-naimul-hassan/ai-prompt-master.git
cd ai-prompt-master
./scripts/install.sh --agent claude --link     # test your changes live in your agent
python3 scripts/validate.py --bundle           # regenerate the bundle and run all checks
```

`validate.py` needs only the Python 3.9+ standard library. It checks:

- `SKILL.md` frontmatter against the Agent Skills spec (name format, lengths, allowed keys)
- That `SKILL.md` stays under 500 lines and that every reference file is linked from it
- Relative links in all Markdown files
- That `dist/` is up to date
- Common secret patterns (API keys, tokens, private keys)

CI runs the same script on every push and pull request.

## What to contribute

- **Task patterns:** new task types for `references/task-patterns.md` (must-pin-down list plus a skeleton).
- **Model and agent adapters:** verified guidance for a model family or agent. Link to the official source in your PR.
- **Techniques:** only ones with a clear "when to use" that the catalog doesn't already cover.
- **Examples:** see below.
- **Platform install fixes:** see below.

### Adding an example

Create `examples/NN-short-name.md` with these sections: **Target**, **Mode**, **Before**, **After**, **What changed** (a numbered list, most impactful first). Use realistic inputs. Add a row to `examples/README.md`.

### Reporting platform changes

Agents change their skill paths and formats often. If an install path or behavior is wrong, open an issue with:

- The platform and its version
- The link to the official doc that shows the change
- The path or behavior you observed

When fixing one, update `docs/installation.md`, `docs/compatibility.md`, and `scripts/install.sh` together.

## Pull requests

- Keep each PR focused on one topic.
- Run `python3 scripts/validate.py --bundle` and commit the regenerated `dist/` file.
- If you change agent behavior (`SKILL.md` or `references/`), include one before/after transcript in the PR description showing the effect.
- Use [Conventional Commits](https://www.conventionalcommits.org/) for messages (`feat:`, `fix:`, `docs:`, `chore:`).
- Add a line to `CHANGELOG.md` under *Unreleased*.

## Code of conduct

Be respectful and constructive. Critique ideas, not people.
