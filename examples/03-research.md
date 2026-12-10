# Research and analysis

**Target:** a model with web search (deep-research modes, or agents with a browser)
**Mode:** Convert

## Before

```text
research vector databases for me
```

## After (the user answered one question: "What's it for?" → "choosing one for a RAG app, ~5M docs, small team")

```text
I'm choosing a vector database for a production retrieval-augmented generation (RAG) app. The team is small (3 engineers, no dedicated ops), the corpus is about 5 million documents growing 10% a month, and we already run Postgres.

Compare these options: pgvector, Qdrant, Weaviate, Pinecone, and Milvus. Add up to two others if current evidence shows they're strong contenders.

For each one, assess:
- Operational burden for a 3-person team (managed offering? what you'd have to run yourself?)
- Performance at 5–50M vectors: filtered search, hybrid (keyword + vector) search, and index build time
- Cost at our scale, in rough monthly USD for managed and self-hosted, with your assumptions stated
- Maturity: production adoption, release cadence, license

Use sources from the last 18 months. Prefer official docs, reproducible benchmarks, and engineering write-ups over vendor marketing. Where a benchmark comes from a vendor, say so.

Output:
1. A recommendation in 3 sentences, with the main trade-off.
2. A comparison table (options × the criteria above).
3. "When I'd choose differently": the conditions that would change the recommendation.
4. Sources, cited inline as [n], with a list at the end.

If the evidence for a criterion is thin or conflicting, say so in that table cell rather than guessing.
```

## What changed

1. **The decision context** (team size, scale, existing Postgres) turns a generic survey into a recommendation.
2. **Named options plus room for discovery,** so the search is focused without being closed.
3. **Weighted criteria** that match the team's real constraints (ops burden comes first).
4. **A source-quality bar:** recency, primary sources, and vendor benchmarks flagged.
5. **Honest uncertainty** is built into the output format.
6. **Only one question was asked,** because the purpose was the only blocking unknown.
