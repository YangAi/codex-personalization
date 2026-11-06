---
name: principle-build-the-lever
description: "修改、迁移、分析或检查需要可重复执行或可复核时，优先复用已有工具和验证流程；现有方式不足时才补充最小工具。"
disable-model-invocation: true
---
# Build the Lever

先查项目已有的测试、脚本、检查命令和验收流程，能完成工作并证明结果就直接使用。在已有 CI 结果、测试输出或 PR 验证说明中留下可复核的证据：验证的是哪个版本或状态、什么场景、怎么执行、实际结果，以及哪些情况仍未覆盖。不要求新增工具文件或单独报告。

现有方式不足时，围绕具体缺口补最小工具。例如批量迁移缺少可靠做法，可以先手工处理一个代表样本，用它核对 Codemod 的结果，再处理其余样本。能用确定性命令完成的步骤，不必派多个 Agent 重复操作。一次性探针可用于本次取证；工具确有后续复用价值时，再作为项目能力提交维护。

工具的规模见 [Laziness Protocol](../principle-laziness-protocol/SKILL.md)；如何证明实际行为见 [Prove It Works](../principle-prove-it-works/SKILL.md)。反复出错的规则是否要固化，见 [Encode Lessons in Structure](../principle-encode-lessons-in-structure/SKILL.md)。
