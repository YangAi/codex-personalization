---
name: typescript-best-practices
description: "用于编写或审查 TypeScript 类型、边界和实现。仅读文件定位符号或修改非代码文字时不触发。"
paths: ["**/*.ts", "**/*.tsx"]
---

# TypeScript best practices

涉及类型约束时，读取 [Type System Discipline](../principle-type-system-discipline/SKILL.md) 的相关规则。按本次实际改动使用下面的规范，不为补齐清单改写无关代码。

| 规则 | 摘要 |
|------|---------|
| 可辨识联合 | 用 `kind` 字面量判别字段建模变体，让不可能状态无法表达。不要用一堆可选字段拼成对象。 |
| 品牌类型 | 用 `& { readonly __brand: "X" }` 为基础类型加品牌，避免混用。在边界验证一次。品牌来自真正验证的类型守卫（`input is AgentId`），绝不来自 `as`。 |
| 构造式建模 | 设计结构，使非法值无法构造。非空用 `[T, ...T[]]`，偶数长度用 `[T, T][]`，区间用 `start` 加 `duration`。不是运行时保护，也不是寄希望于精化类型。 |
| 最简单的全定义类型 | 只要所有操作对每个有效输入都有定义，就保留 `T[]`。加强为 `NonEmpty<T>` 的条件是：宽松类型迫使你使用 `!`、类型转换或‘本不该发生’的 throw。 |
| 优先 `unknown` 而非 `any` | 外部数据是 `unknown`。 |
| schema 先于守卫 | 手写逐属性类型守卫前，先使用仓库的运行时 schema 库，并由 schema 推导类型，例如 `z.infer`。 |
| 不使用 `as` 转换 | 每个 `as` 都是潜在运行时崩溃。只有验证之后才转换。 |
| 类型收窄顺序 | 判别字段 switch > `in` 运算符 > `typeof`/`instanceof` > 用户定义类型守卫 > `as`。 |
| 类型守卫 | 必须验证其声称的事实。说谎的守卫比 `as` 更糟，因为 bug 藏在声称安全的名字后面。命名为 `isX` 或 `hasX`。 |
| 穷尽性 | 在 default 分支内联 `const _exhaustive: never = x;`，让新增变体时编译器报错。 |
| 优先 `satisfies` 而非 `as` | 验证值，同时不拓宽字面量类型。 |
| 边界验证 | 在数据进入边界的位置解析为具名领域类型。`Record<string, unknown>`（无论写成什么形式）到解析处为止。后续复用类型或解析器实际保证且仍有效的条件。参见 [Boundary Discipline](../principle-boundary-discipline/SKILL.md)。 |
| 从 schema 派生类型 | 声明新接口前，先考虑 `Pick`/`Omit`/`Parameters`/`ReturnType`/`Awaited`/`typeof`。 |
| 对象参数 | 传对象，不用位置参数，让参数次序通过命名自解释。热点路径跳过此规则（逐帧渲染、分词器、解析器）。 |
| 真实测试 | 能实际运行的内容就不要 mock。优先使用框架真实的测试原语，包含泄漏 / 可释放资源检查，并在运行中的构建里验证 UI。只 mock 无法在本地运行的内容。 |
| 结构化遥测 | 优先使用结构化日志诊断，提供足够上下文，让人能从一个 ID 开始排障。交付代码中不使用 `console.log`。 |

示例：`references/patterns.md`。
