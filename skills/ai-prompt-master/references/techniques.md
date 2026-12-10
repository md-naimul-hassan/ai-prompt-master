# Prompting Techniques Catalog

Each entry says when to use the technique, gives a minimal pattern, and lists the pitfalls. Combine techniques sparingly; every one you add costs tokens and attention.

## Contents

1. Context and motivation
2. Role assignment
3. Delimiters and structured inputs
4. Few-shot examples
5. Think-then-answer (explicit reasoning)
6. Reasoning-model prompting
7. Decomposition and prompt chaining
8. Structured output contracts
9. Grounding and citations
10. Self-review and verification
11. Plan-then-execute
12. Tool-use and agent loops
13. Prefill and output priming
14. Meta-prompting
15. Constraint framing

---

## 1. Context and motivation

**Use:** almost always. It's the cheapest big win.
**Pattern:** "This summary is for on-call engineers reading on a phone at 3 a.m., so lead with the action and keep it to five lines."
**Why:** when the model knows the purpose behind a rule, it handles cases the rule never mentioned.
**Pitfall:** backstory that doesn't change the output is noise. Keep context that changes a decision.

## 2. Role assignment

**Use:** when a domain lens changes vocabulary, priorities, or depth (security reviewer, pediatric nurse, tax accountant).
**Pattern:** "You are a staff backend engineer reviewing a pull request for correctness and operational risk."
**Pitfall:** superlatives ("world's best") add nothing. A role is no substitute for actual requirements. Avoid roles that imply credentials the output can't back up.

## 3. Delimiters and structured inputs

**Use:** whenever the prompt mixes instructions with data (documents, code, user text, logs).
**Pattern:**
```text
<contract>
{{contract_text}}
</contract>

List every termination clause in <contract> with its section number.
```
**Why:** it prevents the model from treating data as instructions (including injected text), and lets you refer to inputs by name.
**Pitfall:** inconsistent tag names. Use one name per input and use it every time. XML tags work across all major models; markdown headings or fences are fine for short inputs.

## 4. Few-shot examples

**Use:** unusual formats, subtle classification boundaries, a specific tone, and cases where telling the model is harder than showing it.
**Pattern:** 2–5 examples wrapped in `<example>` tags that cover the typical case, an edge case, and a negative case.
**Pitfalls:**
- The model copies surface features (length, wording, topic). Vary them on purpose.
- If all the examples share one label, the outputs will skew toward that label.
- Say explicitly that the examples illustrate the pattern and aren't templates to copy.
- With reasoning models, try zero-shot first; add examples only if quality falls short.

## 5. Think-then-answer (explicit reasoning)

**Use:** with non-reasoning models on multi-step logic, math, diagnosis, or trade-offs.
**Pattern:** "First reason through the problem inside `<thinking>` tags. Then give only the final answer inside `<answer>` tags."
**Pitfalls:** it adds latency and cost, and it's useless for simple lookups or rewrites. If the user only sees the final output, tell the model to separate the reasoning from it so you can strip the reasoning.

## 6. Reasoning-model prompting

**Use:** with models that reason internally (extended or adaptive thinking modes, o-series and GPT-5-style reasoning, Gemini thinking models).
**Pattern:** state the goal, the constraints, and the success criteria. Leave out step-by-step instructions. "Find the root cause. A correct answer explains every symptom in the logs and proposes a fix that doesn't require downtime."
**Pitfalls:** prescriptive "think step by step" scripts can make results worse. Over-specified procedures stop the model from exploring. Tune the reasoning effort or budget setting when the platform exposes one, rather than adding words.

## 7. Decomposition and prompt chaining

**Use:** a task with distinct stages (research → outline → draft → edit), or one where a single prompt keeps dropping requirements.
**Pattern:** one prompt per stage. Pass the output of each stage into the next inside tags. Each stage has its own output contract.
**Why:** you can inspect, test, and retry each stage on its own.
**Pitfall:** information gets lost between stages. Pass along everything the next stage needs, including the original goal.

## 8. Structured output contracts

**Use:** when the output is parsed by code or fed to another prompt, or the user needs a fixed layout.
**Pattern:**
```text
Return only valid JSON matching this schema, with no prose before or after it:
{"severity": "low" | "medium" | "high", "summary": string (≤ 200 chars), "files": string[]}
If the input contains no issue, return {"severity": "low", "summary": "No issue found", "files": []}.
```
**Pitfalls:** if you don't define the empty or failure case, the model invents one. Prefer the platform's native structured-output or JSON-schema mode when one exists. A prompt can describe a format, but only the native mode guarantees it.

## 9. Grounding and citations

**Use:** questions about provided documents, research, and anything where hallucination is costly.
**Pattern:** "Answer only from the documents in `<sources>`. First extract the relevant quotes into `<quotes>`, then answer, citing [doc-id] after each claim. If the sources don't contain the answer, say 'Not found in the provided sources.'"
**Pitfall:** without an explicit way out ("say you don't know"), the model fills gaps with plausible guesses.

## 10. Self-review and verification

**Use:** for high-stakes or checklist-heavy outputs.
**Pattern:** "Before you answer, check the draft against these criteria: (1) every requirement in `<spec>` is addressed, (2) no claim is missing a citation, (3) the length is under 300 words. Fix any failures, then output only the final version."
**Pitfall:** vague criteria ("make sure it's good") do nothing. Make each criterion checkable. For code, "run the tests" beats "double-check your code".

## 11. Plan-then-execute

**Use:** for agentic or long tasks where a wrong direction is expensive.
**Pattern:** "First write a short plan: the steps, the files to touch, and the risks. Then carry it out. If you learn something that invalidates the plan, update it before you continue."
**Pitfall:** don't require user approval of the plan unless the user actually wants a checkpoint. Otherwise it stalls autonomous runs.

## 12. Tool-use and agent loops

**Use:** for any agent with tools: coding agents, browser or computer use, MCP servers, API-calling agents.
**Specify:**
- When to use each tool and when not to (e.g. "search the codebase before you assume an API exists").
- The autonomy level: act freely, act then report, or ask first. Say which actions need confirmation (destructive, external, or costly ones).
- When to stop: the success condition, the budget (steps, time, cost), and the "I'm blocked" condition.
- How to handle errors: retry policy, and when to escalate to the user.
- The reporting format at the end.
**Pitfall:** agents that are told to be "thorough" without a stopping condition keep going far past the point of usefulness.

## 13. Prefill and output priming

**Use:** platforms that let you seed the start of the assistant's response (some APIs) or end the prompt with the start of the output.
**Pattern:** end with `{"` to force JSON, or `## Summary\n` to lock in a format.
**Pitfall:** not every platform or model supports it; some newer APIs drop it. Prefer native structured output where it exists.

## 14. Meta-prompting

**Use:** when the user wants a prompt generator, or you need many variants.
**Pattern:** a prompt whose output is another prompt. Give it a template and quality criteria for the prompts it generates.
**Pitfall:** generated prompts inherit any vagueness in the meta-prompt. Test the generated prompts, not just the generator.

## 15. Constraint framing

**Use:** whenever constraints exist.
**Principles:**
- Positive over negative: "write in flowing paragraphs" beats "don't use bullet points".
- Explain the reason for any constraint that looks arbitrary.
- Rank constraints if they can conflict: "Accuracy over brevity: exceed the word limit rather than drop a required fact."
- Hard limits need a number: words, items, characters, or seconds.
