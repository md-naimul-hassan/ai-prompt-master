# Coding agent: feature request

**Target:** a coding agent (Claude Code, Codex, Cursor, Antigravity)
**Mode:** Convert

## Before

```text
add rate limiting to the api
```

## After

```text
<context>
This is an Express + TypeScript API (src/server.ts, routes in src/routes/). Redis is already a dependency (src/lib/redis.ts).
</context>

<task>
Add per-client rate limiting to all routes under /api so that one client can't degrade the service for others.
</task>

<requirements>
- Limit: {{requests_per_minute}} requests per minute per API key (the `x-api-key` header), falling back to the client IP when there's no key.
- Store the counters in Redis, so the limit holds across multiple server instances.
- When a client is over the limit, respond 429 with a JSON body {"error": "rate_limited", "retryAfterSeconds": number} and a Retry-After header.
- Add the standard RateLimit-Limit / RateLimit-Remaining headers to every /api response.
- Exempt GET /api/health.
- Make the limit configurable with the RATE_LIMIT_PER_MINUTE env var, defaulting to {{requests_per_minute}}.
</requirements>

<constraints>
- Follow the middleware pattern in src/middleware/auth.ts.
- Prefer an existing, maintained library if one fits. If you add a dependency, explain why in your summary.
- If Redis is unreachable, fail open (allow the request) and log a warning. Rate limiting must never take the API down.
</constraints>

<done_when>
- New tests in tests/rateLimit.test.ts cover: under the limit, at the limit, over the limit (429 + headers), the health-check exemption, and the Redis-down fail-open path.
- `npm test` and `npm run lint` pass.
</done_when>

Finish with a summary of the files you changed, the design choices you made, and anything you couldn't verify.
```

## What changed

1. **Concrete behavior:** the limit key, the storage, the response shape, and the headers. These are the decisions the agent would otherwise guess at.
2. **The *why* behind fail-open:** availability matters more than strict limiting, so the agent gets that trade-off right.
3. **Pointers instead of pasted code:** the agent reads `auth.ts` itself and copies the project's conventions.
4. **Verifiable "done":** named test cases and the commands to run.
5. **Placeholder for the one real unknown** (`{{requests_per_minute}}`) instead of an invented number.
