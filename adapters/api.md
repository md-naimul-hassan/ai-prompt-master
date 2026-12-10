# API use

To build a prompt-optimizer feature into your own app, send the bundle as the system prompt and the user's draft as the user message. This works with any chat-completions-style API.

```python
from pathlib import Path

SYSTEM = Path("dist/ai-prompt-master.md").read_text(encoding="utf-8")

messages = [
    {"role": "system", "content": SYSTEM},
    {"role": "user", "content": "Improve this prompt for a reasoning model:\n<prompt>\n...\n</prompt>"},
]
# Pass `messages` to your provider's SDK. Some SDKs take the system prompt as a separate parameter.
```

Tips:

- The bundle is stable, so put it first and enable your provider's prompt caching to cut cost.
- If your platform supports native Agent Skills (for example, Claude's Skills API), upload `skills/ai-prompt-master` instead. The model then loads the reference files only when they're needed.
- To get just the prompt with no commentary, add to the user message: "Return only the final prompt."
