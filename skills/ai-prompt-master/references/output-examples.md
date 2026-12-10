# Output Examples by Mode

These show the expected response shape and depth for each mode. They illustrate the pattern; don't copy their content.

---

## Create

**User:** Write a prompt that gets an AI to generate unit tests for my Python functions.

**Response:**

````markdown
```text
You are writing pytest unit tests for the Python code in <code>.

<code>
{{python_source}}
</code>

Goals:
- Cover the normal behavior, boundary values, and error paths for every public function.
- Each test checks one behavior, and its name says which: test_<function>_<scenario>.
- Use pytest fixtures and parametrize instead of repeated setup.
- Mock only external I/O (network, filesystem, time). Don't mock the code under test.

Before writing the tests, list each function's behaviors and edge cases in <test_plan>.
Then output a single runnable test module in one ```python block.
If the behavior of something is ambiguous from the code, write the test for the most likely behavior and mark it with a `# ASSUMPTION:` comment.
```

**Assumptions:** pytest as the framework; the functions are pure or lightly I/O-bound.
**Variables:** `{{python_source}}`: the module or functions to test.
**Why it works:**
- The test plan step forces the model to enumerate edge cases before writing code.
- The mocking rule prevents tests that pass without testing anything.
- The ASSUMPTION marker surfaces ambiguity instead of hiding it.
````

---

## Improve

**User:** Improve this: "You are a helpful assistant. Summarize this article and make it really good and not too long. Don't use complicated words."

**Response:**

````markdown
```text
Summarize the article in <article> for a general reader who has 30 seconds.

- Open with a sentence on the article's main claim or finding.
- Follow with 3 bullets on the most important supporting points, keeping any key numbers.
- Use plain, everyday words. If a technical term is unavoidable, define it in a few words.
- Total length: under 100 words.
- Don't add opinions or facts that aren't in the article.

<article>
{{article_text}}
</article>
```

**What changed (most impact first):**
1. "Really good" became criteria: the main claim first, the key points, the numbers kept.
2. "Not too long" became a measurable limit (under 100 words).
3. "Don't use complicated words" became a positive instruction, with a fallback for technical terms.
4. Added an audience, which drives every other choice.
5. Delimited the article, and added a no-fabrication rule.
6. Dropped "helpful assistant"; it didn't change the output.
````

---

## Review

**User:** What's wrong with my prompt? *(pastes a 60-line customer-support system prompt)*

**Response:**

````markdown
**High**
1. Lines 12 and 41 conflict: "always offer a refund" vs. "never offer refunds without manager approval". State which wins (probably the second one) and when.
2. There's no instruction for questions the knowledge base doesn't cover, so the bot will guess at policy. Add: "If <docs> doesn't answer it, say so and offer to escalate."

**Medium**
3. Seven lines in capitals ("NEVER", "MUST") will make the bot rigid and over-apologetic. Keep emphasis for the one legal-compliance rule.
4. There's no output-length default, so chat replies will run long on mobile. Add "2–4 sentences unless the user asks for detail."

**Low**
5. The persona paragraph (lines 1–9) is 150 words of brand adjectives. Cut it to one sentence of tone plus one example reply.

Want me to apply these and return the revised prompt?
````

---

## Convert

**User:** i need something that watches our github issues and tells the team about important ones

**Response:**

````markdown
```text
Goal: every weekday at 09:00, triage GitHub issues opened or updated in the last 24 hours in {{repo}}, and post a digest of the important ones to {{channel}}.

An issue is important if any of these holds:
- It's labeled `bug` and mentions data loss, a security problem, an outage, or a crash.
- It has 5 or more 👍 reactions or comments from 3 or more distinct users.
- It's from a customer on the {{vip_list}}.

For each important issue, write one line: [#number](link): an 8–15 word summary, then why it's important (the rule it matched).
If nothing is important, post "No important issues today" and the count of issues reviewed.

Read-only: don't label, comment on, close, or assign issues.
If the GitHub API fails, post a single error notice to {{channel}} and stop.
```

**Assumptions:** a daily digest rather than real-time alerts; importance rules are inferred from typical team needs, so adjust them to yours; the agent only reads issues.
**Variables:** `{{repo}}`, `{{channel}}`, `{{vip_list}}`
**Optional:** Tell me which agent will run this (e.g. OpenClaw, Hermes, or a GitHub Action calling an LLM) and I'll adapt the tool and scheduling instructions.
````

---

## Adapt

**User:** Adapt my GPT-4o extraction prompt (which says "Let's think step by step" and lists 10 reasoning steps) to a reasoning model.

**Response:**

````markdown
```text
<revised prompt with the step list replaced by the goal, the success criteria, and a JSON schema>
```

**Changes for a reasoning model:**
1. Removed "think step by step" and the 10-step procedure. The model reasons internally, and scripted steps tend to hurt quality.
2. Replaced them with success criteria: every field filled or `null`, dates in ISO-8601, amounts as numbers.
3. Moved the format into a JSON schema for structured-output mode.
4. Cut the examples from 4 to 1 (try zero-shot first; add back if accuracy drops).
````
