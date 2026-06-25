# 05. Local Evaluation

local evaluation 的目标：让 SDK 拿到一批可本地判断的 flag definitions，避免每次判断 feature flag 都请求 Django 或数据库。

核心文件：

```text
products/feature_flags/backend/local_evaluation.py
```

## 先定位函数

```bash
cd /tmp/posthog-source
rg "get_flags_response_for_local_evaluation|_get_flags_response_for_local_evaluation_batch|post_save|post_delete" \
  products/feature_flags/backend/local_evaluation.py -n
```

## 关键函数

```text
get_flags_response_for_local_evaluation(team, include_cohorts)
_get_flags_response_for_local_evaluation(team, include_cohorts)
_get_flags_response_for_local_evaluation_batch(teams, include_cohorts)
```

`_get_flags_response_for_local_evaluation_batch` 做的事：

- 批量加载 team 的 flags。
- 排除 encrypted payload flags 和 survey internal flags。
- 找出 filters 里引用的 cohort IDs。
- 加载 cohort 和 nested cohort dependency。
- 加载 group type mappings。
- 用 `MinimalFeatureFlagSerializer` 生成 SDK 可消费的数据。
- 可选地把简单 cohort filter 转换成更易本地评估的形式。

## 数据路径

```text
Postgres flag config
  -> local_evaluation.py builds SDK projection
  -> cache / hypercache
  -> SDK downloads definitions
  -> SDK evaluates locally
```

## 关键结论

管理 UI 需要的是可编辑、可展示的完整 flag 数据；SDK local evaluation 需要的是紧凑、稳定、可快速判断的数据投影。它们不是同一种数据形态。

