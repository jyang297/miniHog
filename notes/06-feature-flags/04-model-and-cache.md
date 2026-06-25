# 04. Model And Cache

核心 model：

```bash
cd /tmp/posthog-source
sed -n '1,220p' products/feature_flags/backend/models/feature_flag.py
```

## 核心字段

- `key`：SDK 使用的 flag key。
- `filters`：JSONField，存 rollout、properties、cohort、payload、variants 等规则。
- `team`：项目/团队归属。
- `active`、`deleted`：启用和软删除。
- `version`：版本。
- `is_remote_configuration`、`has_encrypted_payloads`：remote config 和加密 payload。
- `evaluation_runtime`：server/client/all。
- `bucketing_identifier`：distinct_id/device_id。
- `last_called_at`：最近调用时间。

## 模型侧 Redis cache

在 `models/feature_flag.py` 里：

```text
set_feature_flags_for_team_in_cache(project_id)
  -> get_feature_flags(project_id)
  -> serialize_feature_flags(...)
  -> write_flags_to_cache("team_feature_flags_<project_id>", ...)
```

这是一条管理面快速读取路径。

## feature-flags service cache

另一个核心文件：

```bash
sed -n '1020,1125p' products/feature_flags/backend/flags_cache.py
```

这里有多类 signal：

- `FeatureFlag` save/delete 后刷新 cache。
- `Team` 创建时 warm cache。
- `Team` 删除时 clear cache。
- `FeatureFlagEvaluationContext` 变化时刷新。
- `Cohort` 变化时刷新 service cache。

## 变更传播

```text
FeatureFlag/Cohort/EvaluationContext change
  -> transaction.on_commit(...)
  -> Celery task and/or Kafka invalidation
  -> update flags cache
  -> SDK or feature-flags service gets fresh definitions
```

## 关键结论

不要把 Feature Flags 的缓存理解成一个 Redis key。它有管理面读取 cache，也有 service/local evaluation 需要的数据投影和 invalidation 路径。

