# 01. Product Boundary

Feature Flags 是一个已经迁入 `products/` 的 product vertical slice。

```text
products/feature_flags/
  manifest.tsx
  package.json
  product.yaml
  backend/
  frontend/
  mcp/
  skills/
```

这说明 PostHog 的产品边界不是只围绕 Django app，而是围绕“这个产品拥有的一切”：后端、前端、MCP tools、agent skills、包配置和产品 manifest。

## 先运行

```bash
cd /tmp/posthog-source
find products/feature_flags -maxdepth 3 -type f | sort | head -120
```

## 观察点

- `backend/` 是真实 Django app。
- `frontend/` 目前主要放 feature flag templates，不是全部 Feature Flags UI。
- `mcp/` 说明这个产品还给 AI/MCP 场景暴露工具界面。
- `skills/` 说明产品知识也被组织到产品目录下。

## 关键结论

PostHog 的 product slice 是 ownership boundary，不只是代码分层。一个产品能拥有运行时代码、前端入口、开发工具、AI tool、技能文档等。

