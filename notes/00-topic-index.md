# 00. Topic Index

这份目录用于规划 PostHog 学习主题。`01` 到 `05` 是已完成的全局地图和入门路径，`06` 开始按系统深读。

## 已生成主题

| 编号 | 文件 | 主题 | 目标 |
| --- | --- | --- | --- |
| 01 | `notes/01-overview.md` | Overview | 建立 PostHog 的产品和系统心智模型 |
| 02 | `notes/02-source-map.md` | Source Map | 理解 monorepo 顶层目录和职责 |
| 03 | `notes/03-architecture-principles.md` | Architecture Principles | 提炼 product slice、facade、数据面/控制面等原则 |
| 04 | `notes/04-learning-path.md` | Learning Path | 给出从浅到深的源码阅读路线 |
| 05 | `notes/05-first-day-source-reading.md` | First Day Source Reading | 第一天如何进入真实源码并建立闭环 |
| 06 | `notes/06-feature-flags/README.md` | Feature Flags Deep Dive | 深读一个中等复杂度产品切片 |

## 后续建议主题

| 编号 | 建议文件 | 主题 | 为什么值得读 |
| --- | --- | --- | --- |
| 07 | `notes/07-event-ingestion-pipeline.md` | Event Ingestion Pipeline | PostHog 的高吞吐数据写入主路径 |
| 08 | `notes/08-hogql-and-analytics-query.md` | HogQL and Analytics Query | 产品分析查询如何从 UI 变成 ClickHouse SQL |
| 09 | `notes/09-session-replay-architecture.md` | Session Replay Architecture | replay 数据和普通 event 数据的差异 |
| 10 | `notes/10-open-core-and-company-handbook.md` | Open Core and Handbook | 理解 PostHog 的开源、企业许可和透明公司文档 |
| 11 | `notes/11-local-dev-and-infra-map.md` | Local Dev and Infra Map | 理解 Docker compose、本地服务、数据库和队列 |
| 12 | `notes/12-design-lessons-for-your-own-saas.md` | Design Lessons | 把 PostHog 的设计迁移成自己的 SaaS 架构规则 |

## 推荐生成顺序

1. 先读完 `notes/06-feature-flags/README.md` 里的章节。
2. 再生成 `07-event-ingestion-pipeline.md`，理解事件如何进入系统。
3. 然后生成 `08-hogql-and-analytics-query.md`，理解事件如何被查询。
4. 最后用 `12-design-lessons-for-your-own-saas.md` 做总结。
