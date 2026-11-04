---
name: principle-separate-before-serializing-shared-state
description: "并发参与者可能写入同一个文件、分支、键或状态对象时使用。先消除共享；只有共享写入确属不变量要求时，才通过结构强制串行化。"
disable-model-invocation: true
---

# Separate Before Serializing Shared State

并发参与者可能共享可变状态时，先问它们是否需要同一个可变对象。如果不需要，就消除共享。如果共享确实必要，用结构强制串行化，例如 Lockfile、顺序阶段或独占所有权。指令与惯例不是并发控制。

**原因：** 对共享状态的并发写入会产生间歇性的竞争条件，难以复现，调试成本高。

**做法：**
1. **识别共享可变状态**，例如双方都读写的文件、都推送的分支、都定义和使用的 API。
2. **默认消除共享写入目标。** 问：这些参与者需要同一个权威对象，还是各自在发布独立事实？为每个参与者分配自己拥有的文件、键、分支或状态目录，只在读取或汇报边界合并。两个执行者把各自的 `lastX` 字段写入同一个 `state.json`，仍然是共享修改。`indexer-state.json` 加 `metrics-state.json` 则不是。
3. **只有单一共享写入目标确属不变量要求时，才用结构串行化访问**，例如 Lockfile、顺序阶段、单写入者 Actor 或原子 Compare-and-swap。将“我们需要锁”视为需要检查的设计异味，而不是默认答案。
