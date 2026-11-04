---
name: principle-migrate-callers-then-delete-legacy-apis
description: "在旧调用方仍存在时引入新内部 API 的场景中使用。同批迁移调用方并删除旧 API，不保留兼容层。"
disable-model-invocation: true
---

# Migrate Callers Then Delete Legacy APIs

- 更新测试，使其断言新契约，并删除仅保护重构前实现细节的测试

**适用条件：**
- 没有外部用户依赖向后兼容
- 项目能够承受协调实施的破坏性变更
- 新 API 属于简化或重构工作的一部分
