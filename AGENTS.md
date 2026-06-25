# miniPostHog Agent Guide

This file defines the working rules for agents building `miniPostHog`.

## Project Intent

`miniPostHog` is a PostHog-inspired, local-first learning system for product analytics and Feature Flags.

It is not a PostHog clone. The goal is to preserve the core problem-solving ideas from PostHog while deliberately removing complex product and enterprise features so the system stays lightweight, understandable, and fast to run locally.

Core ideas to preserve:

- Event capture.
- Asynchronous ingestion.
- Analytical event storage.
- Simple query API.
- Feature Flag CRUD.
- Feature Flag evaluation.
- Redis-backed cache.
- Control plane / data plane separation.
- Product vertical slice code organization.
- One-command local deployment.

Non-goals:

- HogQL.
- Session replay.
- Experiments.
- Surveys.
- Data warehouse / CDP.
- Plugin system.
- Billing.
- Enterprise license boundaries.
- Complex RBAC.
- Temporal / Celery.
- Large-scale sharding, HA, or multi-region deployment.
- Full PostHog UI parity.

## Preferred Stack

Use this stack unless the user explicitly changes direction:

- Backend API: FastAPI.
- Frontend: Next.js + React + TypeScript.
- Control database: Postgres, with Supabase-compatible assumptions where useful.
- Analytics database: ClickHouse.
- Queue: Redpanda first, Kafka-compatible APIs.
- Cache: Redis.
- Local deployment: Docker Compose.

Do not use Django unless the user explicitly asks. The project is meant to learn PostHog's architecture ideas, not Django itself.

## Design Principles

### Keep The Core Flow Real

The event ingestion path must be real:

```text
client / SDK / curl
  -> FastAPI /capture
  -> Redpanda topic
  -> worker consumer
  -> ClickHouse events table
  -> query API
  -> frontend chart
```

Do not skip the queue and synchronously write ClickHouse from `/capture` in the main design. A temporary debug path is acceptable only if clearly marked.

The Feature Flags path must be real:

```text
admin UI / API
  -> Postgres feature_flags
  -> Redis cache update / invalidation

evaluation request
  -> Redis cache
  -> fallback Postgres
  -> return flag values
```

### Prefer Vertical Slices

Organize code around products, not only technical layers.

Target shape:

```text
apps/
  api/
    src/
      products/
        analytics/
        feature_flags/
      ingestion/
      common/
  worker/
  web/
    src/
      app/
      products/
        analytics/
        feature_flags/
packages/
  sdk-js/
infra/
```

Each product should own its API routes, schemas, service logic, tests, and frontend screens when practical.

### Keep Boundaries Lightweight

Use product boundaries, but do not over-engineer facade/contracts in the first version.

Start with clear modules:

```text
routes.py
schemas.py
service.py
queries.py
cache.py
evaluator.py
```

Add stricter contracts only when cross-product coupling becomes confusing.

### Query Layer

Do not implement HogQL.

Use a small fixed query builder for v0.1:

```text
GET /api/projects/:project_id/insights/trends?event=$pageview&interval=day
```

Generate safe, parameterized ClickHouse SQL internally.

### Local-First Deployment

The target developer experience is:

```bash
docker compose up
```

Then the user should be able to access:

```text
web:        http://localhost:3000
api:        http://localhost:8000
ClickHouse: http://localhost:8123
Postgres:   localhost:5432
Redis:      localhost:6379
Redpanda:   localhost:9092
```

If a dependency makes this hard, simplify the feature before adding more infrastructure.

## MVP Scope

v0.1 should include:

- Create/select a project.
- Capture an event through `/capture`.
- Publish captured events to Redpanda.
- Consume events with a worker.
- Write events to ClickHouse.
- Query event counts by day.
- Display a simple trends chart.
- Create/update/delete Feature Flags.
- Evaluate Feature Flags for a user or distinct ID.
- Cache flag definitions in Redis.

## Engineering Rules

- Prefer boring, explicit code over clever abstractions.
- Keep files small enough to read in one sitting.
- Add tests around ingestion, query generation, and flag evaluation.
- Keep Docker Compose runnable on a normal development machine.
- Avoid hidden side effects. If startup wires consumers, caches, or init tasks, make it explicit.
- Do not add production-scale infrastructure unless it teaches a core concept.
- Write README instructions as if the user is starting from a fresh clone.

## Evaluation Criteria

The project is successful when:

- A user can run it locally with one command.
- A captured event visibly appears in ClickHouse-backed trends.
- A Feature Flag can be configured, cached, and evaluated.
- The code structure makes product boundaries visible.
- The architecture is small enough to explain in one diagram.
