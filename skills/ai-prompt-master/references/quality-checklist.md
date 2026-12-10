# Quality Checklist

Run this before delivering any prompt. Every **Must** item has to pass. Fix the **Should** items unless the user's constraints prevent it.

## Validation rubric

### Must

- [ ] **Prompt only:** you wrote a prompt for the task and didn't carry out the task yourself.
- [ ] **Intent preserved:** the goal, audience, and hard constraints match what the user asked for. No silent scope changes, and no requirements the user didn't imply.
- [ ] **Objective is unambiguous:** a capable stranger reading only the prompt would know what to produce and when it's done.
- [ ] **Output is defined:** format, length or size, structure, and the failure or empty case.
- [ ] **No contradictions:** no two instructions can collide without a stated priority.
- [ ] **Inputs are delimited:** data, documents, and code are clearly separated from instructions.
- [ ] **No invented facts:** every project-specific detail came from the user or is a marked `{{placeholder}}`.
- [ ] **Fits the target:** the structure, reasoning approach, and placement suit the target model or agent.

### Should

- [ ] **Context explains why** for any constraint that looks arbitrary.
- [ ] **Instructions are mostly positive** (what to do), with prohibitions only where they're needed.
- [ ] **No vague words:** "good", "nice", "some", and "detailed" are replaced by measurable criteria ("under 200 words", not "brief").
- [ ] **Examples are diverse** and labeled as illustrative, if there are any.
- [ ] **Edge cases are handled:** missing input, out of scope, or uncertainty ("say so" rather than guess).
- [ ] **Agents have their controls:** autonomy, stop conditions, a verification step, and a final report.
- [ ] **Lean:** no filler, no duplicated rules, no techniques that don't change the output.
- [ ] **Placeholders are clear:** `[PASTE X HERE]` for one-off fill-ins and `{{snake_case}}` for reusable templates, each listed in Assumptions.

## Quick self-test

Read the prompt as the target model would, with no access to this conversation:

1. Could I start working immediately, or would I need to ask something?
2. If I followed the instructions literally, would the result be what the user wants?
3. What is the most likely wrong output? Does the prompt prevent it?

If question 3 has an easy answer, fix the prompt. Finally, re-read the prompt once, word by word, for garbled lines, stray placeholders, and leftover drafting notes.

## Anti-pattern catalog

| Anti-pattern | Example | Fix |
|---|---|---|
| Vague quality words | "Write a good, detailed summary" | Define good: the audience, the length, what to include |
| Missing context | "Fix the bug" | Add the symptom, the reproduction steps, the expected behavior |
| Instruction soup | 40 bullets at equal weight | Group into sections; rank the priorities; cut duplicates |
| Shouting | "NEVER EVER do X!!! CRITICAL!!!" | State the rule once, calmly, with the reason |
| Negative-only steering | "Don't be verbose, don't use jargon" | "Use plain language, 3–5 sentences" |
| Hidden conflict | "Be comprehensive" + "max 50 words" | State which wins, or adjust one |
| Data/instruction mixing | Pasted email inline with the instructions | Wrap it in `<email>` tags; refer to it by name |
| Example overfitting | Three examples of the same length and topic | Vary them; label them as illustrative |
| Format left implicit | "Give me the results" (output parsed by code) | Schema + empty case + "no extra prose" |
| Over-scripted reasoning | 12-step procedure for a reasoning model | Goal + success criteria + constraints |
| Unbounded agent | "Be thorough and keep going until perfect" | Success condition, budget, stop-and-report rule |
| Flattery roles | "You are the world's greatest expert" | A concrete role and vantage point, or none |
| Fabrication invitation | "Include statistics to support the claims" (no data given) | Provide the facts, or "use only the provided facts" |
| Kitchen-sink techniques | Role + CoT + few-shot + self-critique on a one-line rewrite | Use only what changes the output |
| Ambiguous pronouns or references | "Update it to match the other one" | Name the file, the section, or the variable |

## Conflict scan

List every constraint, then check each pair:

- Length vs. completeness
- Tone vs. audience (casual vs. formal)
- Scope vs. depth
- Speed or brevity vs. verification steps
- Autonomy vs. confirmation requirements

Resolve each pair with an explicit priority in the prompt, or flag it to the user.
