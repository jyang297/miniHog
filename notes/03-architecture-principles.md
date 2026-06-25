# 03. Architecture Principles

## 学习目标

这一篇提炼 PostHog 最值得借鉴的架构原则。目标不是背术语，而是理解这些原则解决了什么实际问题。

读的时候把每条原则都翻译成一个工程问题：

- 复杂产品怎么分边界？
- 共享代码怎么避免变成第二个单体？
- 跨产品调用怎么防止 ORM/model 泄漏？
- 高吞吐事件路径为什么不该压在普通 API 上？

## 1. 用 product vertical slice 管住复杂度

PostHog 的新方向是“一产品一边界”：

- backend、frontend、manifest、测试、可选服务放在一起。
- CODEOWNERS、CI、lint、测试过滤都能围绕路径边界工作。
- 产品团队可以在自己的目录内快速迭代。

这是大型 SaaS 平台很值得借鉴的结构。相比按技术层拆成 `controllers/ services/ components/`，vertical slice 更利于产品演进。

## 2. 共享代码不是默认归宿

PostHog 的 `common/` 文档把它定义成 holding pen，也就是临时债务池。核心判断：

- 能归属某个产品，就放到产品下。
- 只有真的被多个产品使用，才提升到 `packages/`。
- 不要为了“未来可能复用”提前抽共享包。

这是一条很实用的原则：共享层越早抽，越容易变成没有所有权的第二个单体。

## 3. Facade + contract 控制跨产品依赖

产品之间不应该直接 import 对方内部 models 或 logic。目标结构是：

```text
products/a/backend/internal code
        |
        v
products/a/backend/facade/api.py
        |
        v
frozen dataclass contracts
        |
        v
products/b
```

设计收益：

- ORM 模型不会跨边界泄漏。
- 内部结构可重构。
- contract 文件变化可以作为选择性测试依据。
- 依赖图可以被工具检查。

## 4. Presentation 层必须薄

PostHog 的架构文档强调：仅靠“没有 Python import”不足以证明隔离安全。Django tests 可以通过 URL 调用 view，完全绕过 import graph。

所以 view/serializer 层要薄：

- HTTP 输入校验在 presentation。
- 业务行为在 facade/logic。
- 产品自己的行为测试留在产品目录。

这点很关键：边界不是只靠文件夹，而是靠调用方式和测试策略共同维护。

## 5. 数据面和控制面分离

PostHog 的系统天然有两条路径：

- 控制面：Django/DRF 管产品配置、用户、组织、dashboard、API。
- 数据面：capture、Kafka、Node ingestion、ClickHouse 管高吞吐事件写入和分析。

这种拆分避免 Django 成为所有流量瓶颈，也让事件处理 pipeline 能独立扩展。

## 6. 为分析查询设计自己的语言层

HogQL 是 PostHog 很值得学习的部分。它不是简单把 SQL 暴露给用户，而是建立了一层面向产品分析的查询语言和 AST/编译系统：

- 支持产品语义，如 events、persons、properties、cohorts。
- 可编译/打印到不同 SQL 方言或执行环境。
- 可以做权限、属性解析、函数映射、自动补全、查询限制。

这类系统适合有复杂分析语义的产品。普通 SaaS 不一定需要自研查询语言，但可以学习“不要把底层数据库模型直接暴露给用户”的思路。

## 7. Monorepo 是组织工具，不只是代码放一起

PostHog 的 monorepo 配合：

- pnpm workspace / Turbo
- Python import boundary 工具 tach
- product manifest build
- OpenAPI/type generation
- hogli 开发者 CLI
- Docker compose 本地能力地图

重点是让产品边界、构建、测试、生成物和开发体验统一工作。

## 完成标准

合上笔记后，你应该能回答：

- vertical slice 和按技术层分目录有什么区别？
- facade + frozen dataclass contract 解决什么问题？
- 为什么 thin presentation 对选择性测试很重要？
- 数据面和控制面分离给 PostHog 带来什么好处？
