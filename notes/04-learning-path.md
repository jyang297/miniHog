# 04. Learning Path

## 学习目标

这一篇不是源码解释，而是阅读顺序。目标是避免一上来陷入全仓库搜索，把学习拆成可以完成的阶段。

读的时候只需要记住一条主线：

```text
全局地图 -> 轻产品闭环 -> 查询路径 -> 写入路径 -> replay -> 复用设计
```

## 第一阶段：建立全局地图

先读：

- `README.md`
- `docs/internal/monorepo-layout.md`
- `products/README.md`
- `products/architecture.md`
- `docker-compose.base.yml`

目标：

- 理解 monorepo 为什么这样分层。
- 理解 `posthog/` 和 `products/` 的历史关系。
- 理解本地部署里有哪些基础设施：Postgres、Redis、ClickHouse、Kafka/Redpanda、proxy、capture、feature-flags 等。

## 第二阶段：选一个轻产品读完闭环

建议从 `feature_flags` 开始，而不是 product analytics。Feature Flags 业务复杂度适中，产品路径清晰。

阅读顺序：

1. `products/feature_flags/manifest.tsx`
2. `products/feature_flags/frontend/`
3. `products/feature_flags/backend/apps.py`
4. `products/feature_flags/backend/routes.py`
5. `products/feature_flags/backend/presentation/`
6. `products/feature_flags/backend/logic.py`
7. `products/feature_flags/backend/facade/`
8. `products/feature_flags/backend/tests/`

关注问题：

- URL 和 scene 如何绑定？
- 前端状态管理放在哪里？
- API view 是否薄？
- 业务规则在哪一层？
- 是否有 facade contract？

## 第三阶段：读分析查询路径

再读 product analytics / insights：

- `products/product_analytics/`
- `frontend/src/queries/`
- `posthog/hogql/`
- `posthog/hogql_queries/`
- `posthog/clickhouse/`

关注问题：

- 用户在 UI 里配置的 insight 如何变成 query object？
- query object 如何转成 HogQL / SQL？
- 权限、属性、cohort、person join 如何处理？
- ClickHouse 表结构如何服务分析查询？

## 第四阶段：读事件写入路径

读 `nodejs/src/ingestion`：

- `analytics/`
- `common/ingestion-consumer.ts`
- `common/steps/`
- `common/outputs/`
- `api/kafka-message-converter.ts`

结合 `docker-compose.base.yml` 里的 proxy/capture/Kafka/ClickHouse 服务看。

关注问题：

- capture 请求如何进入 Kafka？
- consumer 如何按 event type 进入不同 subpipeline？
- 哪些步骤负责过滤、person/group 写入、限流、warning、输出？
- 为什么这部分不用 Django？

## 第五阶段：读会话回放

读：

- `products/replay/`
- `posthog/session_recordings/`
- `nodejs/src/session-recording`
- `nodejs/src/session-replay`

关注问题：

- replay 数据和普通 event 数据有什么不同？
- 如何存储大体积录制数据？
- UI 如何把 session timeline、events、录制片段关联起来？

## 第六阶段：提炼可复用设计

你可以把 PostHog 的设计迁移成自己的项目原则：

- 产品目录按 vertical slice 划分。
- 后端分 `models / logic / facade / presentation / tasks / tests`。
- 不让 ORM model 跨模块边界。
- 对外只暴露 DTO/contract。
- 共享包必须有真实多个消费者。
- 高吞吐数据路径独立于控制面 API。
- 查询层不要直接暴露数据库细节。
- 本地开发工具和目录边界一起设计。

## 推荐实践任务

1. 画一张 `capture -> Kafka -> ingestion -> ClickHouse -> HogQL -> insight UI` 数据流图。
2. 选 `feature_flags`，写出它的 frontend/backend 路由闭环。
3. 找一个 `products/*/backend/facade`，分析 contract 如何避免模型泄漏。
4. 对比 `posthog/models` 旧模型和 `products/*/backend/models.py` 新模型，理解迁移策略。
5. 总结一个你自己的 SaaS 项目目录模板。

## 完成标准

合上笔记后，你应该有自己的阅读计划：

- 第一轮先读哪个产品。
- 什么时候进入 HogQL / ClickHouse。
- 什么时候进入 Node ingestion。
- 每个阶段准备产出什么图或短笔记。
