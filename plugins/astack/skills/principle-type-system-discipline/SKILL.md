---
name: principle-type-system-discipline
description: "设计类型、审查函数签名，或使用任何静态类型语言编写代码时使用。让非法状态无法表达，为具有语义的基础类型附加身份标记，在边界解析外部数据，穷尽变体，并从权威 Schema 派生类型。"
disable-model-invocation: true
---

# Type System Discipline

让编译器拒绝不可能状态、含义不匹配的基础类型，以及未处理的变体。优先通过定义消除错误和特殊情况，而不是增加越来越多的处理器。TypeScript 语法见 `typescript-best-practices` 技能。

- **为具有语义的基础类型附加身份标记。** `UserId` 和 `OrderId` 底层都是字符串，但不应可以互换。为它们分别定义类型，例如 TypeScript 中的 Branded Intersection，或其他语言中的 Newtype。创建时校验一次，下游信任类型。如果两个参数使用相同基础类型，但含义不同，就给它们附加身份标记。
- **外部数据在解析前没有类型。** 例如 RPC Payload、JSON、IPC 消息、CLI 参数、配置文件、环境变量和数据库行。每个边界都设置解析函数，把非结构化输入转成类型化模型。**boundary-discipline** 原则技能说明校验应放在哪里。
- **从权威 Schema 派生类型。** 当 Protocol Buffer、OpenAPI 规格、GraphQL Schema、数据库迁移、Design Token 文件或其他文件拥有某种数据形态时，从它派生，不要手工维护平行类型。见 **encode-lessons-in-structure** 原则技能。
