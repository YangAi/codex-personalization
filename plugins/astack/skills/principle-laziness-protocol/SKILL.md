---
name: principle-laziness-protocol
description: "重构、评估 Diff 大小，或想增加抽象、层次、跨层信号传递时使用。优先删除，并选择能够解决问题的最小改动。"
disable-model-invocation: true
---

# Laziness Protocol

- **集中决定。** 不在多个位置重复作同一个选择。将它放在一个事实来源中，用简单标记传递结果。
- **最小化 Diff。** 做能够解决问题的最小改动。更少的代码行胜过“优雅”的样板代码。
