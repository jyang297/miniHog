# Vertical Slice Roadmap

Build one vertical slice at a time. Avoid implementing broad technical layers before
there is a user-visible flow.

## v0.0 Framework Shell

Goal:

```text
product registry
  -> backend route registration
  -> frontend nav shell
  -> empty product placeholders
  -> infra map
```

Expected behavior:

- The repository has visible `products/analytics` and `products/feature_flags` ownership boundaries.
- Each product has a minimal manifest.
- Backend routes are registered through a product-aware registry or clear static registration.
- Frontend navigation is built from product metadata or a small product registry.
- Product pages can be empty placeholders at this stage.

Deliberately simplified:

- No dynamic manifest build system.
- No generated frontend client.
- No facade/contracts yet.
- No detailed product behavior required.

## v0.1 Analytics End To End

Goal:

```text
/capture
  -> Redpanda
  -> worker
  -> ClickHouse
  -> trends API
  -> React chart
```

Expected behavior:

- A user sends an event with `curl`.
- The API validates the event and publishes it to Redpanda.
- The worker consumes the event.
- The worker writes the event to ClickHouse.
- The API queries event counts by day.
- The frontend displays a simple trend chart or count.

Deliberately simplified:

- One `events` table.
- Fixed trends query.
- No HogQL.
- No authentication.
- No project management UI yet.

## v0.2 Project Model

Goal:

```text
Postgres projects
  -> create/list/select project
  -> capture/query scoped by project_id
```

Start with a small `projects` table and keep the default `demo` project easy to use.

## v0.3 Feature Flag CRUD

Goal:

```text
Postgres feature_flags
  -> CRUD API
  -> frontend table/form
```

The first model should support:

- `project_id`
- `key`
- `name`
- `enabled`
- `rollout_percentage`

Do not add complex targeting rules in this slice.

## v0.4 Feature Flag Evaluation

Goal:

```text
/decide
  -> Redis cache
  -> fallback Postgres
  -> deterministic evaluator
```

Evaluation should support enabled/disabled flags and deterministic percentage rollout
by `project_id`, flag key, and `distinct_id`.

## v0.5 Mini JS SDK

Goal:

```text
client.capture(...)
client.isFeatureEnabled(...)
```

Build this after `/capture` and `/decide` are stable.

## v0.6 Local DX Polish

Goal:

```text
docker compose up
curl capture
open web
see chart
create flag
evaluate flag
```

Add or refine:

- README from fresh clone.
- Pinned Docker image versions.
- Environment check script.
- Optional compose profiles.
- Troubleshooting notes for common port/resource issues.
