# 02. Source Map

## 学习目标

这一篇是源码地图。目标不是记住所有目录，而是建立“看到路径就知道大概属于哪条系统线”的能力。

读的时候重点抓三组边界：

- `posthog/`、`products/`、`frontend/` 的历史和迁移关系。
- `nodejs/`、`services/`、`docker/` 和数据/基础设施路径。
- `common/`、`packages/`、`tools/` 的不同治理含义。

以下基于当前 `PostHog/posthog` 仓库的顶层结构。

## 顶层目录

| Path | 作用 | 学习重点 |
| --- | --- | --- |
| `posthog/` | 历史 Django monolith 核心 | API、models、queries、HogQL、ClickHouse、settings |
| `products/` | 新的产品切片架构 | 每个产品自带 backend/frontend/manifest/tests |
| `frontend/` | 旧前端核心和共享前端能力 | layout、legacy scenes、lemon-ui、query UI |
| `nodejs/` | Node 服务和 ingestion pipeline | capture、analytics ingestion、replay、logs、metrics |
| `services/` | 不归属单一产品的独立服务 | MCP、LLM gateway、OAuth proxy、Stripe app |
| `ee/` | Enterprise Edition 代码 | 商业功能与开源边界 |
| `common/` | 共享代码临时区 | HogQL parser、ingestion shared code 等 |
| `packages/` | 真正可复用包 | 例如 Quill 设计系统/组件包 |
| `tools/` | 开发者工具 | hogli CLI、生成器、CI 工具 |
| `docker/` | 本地和部署基础设施 | ClickHouse、Postgres、Temporal 等配置 |

## `products/` 的设计

PostHog 明确把每个产品当成 vertical slice：

```text
products/<product>/
  manifest.tsx
  package.json
  backend/
    apps.py
    models.py
    logic.py
    routes.py
    facade/
    presentation/
    tasks/
    tests/
  frontend/
    components/
    scenes/
    hooks/
    logics/
  mcp/
  skills/
  services/
  packages/
```

关键设计点：

- `manifest.tsx` 声明产品入口、路由、scene、导航等。
- `backend/` 是一个真实 Django app。
- `frontend/` 和 backend 放在同一个产品目录内，方便按产品所有权维护。
- `facade/` 是跨产品调用的唯一稳定接口。
- `presentation/` 承担 HTTP/DRF 层，业务逻辑应尽量薄。
- `tasks/` 放 Celery entrypoints。

## 典型产品入口

当前仓库包含大量 `products/*/manifest.tsx`，例如：

- `products/product_analytics/manifest.tsx`
- `products/web_analytics/manifest.tsx`
- `products/replay/manifest.tsx`
- `products/feature_flags/manifest.tsx`
- `products/experiments/manifest.tsx`
- `products/error_tracking/manifest.tsx`
- `products/ai_observability/manifest.tsx`
- `products/data_warehouse/manifest.tsx`
- `products/cdp/manifest.tsx`

阅读产品时，先看 `manifest.tsx`，再看 `frontend/scenes`，最后看 `backend/routes.py`、`presentation/views.py`、`logic.py`、`facade/api.py`。

## `posthog/` 中的核心系统

| Path | 作用 |
| --- | --- |
| `posthog/api/` | DRF API、routing、serializers |
| `posthog/models/` | 核心 Django models |
| `posthog/queries/` | 旧查询系统 |
| `posthog/hogql/` | HogQL 解析、AST、编译、打印到 ClickHouse/Postgres/DuckDB 等 |
| `posthog/hogql_queries/` | 新式 HogQL query runners |
| `posthog/clickhouse/` | ClickHouse schema、migrations、client、preaggregation |
| `posthog/session_recordings/` | 会话回放相关查询、模型、存储逻辑 |
| `posthog/temporal/` | Temporal workflows |
| `posthog/warehouse/` | 数据仓库能力 |

## `nodejs/` 中的数据处理

`nodejs/src/ingestion` 是研究事件系统的重点：

- `analytics/`：产品分析事件处理
- `session-recording/` 和 `session-replay/`：回放数据处理
- `error-tracking/`：错误事件处理
- `logs-ingestion/`、`metrics-ingestion/`：可观测性数据
- `common/steps`、`common/subpipelines`：pipeline 组合单元
- `common/outputs`：写出到下游系统

这说明 PostHog 没有把所有高吞吐写入都塞进 Django。Django 更像产品 API 和控制面，Node ingestion 更像数据面。

## 完成标准

合上笔记后，你应该能回答：

- 如果要找 Django API，先看哪里？
- 如果要找新产品边界，先看哪里？
- 如果要找事件 ingestion，先看哪里？
- 为什么 `common/` 不是一个推荐的新共享层？
