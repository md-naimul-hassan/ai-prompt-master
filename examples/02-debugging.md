# Debugging

**Target:** any model or coding agent
**Mode:** Improve

## Before

```text
My React app is slow, can you fix it? Here's the component: [300 lines pasted]
```

## After

```text
<symptom>
On the /orders page, typing in the search box lags about 500 ms per keystroke once the order list has more than 1,000 rows. With under 100 rows it feels instant.
</symptom>

<environment>React 18, Vite, Chrome 131. The profiler shows OrdersTable re-rendering on every keystroke.</environment>

<code>
{{OrdersPage.tsx and OrdersTable.tsx}}
</code>

<already_tried>Wrapping OrdersTable in React.memo. No change.</already_tried>

Find the root cause of the per-keystroke lag. Explain why React.memo didn't help, pointing to the specific props or state that cause the re-render.

Then propose the minimal fix, as a diff. If more than one fix is reasonable (e.g. memoizing props vs. deferring the filter vs. virtualizing the list), compare them in at most 3 bullets and recommend one.

Don't restructure unrelated parts of the component.
```

## What changed

1. **The symptom is measurable** ("500 ms per keystroke above 1,000 rows") instead of "slow". The threshold itself is a clue.
2. **Already tried:** this stops the model from suggesting `React.memo` again, and asking *why* it failed points toward the real cause (unstable props).
3. **Diagnose before fixing,** and give the fix as a diff, so the result is easy to review.
4. **Options are bounded:** a short comparison and a recommendation, not an essay.
5. **Scope fence:** no unrequested rewrites.
