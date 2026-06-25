# Vertical Slice Start Prompt

Use this prompt to start a new agent session for building `miniPostHog`.

```text
We are building miniPostHog.

Read and follow AGENTS.md first.

Project intent:
miniPostHog is a PostHog-inspired, local-first learning system for product analytics and Feature Flags. It is not a PostHog clone. We want to preserve PostHog's core problem-solving ideas while deliberately simplifying complex product and enterprise features so the system stays lightweight, understandable, and fast to deploy locally.

Preferred stack:
- Backend API: FastAPI
- Frontend: Next.js + React + TypeScript
- Control DB: Postgres, with Supabase-compatible assumptions where useful
- Analytics DB: ClickHouse
- Queue: Redpanda / Kafka-compatible API
- Cache: Redis
- Local deployment: Docker Compose

Hard constraints:
- Do not use Django.
- Do not implement HogQL.
- Do not build session replay, experiments, surveys, CDP, billing, complex RBAC, or enterprise features.
- Keep the event ingestion path real: /capture -> Redpanda -> worker -> ClickHouse.
- Keep the Feature Flag path real: Postgres config -> Redis cache -> evaluation endpoint.
- Prefer product vertical slices over purely technical layers.
- Prioritize one-command local deployment.

I want you to design and implement one vertical slice at a time.

For each vertical slice, first produce:
1. Goal
2. User-visible behavior
3. Backend API
4. Data model / storage changes
5. Queue/cache interactions
6. Frontend screen or minimal UI
7. Tests
8. Local verification steps
9. What is inspired by PostHog
10. What is deliberately simplified

Do not start by designing the whole universe. Start with the smallest useful slice that proves the architecture.

Recommended framework-first slice:
"product registry -> backend route registration -> Next.js app shell -> product placeholders"

Recommended first behavior slice after the framework shell:
"Capture event -> Redpanda -> worker -> ClickHouse -> trends API -> simple chart"

Expected first-slice behavior:
1. A user can send an event with curl or the mini JS SDK.
2. The API publishes the event to Redpanda.
3. A worker consumes the event.
4. The worker writes the event to ClickHouse.
5. The API can query event counts by day.
6. The frontend shows a basic trend chart.

Please start by inspecting the repository, then propose a concrete implementation plan for the framework shell. After the framework shell, implement the first behavior slice end to end unless blocked.
```

## First Slice Acceptance Criteria

The first vertical slice is complete only when this works locally:

```bash
docker compose up
```

Then:

```bash
curl -X POST http://localhost:8000/capture \
  -H "Content-Type: application/json" \
  -d '{
    "project_id": "demo",
    "event": "$pageview",
    "distinct_id": "user_1",
    "properties": {"path": "/"}
  }'
```

And:

```text
http://localhost:3000
```

shows a chart or count for `$pageview` backed by ClickHouse.

## Suggested Follow-Up Slices

After the first slice:

1. Feature Flag CRUD:
   `Postgres feature_flags -> API -> frontend table/form`
2. Feature Flag evaluation:
   `Postgres -> Redis cache -> /decide endpoint`
3. Mini SDK:
   `capture(event)` and `isFeatureEnabled(key, distinctId)`
4. Project model:
   `projects table -> project selection -> scoped events and flags`
5. Query builder:
   fixed trends options, no HogQL
