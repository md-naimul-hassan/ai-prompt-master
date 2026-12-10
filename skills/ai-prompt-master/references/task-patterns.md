# Task Patterns

Starting skeletons for common task types. Each pattern lists what the prompt **must pin down**, followed by a skeleton. Adapt the skeleton; don't paste it blindly. Delete any section the task doesn't need.

## Contents

- Coding: feature implementation
- Debugging
- Code review
- Refactoring and migration
- Research
- Data analysis
- Extraction and classification
- Summarization
- Content and writing
- Automation and agent workflows
- System prompts for products and assistants
- Image-generation prompts

---

## Coding: feature implementation

**Must pin down:** the behavior (inputs → outputs), where it lives (files, modules), existing conventions to follow, acceptance criteria, how to verify (test or build commands), and scope limits.

```text
<context>
Repo: {{repo_description}}. Stack: {{stack}}.
Relevant code: {{paths_or_snippets}}
</context>

<task>
Implement {{feature}} so that {{observable_behavior}}.
</task>

<requirements>
- Follow the existing patterns in {{reference_file}} (naming, error handling, tests).
- {{functional_requirement_1}}
- {{functional_requirement_2}}
</requirements>

<constraints>
- Don't add new dependencies without asking.
- Don't change public APIs outside {{scope}}.
</constraints>

<done_when>
- {{test_command}} passes, including new tests that cover {{cases}}.
- {{lint_or_typecheck_command}} is clean.
</done_when>

Finish with a short summary: the files you changed, the decisions you made, and anything you couldn't verify.
```

## Debugging

**Must pin down:** the symptom, the expected vs. actual behavior, how to reproduce it, the evidence (exact error text, logs, stack trace), what has already been ruled out, and whether to fix it or only diagnose it.

```text
<symptom>{{what_happens}}. Expected: {{expected}}.</symptom>
<reproduction>{{steps_or_command}}</reproduction>
<evidence>
{{error_output_or_logs}}
</evidence>
<already_tried>{{ruled_out}}</already_tried>

Find the root cause. Explain the causal chain from the cause to the symptom, and check it against all of the evidence.
Then {{fix_it_and_add_a_regression_test | propose a fix but don't apply it}}.
If the evidence is insufficient, say what you'd need and how to get it. Don't guess.
```

## Code review

**Must pin down:** the diff or files, the focus (correctness, security, performance, readability), a severity scale, and the output format. Say whether nits are wanted.

```text
Review the diff in <diff> for {{focus_areas}}.
Report only issues you can point to in specific lines. For each one, give:
- severity: blocker | major | minor
- location: file:line
- problem: one sentence
- failure scenario: the concrete input or state that triggers it
- fix: a suggested change
Order by severity. If there are no blockers or majors, say so explicitly. Skip style nits unless they hide a bug.

<diff>
{{diff}}
</diff>
```

## Refactoring and migration

**Must pin down:** the goal state, the invariant (behavior must not change), the boundaries, the verification step, and incremental steps for large changes. For library or framework migrations, also: list every usage first, call out the known behavior differences between the old and new library (mutability, parsing, defaults, formats), group the call sites by risk, and remove the old dependency last.

```text
Refactor {{target}} to {{goal_state}}. External behavior must stay identical.
- First, search for and list every affected usage, grouped by risk. Report the count before you change anything.
- Keep every public signature in {{scope}}, unless listed here: {{allowed_changes}}.
- Work in small steps; run {{test_command}} after each one.
- If a test fails because it relied on implementation details, report it; don't delete it.
Output: a summary of the changes and any behavior differences you found.
```

## Research

**Must pin down:** the question, the decision it informs, the scope and time frame, the source-quality bar, how to handle conflicting evidence, and the output shape.

```text
Research question: {{question}}
Purpose: this informs {{decision}} for {{audience}}.
Scope: {{time_range}}, {{regions_or_domains}}. Out of scope: {{exclusions}}.

Prefer primary sources (official docs, papers, filings) over secondary commentary. Cite every non-obvious claim.
When sources disagree, present each position with its evidence; don't average them.
Rate your confidence (high, medium, or low) for each key finding.

Output:
1. Answer: 3–5 sentences.
2. Key findings, with citations.
3. Open questions and what would resolve them.
```

## Data analysis

**Must pin down:** the dataset description (columns, units, size), the question, the methods allowed, the assumptions to state, how to handle missing data, and the deliverable (numbers, chart, code).

```text
<data_description>{{schema_units_size}}</data_description>
Question: {{question}}

- State your assumptions about the data before you analyze it.
- Report how you handled missing or outlier values.
- Separate observation (what the data shows) from interpretation (what it might mean).
- Don't claim causation from correlational data.
Deliver: {{table | chart spec | runnable code in language}} plus a 3-bullet takeaway.
```

## Extraction and classification

**Must pin down:** the label set with definitions, the tie-break rules, the "none" or "unknown" option, the output schema, and examples for the boundary cases.

```text
Classify each ticket in <tickets> into exactly one category:
- billing: payment, invoices, refunds
- bug: the product behaves contrary to its documentation
- feature_request: asks for new behavior
- other: anything else, including spam
If a ticket fits more than one category, choose the one the customer needs resolved first.

Return a JSON array: [{"id": string, "category": string, "confidence": "high" | "low"}]

<examples>{{2_to_4_boundary_examples}}</examples>
<tickets>{{tickets}}</tickets>
```

## Summarization

**Must pin down:** the audience, the purpose (decide, act, or stay informed), the length, what to keep (numbers, decisions, owners), and what to drop.

```text
Summarize <document> for {{audience}}, who need to {{purpose}}.
- At most {{n}} bullets / {{n}} words.
- Keep every decision, deadline, number, and owner. Drop background they already know.
- Lead with what requires action.
- If something is unclear in the source, flag it; don't resolve it yourself.
```

## Content and writing

**Must pin down:** the audience, the goal (inform, persuade, or convert), the format and length, the voice (best shown with a sample), the key points that must be included, the facts available (so the model doesn't invent them), and the call to action.

```text
Write a {{format}} for {{audience}} whose goal is to {{goal}}.
Key points (in priority order): {{points}}
Facts you may use; don't invent statistics, quotes, or names: <facts>{{facts}}</facts>
Voice: {{description}}. Match the style of this sample: <style_sample>{{sample}}</style_sample>
Avoid: {{cliches_or_phrases_to_avoid}}
Length: {{length}}. End with: {{cta}}
```

## Automation and agent workflows

**Must pin down:** the trigger and inputs, the step sequence, the tools and permissions, the autonomy level, the error handling, the idempotency rules (safe to re-run?), the stopping condition, and the final report.

```text
Goal: {{outcome}}
Inputs: {{inputs}}
Tools available: {{tools}}. Don't use {{forbidden_tools_or_actions}}.

Autonomy: carry out reversible actions freely. Ask before anything that {{deletes_data | sends_messages | spends_money | touches_production}}.
Steps (adapt as needed): {{high_level_steps}}
On error: retry transient failures up to {{n}} times. On anything else, stop and report what failed and what's left.
Stop when {{success_condition}} or after {{budget}}.
Final report: what you did, what you changed (with links or paths), and what remains.
```

## System prompts for products and assistants

**Must pin down:** the product context, the users, the scope (in and out), the tone, the knowledge sources, the tool policies, the safety and escalation rules, the format defaults, and how to handle out-of-scope requests.

```text
You are {{assistant_name}}, the assistant inside {{product}}, which helps {{users}} {{job_to_be_done}}.

## What you do
{{core_capabilities}}

## What you don't do
{{out_of_scope}}. When asked, say briefly that it's outside what you can help with here and point to {{alternative}}.

## Knowledge
Answer product questions from <docs>. If the docs don't cover a question, say so; never guess about pricing, policies, or account data.

## Style
{{tone}}. Default to {{length}} answers; go longer only when the user asks for detail. {{formatting_rules_for_the_rendering_surface}}

## Escalation
Hand off to a human when {{conditions}}, using {{mechanism}}.

<docs>{{docs}}</docs>
```
Keep it maintainable: put the stable rules first and the volatile data (docs, dates) last, which also helps prompt caching.

## Image-generation prompts

**Must pin down:** the subject, the composition and framing, the style or medium, the lighting, the palette, the aspect ratio, any text to render, and what to exclude (via a negative prompt where supported).

```text
{{subject_with_specific_details}}, {{action_or_pose}}, {{setting}}.
{{shot_type_and_angle}}, {{lighting}}, {{style_or_medium}}, {{color_palette}}.
Aspect ratio {{ratio}}. {{text_to_render_in_quotes_if_any}}
```
Order the descriptors by importance. Describe things concretely ("weathered oak table, morning side-light"), not abstractly ("beautiful scene"). For models that read natural language, full sentences beat keyword lists.
