# 02. Frontend Entry

先读：

```bash
cd /tmp/posthog-source
sed -n '1,220p' products/feature_flags/manifest.tsx
```

`manifest.tsx` 里有四类入口：

```text
scenes:
  FeatureFlagTemplates

routes:
  /feature_flags/templates

urls:
  featureFlag(id)
  featureFlags(tab)
  featureFlagTemplates()
  featureFlagNew(...)

treeItemsProducts:
  Feature flags
```

## 重要观察

`manifest.tsx` 并不等于完整 UI。Feature Flags 的 templates 页面在 `products/feature_flags/frontend/`，但主要 Feature Flags 页面仍然通过 legacy scene key 指向旧前端：

```text
sceneKey: FeatureFlags
sceneKeys: FeatureFlags, FeatureFlag
```

这说明 PostHog 在迁移中允许新 product manifest 和旧 `frontend/src` scene 共存。

## 追踪命令

```bash
rg "FeatureFlags|FeatureFlag|featureFlagNew|/feature_flags/new" products/feature_flags frontend/src -n
```

## 你要回答

- 新建 feature flag 的 URL helper 在哪里？
- `/feature_flags/templates` 是新产品目录里的 scene，还是旧前端 scene？
- `Feature flags` 在产品导航树里如何声明？

