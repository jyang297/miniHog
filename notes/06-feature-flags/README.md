# 06. Feature Flags

这个目录把 Feature Flags 深读拆成更适合学习的短章节。建议每次只读一节，然后打开对应源码验证。

## 学习顺序

1. [01-product-boundary.md](01-product-boundary.md)  
   看 Feature Flags 在 `products/` 里的产品边界。
2. [02-frontend-entry.md](02-frontend-entry.md)  
   看 `manifest.tsx`、URL helper、route 和旧前端 scene 的关系。
3. [03-backend-api.md](03-backend-api.md)  
   看 Django app、`routes.py`、`FeatureFlagViewSet`。
4. [04-model-and-cache.md](04-model-and-cache.md)  
   看 `FeatureFlag` model、Redis cache、flags service cache。
5. [05-local-evaluation.md](05-local-evaluation.md)  
   看 SDK local evaluation 为什么需要独立数据投影。
6. [06-tests-and-exercises.md](06-tests-and-exercises.md)  
   用测试和练习确认自己真的读懂。

## 源码目录

```text
/tmp/posthog-source/products/feature_flags
```

## 本主题最终要回答的问题

- Feature Flags 的前端入口在哪里？
- 后端 API 是怎么注册到 PostHog 主路由里的？
- `FeatureFlag` 的核心数据结构是什么？
- flag 更新后，缓存和 SDK local evaluation 如何刷新？
- 这个产品哪些地方已经符合 product slice，哪些地方还在迁移中？

