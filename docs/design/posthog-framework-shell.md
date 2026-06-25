# PostHog Framework Shell

This document extracts the basic framework pattern we want to replicate from PostHog before filling in product details.

The goal is not to copy PostHog's implementation. The goal is to preserve the shape that makes the system extensible:

```text
monorepo
  -> product vertical slices
  -> product manifests / route registration
  -> control plane API
  -> data plane ingestion
  -> analytical storage
  -> local-first infrastructure
```

## What To Replicate

### 1. Monorepo As Product Platform

PostHog uses a monorepo not just to store code together, but to make product boundaries, local development, tests, and tooling work as one system.

miniPostHog should keep this shape:

```text
mini-posthog/
  apps/
    api/
    worker/
    web/                  # Next.js app shell
  products/
    analytics/
    feature_flags/
  packages/
    sdk-js/
  infra/
  docs/
```

Current implementation still has product code under `apps/api/src/products` and `apps/web/src/products`. That is acceptable for v0.1, but the framework target is to make `products/<product>` the ownership boundary.

### 2. Product Vertical Slice

PostHog's target product shape:

```text
products/<product>/
  manifest.tsx
  backend/
    routes.py
    schemas.py
    service.py
    tests/
  frontend/
    scenes/
    components/
  package.json
```

miniPostHog adaptation:

```text
products/<product>/
  product.yaml              # name, key, routes, nav items
  backend/
    routes.py               # FastAPI router factory or router
    schemas.py
    service.py
    tests/
  frontend/
    index.ts
    scenes/
    components/
```

Keep it lighter than PostHog:

- No Django app config.
- No facade/contracts in v0 unless needed.
- No generated OpenAPI frontend client at first.
- No complex route build step.

### 3. Product Manifest / Registry

PostHog product manifests describe frontend scenes, URLs, product navigation, file-system types, and routes.

miniPostHog should replicate the idea with a smaller manifest:

```yaml
key: analytics
name: Analytics
nav:
  label: Analytics
  path: /analytics
backend:
  router: products.analytics.backend.routes:router
frontend:
  entry: products/analytics/frontend
```

The app shell should read or statically import product manifests and use them to:

- Register backend routers.
- Build Next.js frontend navigation.
- Keep product ownership visible.

For v0, static registration is fine. The important part is the boundary and convention.

### 4. Control Plane / Data Plane Split

PostHog separates interactive product APIs from high-throughput ingestion.

miniPostHog framework split:

```text
control plane:
  FastAPI product APIs
  Postgres metadata
  Redis cache

data plane:
  /capture
  Redpanda topic
  worker
  ClickHouse events
```

This means `/capture` belongs to ingestion, not to the analytics product UI. Analytics queries read the output of ingestion.

### 5. Shared Code Is Not The Default

PostHog treats `common/` as a holding pen, not the default destination.

miniPostHog rule:

- Put code in a product first when ownership is clear.
- Use `apps/*/src/common` only for cross-cutting runtime concerns such as config, database clients, errors, logging.
- Promote reusable client code to `packages/` only when two real consumers exist.

### 6. Infrastructure Map

PostHog's local environment is part of the architecture.

miniPostHog should keep a small but real infrastructure map:

```text
Postgres     control metadata
ClickHouse   analytics events
Redpanda     ingestion queue
Redis        cache / temporary state
FastAPI      control plane + capture API
worker       ingestion consumer
web          product UI shell
```

One-command local deployment remains a framework requirement:

```bash
docker compose up --build
```

## What Not To Replicate

Do not replicate these in the framework shell:

- Django app registry.
- HogQL.
- Enterprise edition split.
- Full product manifest build system.
- MCP tools.
- Agent skills.
- Session replay.
- Experiments.
- Surveys.
- Complex RBAC.
- Temporal/Celery.
- Production-scale deployment topology.

## Framework-First Implementation Order

### v0.0 Framework Shell

Goal:

```text
product registry
  -> backend route registration
  -> frontend nav shell
  -> empty product placeholders
  -> infra map
```

Deliverables:

- `products/analytics/product.yaml`
- `products/feature_flags/product.yaml`
- backend product registry
- frontend product registry
- app shell navigation
- architecture docs updated to show framework shell

No detailed analytics or flag behavior is required in this step.

### v0.1 Analytics Slice

Goal:

```text
/capture
  -> Redpanda
  -> worker
  -> ClickHouse
  -> trends API
  -> Analytics product page
```

This fills the `analytics` product with the first real behavior.

### v0.2 Control Plane Metadata

Goal:

```text
Postgres projects
  -> project selector
  -> project-scoped capture/query
```

This makes the control plane real.

### v0.3 Feature Flags Slice

Goal:

```text
Postgres feature_flags
  -> Redis cache
  -> /decide
  -> Feature Flags product page
```

This fills the `feature_flags` product.

## Current Status In miniPostHog

The framework shell now exists in a lightweight form.

Present:

```text
products/analytics/product.yaml
products/feature_flags/product.yaml
apps/api/src/product_registry.py
apps/web/src/products/registry.ts
apps/web/src/app/AppShell.tsx
```

Product behavior code still lives inside each app for now:

```text
apps/api/src/products/analytics
apps/api/src/products/feature_flags
apps/web/src/products/analytics
apps/web/src/products/feature_flags
```

This is an acceptable first step. The ownership boundary is visible through top-level product manifests, while runtime code stays easy for FastAPI and Next.js to import.

Future migration target:

```text
products/<product>/backend
products/<product>/frontend
products/<product>/product.yaml
```

Only move runtime code to top-level `products/` when the import/build setup is worth the added complexity.
