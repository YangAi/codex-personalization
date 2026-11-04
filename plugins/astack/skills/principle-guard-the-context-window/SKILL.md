---
name: principle-guard-the-context-window
description: "上下文逐渐填满时使用，例如大量输出、长文件、重复读取和并行规划。把大块工作交给 Subagent；主线程保留摘要，不保留原始大块内容。"
disable-model-invocation: true
---

# Guard the Context Window

**原因：** 上下文溢出会降低推理质量，产生压缩失真，并使进展停滞。

**做法：**
- **控制阶段大小并限制范围。** 限制每阶段涉及的文件数量，设定轮次预算，计入机制成本。
