# PostHog Design Investigation

这是一份面向学习的 PostHog 开源项目设计研究。目标不是部署 PostHog，而是理解它如何把产品分析、会话回放、Feature Flags、实验、数据管道、AI observability 等能力组织成一个可演进的平台。

本研究基于：

- PostHog 官方仓库：https://github.com/PostHog/posthog
- PostHog 官方文档：https://posthog.com/docs
- PostHog Handbook：https://posthog.com/handbook
- 本地浅克隆源码：`/tmp/posthog-source`

## 阅读顺序

如果在 iPad 上阅读，建议直接打开单页 HTML：

- [public/posthog-learning-01-05.html](public/posthog-learning-01-05.html)
- [public/posthog-learning-06-feature-flags.html](public/posthog-learning-06-feature-flags.html)

0. [notes/00-topic-index.md](notes/00-topic-index.md)
1. [notes/01-overview.md](notes/01-overview.md)
2. [notes/02-source-map.md](notes/02-source-map.md)
3. [notes/03-architecture-principles.md](notes/03-architecture-principles.md)
4. [notes/04-learning-path.md](notes/04-learning-path.md)
5. [notes/05-first-day-source-reading.md](notes/05-first-day-source-reading.md)
6. [notes/06-feature-flags/README.md](notes/06-feature-flags/README.md)

## 核心结论

PostHog 的设计重点不是“用了哪些框架”，而是如何在一个高速增长的多产品平台里控制复杂度：

- 用 monorepo 承载完整产品平台，而不是多个割裂仓库。
- 从历史 Django monolith 逐步迁移到 `products/<product>` vertical slice。
- 每个产品自己拥有 backend、frontend、manifest、测试、可选服务和工具。
- 用 facade + frozen dataclass contracts 控制跨产品依赖。
- 用 ClickHouse 承载事件分析查询，用 Postgres 承载业务元数据。
- 用 Kafka/Redpanda、Redis、Celery/Temporal、Node ingestion 服务拆分高吞吐数据路径。
- 前端通过 product manifest 和 React scenes/logics 组织大量功能入口。
- 明确把 `common/` 当作临时债务池，而不是默认共享层。

## 下一步建议

如果你想真正吸收它的设计，可以按产品切片阅读，不要从全仓库入口硬读。建议先选 `feature_flags`、`product_analytics`、`replay` 三个产品，对比它们的 frontend/backend/manifest/查询路径。
