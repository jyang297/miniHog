# 05. First Day Source Reading

这份笔记用于第一次打开 `/tmp/posthog-source` 时快速进入状态。目标不是读完 PostHog，而是用一个小产品切片建立“路由 -> UI -> API -> model/test”的闭环。

## 学习目标

这一篇是第一天 checklist。你不需要读完整个仓库，只需要完成一个闭环：

```text
Feature Flags manifest
  -> frontend route / URL helper
  -> backend routes.py
  -> FeatureFlagViewSet
  -> FeatureFlag model / cache / tests
```

## 第一遍阅读 checklist

- [ ] 确认 `/tmp/posthog-source` 是 PostHog 源码。
- [ ] 读完 monorepo 和 products 架构文档。
- [ ] 找到 `products/feature_flags/manifest.tsx`。
- [ ] 找到 `products/feature_flags/backend/routes.py`。
- [ ] 找到 `FeatureFlagViewSet`。
- [ ] 找到 `FeatureFlag` model。
- [ ] 用 `rg` 追一次 UI 或 API 路径。
- [ ] 写出三段自己的闭环总结。

## 0. 先确认你读的是哪个项目

用户常把它写成 posthoc，但仓库名是 PostHog：

```bash
cd /tmp/posthog-source
git remote -v
```

如果本地没有源码，可以浅克隆：

```bash
git clone --depth 1 https://github.com/PostHog/posthog.git /tmp/posthog-source
```

## 1. 第一小时：只建立目录地图

先不要从 `manage.py` 或 `package.json` 开始硬读。PostHog 是 monorepo，入口很多，先看这些文档：

```bash
cd /tmp/posthog-source
sed -n '1,220p' docs/internal/monorepo-layout.md
sed -n '1,260p' products/README.md
sed -n '1,260p' products/architecture.md
```

读完后只记住几条边界：

- `posthog/` 是历史 Django monolith 和大量核心系统。
- `products/` 是新 product vertical slice。
- `frontend/` 仍承载大量旧前端和共享前端能力。
- `nodejs/` 是高吞吐事件 ingestion 和数据处理路径。
- `common/` 是 holding pen，不是推荐的新共享层。

## 2. 第二小时：用 Feature Flags 建立闭环

Feature Flags 比 product analytics 小，但足够覆盖 UI、API、models、cache、SDK evaluation 等真实复杂度。先看文件清单：

```bash
find products/feature_flags -maxdepth 3 -type f | sort | head -120
```

推荐阅读顺序：

1. `products/feature_flags/manifest.tsx`
2. `products/feature_flags/backend/routes.py`
3. `products/feature_flags/backend/api/feature_flag.py`
4. `products/feature_flags/backend/models/feature_flag.py`
5. `products/feature_flags/backend/local_evaluation.py`
6. `products/feature_flags/backend/flags_cache.py`
7. `products/feature_flags/backend/test/`

读的时候回答这些问题：

- `manifest.tsx` 暴露了哪些 scene、route、URL helper 和 product tree item？
- `routes.py` 把哪些 viewset 注册到了 project / organization / root router？
- `FeatureFlagViewSet` 里哪些逻辑属于 HTTP presentation，哪些其实是业务规则？
- `FeatureFlag` model 里哪些字段直接服务 flag evaluation？
- flag 变更后如何进入缓存，SDK evaluation 如何避免每次查数据库？
- 测试是围绕 model、cache、local evaluation、API 还是端到端行为组织？

## 3. 用 `rg` 追一个功能，不要全局浏览

从一个关键词开始追，比按目录顺序读更有效。例如追 feature flag 新建入口：

```bash
rg "featureFlagNew|/feature_flags/new|FeatureFlag" products/feature_flags frontend/src -n
```

追 API 路由：

```bash
rg "register_routes|FeatureFlagViewSet|project_feature_flags" products/feature_flags posthog/api -n
```

追模型写入和缓存刷新：

```bash
rg "set_feature_flags_for_team_in_cache|flags_cache|post_save|post_delete" products/feature_flags posthog -n
```

追 SDK 本地评估：

```bash
rg "local_evaluation|_get_flag_properties_from_filters|get_flags" products/feature_flags posthog nodejs/src -n
```

读源码时每次只追一个问题。PostHog 的仓库太大，泛读会很快失焦。

## 4. 第三小时：理解新架构还没完全落地

`products/architecture.md` 描述的是目标架构：`backend/facade/contracts.py`、薄 presentation、选择性测试、tach import boundary。

但 `products/feature_flags` 仍能看到迁移中的现实状态：

- backend 代码已经在 product 目录下。
- model 放在 `products/feature_flags/backend/models/`。
- API 层仍然很厚，`backend/api/feature_flag.py` 集中了大量 serializer、permission、activity log、scope、query、mutation 逻辑。
- 它还会 import 其他产品的 models，例如 cohorts、experiments、dashboards、surveys。

这正是学习价值：大型开源项目通常不是“架构文档里的理想形态”，而是理想形态和历史包袱并存。读的时候要区分：

- 目标原则：facade、contract、薄 presentation、product boundary。
- 当前实现：许多产品还在迁移中，边界并不总是干净。

## 5. 第一天结束时应该产出的东西

不要以“读了多少文件”衡量进度。第一天最好产出三张小图或三段文字：

1. Feature Flags 的前端入口图：
   `manifest.tsx -> route -> scene/url helper -> legacy frontend scene`
2. Feature Flags 的后端 API 图：
   `routes.py -> FeatureFlagViewSet -> serializer/action -> model/cache/activity log`
3. Feature Flags 的数据路径假设：
   `flag config in Postgres -> cache projection in Redis -> SDK/local evaluation -> event analytics`

如果这三段能说清楚，再进入 product analytics、HogQL、ClickHouse、Node ingestion。

## 6. 第二天再读分析查询和 ingestion

完成 Feature Flags 后，再转向两条更难的路径。

分析查询：

```bash
rg "HogQL|QueryRunner|ClickHouse" posthog/hogql posthog/hogql_queries frontend/src/queries -n
```

事件写入：

```bash
find nodejs/src/ingestion -maxdepth 3 -type f | sort | head -160
rg "IngestionConsumer|subpipeline|ClickHouse|Kafka" nodejs/src/ingestion -n
```

这里建议先画数据流，不要急着改代码：

```text
SDK/capture
  -> Kafka/Redpanda
  -> nodejs ingestion consumer
  -> ClickHouse/Postgres/Redis
  -> HogQL query runner
  -> insight UI
```

## 完成标准

第一天结束时，不要求读懂所有细节。只要能说清楚下面三条就够：

- Feature Flags 的 frontend 入口如何连到产品导航和 route。
- Feature Flags 的 backend API 如何从 `routes.py` 进入 viewset。
- Feature Flags 的 flag config 如何从 Postgres 走向 cache / local evaluation。
