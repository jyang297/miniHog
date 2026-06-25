# 01. Overview

## 学习目标

读完这一篇，你应该能用一张图解释 PostHog 的整体形态：它不是单一 analytics dashboard，而是围绕事件数据构建的多产品平台。

读的时候重点抓三件事：

- PostHog 的产品范围有多宽。
- 控制面和数据面大致怎么分。
- 为什么它适合学习大型 SaaS 的渐进式架构演进。

## PostHog 是什么

PostHog 是一个开源的 product OS / developer platform。它把产品分析、Web analytics、session replay、feature flags、experiments、surveys、error tracking、data warehouse、data pipelines、AI observability、workflows 等能力放在同一个平台里。

从设计学习角度看，它的价值在于：

- 它不是单点工具，而是多产品平台。
- 它处理高吞吐事件数据，又要支持交互式分析查询。
- 它同时服务产品经理、工程师、增长、数据团队。
- 它在历史单体和新模块化架构之间做渐进迁移。

## 高层架构心智模型

```text
SDK / Browser / Server events
        |
        v
Capture / ingestion services
        |
        v
Kafka / Redpanda
        |
        v
Node ingestion pipelines / workers
        |
        +--> ClickHouse: event, replay, metrics, logs, traces query data
        |
        +--> Postgres: product metadata, users, teams, configs
        |
        +--> Redis: cache, rate limits, temporary state

React frontend
        |
        v
Django / DRF API
        |
        +--> HogQL / query runners
        +--> product backends
        +--> Celery / Temporal jobs
```

这个模型不是完整部署图，但足够帮助阅读源码：交互式产品功能通常经过 Django/DRF；高吞吐事件写入由 capture/ingestion 服务处理；分析查询落到 HogQL/ClickHouse。

## 产品设计特点

PostHog 的产品设计是“工具箱整合”，而不是单一 analytics dashboard：

- Analytics 负责回答发生了什么。
- Replay 负责看用户如何操作。
- Feature flags 和 experiments 负责改变产品行为并验证影响。
- Surveys 和 user interviews 负责收集定性反馈。
- Data warehouse/CDP 负责把外部数据拉进来或把数据送出去。
- AI observability、logs、tracing、error tracking 扩展到工程可观测性。

它的产品优势来自数据闭环：同一个用户、事件、会话、实验、错误、反馈可以互相引用。

## 工程设计主线

源码显示 PostHog 正在从历史单体转向 product vertical slice：

- 老核心仍在 `posthog/`。
- 企业功能和迁移中功能在 `ee/`。
- 新产品边界在 `products/`。
- 独立服务在 `services/`。
- Node 事件处理在 `nodejs/`。
- 通用但待治理代码在 `common/`。

这是一种现实的大型系统演进方式：不是重写，而是在旧系统旁边建立更强的边界，然后逐步搬迁。

## 完成标准

合上笔记后，你应该能回答：

- PostHog 主要包含哪些产品能力？
- Django/DRF、Node ingestion、ClickHouse、Postgres、Redis 分别大概负责什么？
- 为什么 PostHog 不是简单的 monolith，也不是彻底拆散的 microservices？
