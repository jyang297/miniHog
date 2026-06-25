# 03. Backend API

Feature Flags 后端入口先看两个文件：

```bash
cd /tmp/posthog-source
sed -n '1,120p' products/feature_flags/backend/apps.py
sed -n '1,180p' products/feature_flags/backend/routes.py
```

## Django app

`FeatureFlagsConfig` 的关键配置：

```text
name = products.feature_flags.backend
label = feature_flags
```

`ready()` 里显式 import：

```text
activity_logging
flags_cache
local_evaluation
```

这是为了接上 signal receiver。以前这些副作用可能通过 viewset import 发生，但 lazy API router 后，Celery、Temporal、migrate、shell 等进程未必会 import viewset，所以必须在 app 启动时接线。

## API routes

`routes.py` 注册：

```text
root:
  feature_flag -> LegacyFeatureFlagViewSet

projects:
  feature_flags -> FeatureFlagViewSet
  scheduled_changes -> ScheduledChangeViewSet
  flag_value -> FlagValueViewSet

organizations:
  feature_flags -> OrganizationFeatureFlagView
```

## 厚 API 层

核心文件：

```text
products/feature_flags/backend/api/feature_flag.py
```

快速定位：

```bash
rg "class FeatureFlagSerializer|class FeatureFlagViewSet|def create\\(|def list\\(|@action" \
  products/feature_flags/backend/api/feature_flag.py -n
```

这个文件包含 serializer、viewset、权限、scope、activity log、encrypted payload、bulk 操作、dashboard action 等大量逻辑。

## 关键结论

Feature Flags 已经有 product 目录边界，但 API 层还不是理想的 thin presentation。它仍是迁移中的厚 viewset，这是大型系统渐进架构改造的真实状态。

