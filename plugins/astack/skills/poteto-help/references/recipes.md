# 值得复用的提示词

替换为真实路径、技能和完成检查。口语化表达也有效。

## 理解

- `/poteto-mode 阅读 <thread>。用你自己的话，以平实英语复述根本问题。`
- `/in-your-own-words <long or messy ask>`
- `/sharpen <the prompt you're about to send>`
- `/poteto-mode 调查为什么出现 <symptom>。告诉我已知事实、使用的数据，以及你认为最可能的假设。暂时不要改任何代码。`
- `用 /how 理解 <subsystem>。然后用 /why 找出它最近为什么出问题。`
- `/recall 我上周关于 <topic> 的工作，然后阅读 <issue>。`
- `/teach 向我解释你为什么采用这种实现，而不是 <other way>。你做了哪些取舍？`
- `/poteto-mode 接手这个分支。阅读决策日志，找出已完成的内容并继续。不要重做已完成的工作。`

## 构建

- Bug：`/poteto-mode <symptom>。先复现，再修复和验证。`
- 应用中的 bug：`/poteto-mode 用 /verify-<app> 复现这个问题。如果在 main 上也能复现，就修复它，并给我看视频证据。`
- 有低成本测试的 bug：`/poteto-mode 先复现 <bug>。如果有低成本测试路径，就用 /tdd 处理。然后修复并重新运行。`
- 功能：`/poteto-mode 添加 <behavior>。<current output> 必须保持逐字节一致。两者都要验证。`
- 重构：`/poteto-mode 将 <code> 移到一个模块中，行为完全不变。先记录当前输出，再证明改动后没有变化。`
- 性能：`/poteto-mode <operation> 在 <fixture> 上耗时 <time>。追踪它，修复测量确认的原因，展示前后对比。`

## 设计与计划

- `/poteto-mode 为 <feature> 制作几种方案的原型。提供截图或视频供我比较。`
- `/poteto-mode 我们需要 <feature>。先用 /architect 处理，通过原型回答未决问题。继续前让我审核。`
- `/poteto-mode 先写一篇我会如何使用 <new package> 的教程。然后用 /teach 解释它为什么优于当前方案。`
- `请 /arena 对这个聊天及我们的做法提供第二意见。`
- `/poteto-mode 将这个设计转成计划。拆成小而可验证的 PR，每个 PR 都有自己的验证步骤。`
- `/poteto-mode 规划从 <library> 到 <target> 的迁移。拆成小而可验证的 PR。结果必须与原版完全一致，包括 bug。`

## 审核与交付

- `/interrogate 审核整个分支，保持怀疑。暂时不要修改任何内容。除非是真实 bug 或回归，否则不要挑细枝末节。` 同时阅读 Dropped 列表。
- `/create-formal-verification-skill 证明 <module> 中的 <property> 成立，即使 <steps> 交错执行或重试。` 这些代码发生合并或重构后：`/maintain-formal-verification-skill`。
- `/swarm 根据各自的检查脚本，检查 <dir> 下的每个包。每个包一个 worker。汇总成一份报告。`
- `/poteto-mode 创建 PR。使用小而有序的 commit，将证据放进描述。`
- `/poteto-mode 持续照看这个 PR，让它通过检查。` 如果只查状态：`/poteto-mode 检查 PR <number>。还有什么未完成？`
- `/poteto-mode 合入这组 stacked PR。`

## 离开与回来

- `/poteto-mode 我要睡觉了。从 <base> 新建 worktree，完成 <goal>。完成意味着 <checks>。记录决策日志。提交前不用问我。用 /loop 持续推进直到完成。如果过了几个小时你确实仍被卡住，就停止并写明原因。`
- `/show-me-your-work 让我了解你昨晚做了什么。` 先阅读其中的 Attention 部分。
- `/ketchup` 帮你了解本次聊天自上次发言以来的进展，并列出所有等待你决定的事项。
- `/poteto-mode 对这个队列执行 full autopilot。每项工作彼此独立。`
- `/poteto-mode 自动推进这些改动，但不要合并。我会自己合入。`
- `/reflect 记录我们学到的内容，避免下次运行重蹈覆辙。` 只批准那些会改变未来决策的修改。
- `/bro` 用平实语言复述上一条回复。
