---
name: principle-redesign-from-first-principles
description: "将新需求整合进现有设计时使用。"
disable-model-invocation: true
---

# Redesign From First Principles

整合改动时，不要把它硬接到现有设计上。重新设计时，视该需求为从一开始就存在的基础假设。

- 读取所有受影响文件，理解当前设计
- 问：“如果带着这个新需求从头编写，我们会构建什么？”
- 将改动传播到每处引用，包括类型、文档、示例和设计理由章节
- 考虑完整的重新设计，然后以增量方式交付

这是在向现有设计整合改动时，保留未来选择价值的方法。
