# Output Examples by Mode

These show the expected shape and depth of a response. They illustrate the pattern; don't copy their content.

---

## Create (plain-text idea)

**User:** need a prompt so AI writes unit tests for my python functions

**Response:**

````markdown
**Refined Prompt**
```text
### Role
You are a senior Python engineer who writes thorough, maintainable pytest suites.

### Task
Write pytest unit tests for the Python code below.

### Requirements & Constraints
- Cover the normal behavior, boundary values, and error paths of every public function.
- One behavior per test. Name each test test_<function>_<scenario>.
- Use pytest fixtures and @pytest.mark.parametrize instead of repeated setup.
- Mock only external I/O (network, filesystem, time), never the code under test.
- If a function's intended behavior is ambiguous, test the most likely behavior and mark the test with a `# ASSUMPTION:` comment.

### Input
"""
[PASTE YOUR PYTHON CODE HERE]
"""

### Output Format
1. A test plan: a bullet list of the behaviors and edge cases for each function.
2. One complete, runnable test module in a single ```python code block.

### Quality Check
Before answering, confirm that every public function has at least one edge-case test and one error-path test, and that the module runs with `pytest` and no extra setup.
```

**Why this works**
- The test plan makes the AI list the edge cases before it writes any code.
- The mocking rule prevents tests that pass without testing anything.
- `# ASSUMPTION:` markers bring ambiguity to the surface instead of hiding it.

**Assumptions made**
- pytest, Python 3.10+; the functions are pure or only lightly I/O-bound.

**Optional tweaks**
- Short version: drop the test plan and the Quality Check, and keep the Requirements.
````

---

## Create (mixed Bangla/English input)

**User:** amar bakery shop er jonno facebook post likhar ekta prompt lagbe, weekly offer announce korbo, tone friendly hobe

**Response:**

````markdown
**Refined Prompt**
```text
### Role
You are a social media copywriter for small local food businesses.

### Context
[SHOP NAME] is a neighborhood bakery in [CITY]. Its followers are local families and office workers who buy fresh bread and cakes. Each week the shop announces a special offer on Facebook.

### Task
Write a Facebook post announcing this week's offer.

### Input
- Offer: [OFFER DETAILS, e.g. "20% off all chocolate cakes"]
- Valid: [DATES]
- How to order: [IN-STORE / PHONE NUMBER / DELIVERY APP]

### Requirements & Constraints
- Tone: warm, friendly, and conversational, like a neighbor talking.
- Language: [ENGLISH / BANGLA / MIXED BANGLA-ENGLISH], whichever the shop's followers use.
- 60–100 words. Lead with the offer in the first line.
- 2–4 relevant emojis and up to 3 hashtags at the end.
- Use only the details given in Input. Don't invent prices or dates.

### Output Format
Three post variants, labeled A, B, and C, each with a different opening hook.
```

**Why this works**
- Offer details are placeholders, so the AI can't invent prices or dates.
- Putting the offer in the first line matters, because most people only see the start of a post in their feed.
- Three variants let you pick one or A/B test without rewriting the prompt.

**Assumptions made**
- The post language is a placeholder, since your followers may prefer Bangla or English.

**Optional tweaks**
- Add an image description, so the AI also suggests a photo to post with it.
````

*(Note: the explanations may follow the user's language. The prompt stays in English unless the user asks otherwise.)*

---

## Improve (input is already a prompt)

**User:** Improve this: "You are a helpful assistant. Summarize this article and make it really good and not too long. Don't use complicated words."

**Response:**

````markdown
**Refined Prompt**
```text
Summarize the article below for a general reader who has 30 seconds.

### Requirements
- First sentence: the article's main claim or finding.
- Then 3 bullets on the most important supporting points, keeping any key numbers.
- Use plain, everyday words. If a technical term is unavoidable, explain it in a few words.
- Under 100 words in total.
- Use only what's in the article. Don't add opinions or outside facts.

### Article
"""
[PASTE ARTICLE HERE]
"""
```

**Why this works**
- "Really good" became checkable criteria: the main claim first, the key points, the numbers kept.
- "Not too long" became a measurable limit of under 100 words.
- "Don't use complicated words" is now a positive instruction, with a fallback for technical terms.
- The article is delimited, and "helpful assistant" is gone because it didn't change the output.
````

---

## Review

**User:** What's wrong with my prompt? *(pastes a 60-line customer-support system prompt)*

**Response:**

````markdown
**High**
1. Lines 12 and 41 conflict: "always offer a refund" vs. "never offer refunds without manager approval". State which one wins and when.
2. There's no instruction for questions the docs don't cover, so the bot will guess at policy. Add: "If the docs don't answer it, say so and offer to escalate."

**Medium**
3. Seven ALL-CAPS rules will make the bot rigid. Keep emphasis only for the one legal-compliance rule.
4. There's no default length. Add "2–4 sentences unless the user asks for detail."

**Low**
5. The persona paragraph is 150 words of brand adjectives. Cut it to one sentence of tone plus one example reply.

Want me to apply these fixes and return the refined prompt?
````

---

## Adapt

**User:** Adapt my GPT-4o extraction prompt (which says "Let's think step by step" and lists 10 reasoning steps) for a reasoning model.

**Response:**

````markdown
**Refined Prompt**
```text
<the revised prompt: the step list is replaced by the goal, success criteria, and a JSON schema>
```

**Why this works**
- I removed "think step by step" and the 10-step script. Reasoning models think internally, and scripted steps often make them worse.
- Success criteria replace the steps: every field is filled or `null`, dates are in ISO-8601, and amounts are numbers.
- The format is now a JSON schema, for use with structured-output mode.

**Optional tweaks**
- Add back one example if accuracy drops; start zero-shot.
````
