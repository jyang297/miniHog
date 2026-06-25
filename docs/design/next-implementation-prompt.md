# Next Implementation Prompt

Use this prompt to start the implementation session.

```text
We are building miniPostHog in /home/jetson/research/posthoc_investigation/mini-posthog.

Read and follow AGENTS.md first.

Project positioning:
miniPostHog is a learning implementation of PostHog's core architecture, not a PostHog clone. "mini" means minimal product surface and minimal use of each infrastructure component, not replacing the core architecture with toy in-memory substitutes.

Keep the real architecture boundaries:
- /capture should publish to Redpanda, not write directly to ClickHouse.
- worker should consume from Redpanda and write to ClickHouse.
- trends API should query ClickHouse.
- Feature Flag config later belongs in Postgres.
- Feature Flag evaluation later should use Redis cache with Postgres fallback.

Do not implement:
- Django
- HogQL
- session replay
- experiments
- surveys
- billing
- complex RBAC
- enterprise features
- production-scale clustering/HA

Start with the framework shell before adding more product content:
product registry -> backend route registration -> frontend nav shell -> product placeholders.

Before coding, inspect the repository and propose a concrete implementation plan for the framework shell:
1. Goal
2. User-visible behavior
3. Backend API
4. Data model / storage changes
5. Product registry / manifest shape
6. Frontend shell
7. Tests
8. Local verification steps
9. What is inspired by PostHog
10. What is deliberately simplified

After the plan, implement it end to end unless blocked.

After the framework shell is in place, continue with:
Capture event -> Redpanda -> worker -> ClickHouse -> trends API -> simple React chart.

Keep files small and readable. Prefer boring explicit code. Use FastAPI, Next.js + React + TypeScript, ClickHouse, Redpanda, Docker Compose.
```
