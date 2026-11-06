---
name: principle-migrate-callers-then-delete-legacy-apis
description: "重构并替换旧 API 时，判断调用者能否同批迁移，以及何时需要评估兼容影响并由用户确认。"
disable-model-invocation: true
---

# Migrate Callers Then Delete Legacy APIs

- 更新测试，使其断言新契约，并删除仅保护重构前实现细节的测试

简化或重构 API 时，按 [Refactoring 第 5 步](../poteto-mode/playbooks/refactoring.md) 判断。已验证可同批切换的内部调用者可直接迁移并删除旧 API。对外接口或涉及门店多版本兼容时，先评估影响，由用户确认迁移方案后实施。
