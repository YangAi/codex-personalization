---
name: no-comments
description: "派发 Comment Sicko，修复接受的发现，并为注释声称的约束提出可执行的编码方案。"
disable-model-invocation: true
---

# No comments

派发 Comment Sicko。处理接受的发现。

尊重 Comment Sicko 的新鲜视角。

## 范围

使用调用者指定的文件或 diff。否则，使用当前相对基准分支的 diff，包括工作区；基准分支默认为 `main`。

## 步骤

1. 派发 `Task`，设置 `subagent_type: "comment-sicko"`，传入范围。按照 **poteto-mode** 技能的 Subagents 一节，为每个 Subagent 选择适合任务的推理等级以及快速或标准速度。不要重述它的规则。
2. 检查其报告和 diff。拒绝应用代码编辑、越界、受例外保护的删除、错误陈述的 `MUST KILL` 理由，以及将有意保留的代码视为有罪的问题标记。针对我们自己代码中意外行为的结构重塑标记，仍应处理。不要恢复这些注释。只有证明注释涉及我们无法改变的事项，才能保留。审计遗漏的范围内 lint 与 TypeScript 抑制。涉及正确性或安全性的抑制，仍属于应处理的 `MUST KILL`。只有具备准确的例外和范围内证据，才恢复删除。在接受依据薄弱的 `IMPORTANT` 或 `do not remove` 注释删除或保留决定前，对其符号运行 `/how` 或 `/why`。删除决定存在歧义时，不恢复。保留理由被驳倒或仍有歧义时，删除。对于被拒绝的报告，回退并重跑一次，指出失败原因。第二次仍被拒绝时，将问题报告为未解决，并让 `/no-comments` 失败。
3. 对简单且已接受的问题，直接删除死路径、去掉参数，或使用真正的 API 修复。如果任何修复需要结构设计，对接受的问题集合及周边代码运行一次 `/architect`。停在草图阶段。Architect 负责设计结构，第 4 步负责实现。
4. 在范围内实现最小根因修复，移除所有已指出的变通做法。如果根因在范围外，落地范围内最小修复，将其余问题报告为未解决。**principle-fix-root-causes** 和 **principle-redesign-from-first-principles** 技能只指导意图；两者都不授权扩大边界或修复范围外实例。绝不外挂症状保护。
5. 约束注释会说 `do not remove`、`do not change wording` 或 `talk to X before changing`。保留涉及我们无法改变事项的注释。提出范围内成本最低的类型、运行时、测试或 CI lint 方案。等待交互式批准。无人值守和 eval 要求调用者预先批准。获批则先编码约束，再删除注释；否则删除注释，将约束报告为尚未强制执行，并勾勒范围外工作。
6. 报告删除数量、恢复的注释、重跑情况、architect 草图、修复、提出的编码方案、已编码约束、未强制执行的约束，以及其他未完成工作。
