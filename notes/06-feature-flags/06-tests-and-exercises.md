# 06. Tests And Exercises

测试不要从第一行读到最后一行。Feature Flags 测试很多，按主题搜。

## 测试入口

```bash
cd /tmp/posthog-source
find products/feature_flags/backend/test -maxdepth 1 -type f | sort
find products/feature_flags/backend/api/test -maxdepth 1 -type f | sort | head
```

## 推荐先读

- `products/feature_flags/backend/test/test_local_evaluation.py`
- `products/feature_flags/backend/test/test_flags_cache.py`
- `products/feature_flags/backend/test/test_flags_cache_messages.py`
- `products/feature_flags/backend/test/test_feature_flag_manager.py`
- `products/feature_flags/backend/api/test/test_feature_flag.py`

## 搜具体场景

```bash
rg "encrypted|cohort|payload|local evaluation|bulk|version|delete|cache" \
  products/feature_flags/backend/api/test/test_feature_flag.py -n
```

## 练习 1：画 API 路径

写出：

```text
routes.py
  -> FeatureFlagViewSet
  -> FeatureFlagSerializer
  -> FeatureFlag model
  -> Postgres
```

补充每一步对应的真实文件。

## 练习 2：画缓存路径

写出：

```text
FeatureFlag save/delete
  -> signal
  -> transaction.on_commit
  -> Redis/Celery/Kafka
  -> service/local evaluation cache
```

说明哪些文件负责 signal，哪些文件负责 cache 更新。

## 练习 3：判断迁移状态

回答：

- 哪些部分已经符合 product vertical slice？
- 哪些部分还不是 thin presentation？
- 当前代码有没有 facade + contract？
- 这个产品为什么适合观察大型项目迁移？

## 完成标准

你能不用看笔记说清楚这三件事，就可以进入下一个主题：

- Feature Flags 的 frontend/backend 入口。
- Feature Flags 的 model/cache/local evaluation 路径。
- Feature Flags 在 PostHog 架构迁移中的位置。

