# Project Positioning

`miniPostHog` is a learning implementation of PostHog's core architecture, not a
PostHog clone.

`mini` means:

- Minimal product surface.
- Minimal use of each infrastructure component.
- Small, readable vertical slices.
- Real architecture boundaries.

`mini` does not mean replacing the core architecture with toy in-memory substitutes.

## Core Architecture To Preserve

The project should keep these ideas real:

```text
client / SDK / curl
  -> FastAPI /capture
  -> Redpanda topic
  -> worker consumer
  -> ClickHouse events table
  -> query API
  -> frontend chart
```

```text
admin UI / API
  -> Postgres feature_flags
  -> Redis cache update / invalidation

evaluation request
  -> Redis cache
  -> fallback Postgres
  -> return flag values
```

## What To Simplify

Do not build these unless explicitly requested:

- Django.
- HogQL.
- Session replay.
- Experiments.
- Surveys.
- CDP / data warehouse features.
- Plugin system.
- Billing.
- Complex RBAC.
- Enterprise license boundaries.
- Production-scale clustering, HA, or multi-region deployment.
- Full PostHog UI parity.

## How This Compares To Nano Projects

The target is similar in spirit to projects like `nano-vllm`: preserve the central
mechanism, remove production breadth, and keep the codebase readable.

For `miniPostHog`, this means ClickHouse, Redpanda, Redis, and Postgres can remain in
the architecture, but each should be used in its smallest useful form.

The frontend shell intentionally uses Next.js with React and TypeScript. This is a
project choice for app-shell routing and local UI iteration, not an attempt to mirror
PostHog's frontend stack exactly.
