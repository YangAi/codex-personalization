---
name: poteto-help
description: 引导用户完成 pstack 设置、使用 /poteto-mode，并为任务选择技能、playbook 或原则。输入 /poteto-help 并附上问题。
disable-model-invocation: true
---

# Poteto help

在 Codex 中，执行前先读取[Codex 宿主说明](../../docs/harness/codex.md)，按其中的工具、模型、权限和路径映射执行本技能。

回答用户关于 pstack 的问题，提供一段他们可以发送的提示词，并链接到答案来源文件。对于求助问题，不要开始执行工作。用户问的是怎么做，而运行 pstack 会实际消耗 token，因此让用户自行发送提示词。

要求执行工作的消息，例如“用 pstack 修复这个 bug”，不是求助问题。读取 [`poteto-mode`](../poteto-mode/SKILL.md)，按它执行工作，并提一次 Custom Mode 可以让它持续启用。

本文件将问题映射到包含答案的技能和指南页面。具体细节由那些文件负责。引用前先读取所路由到的文件；它与本映射有冲突时，以它为准。这里的链接指向已安装插件内部，用户可能无法打开，因此向用户提供文件的公开版本：`https://github.com/cursor/plugins/blob/main/pstack/` 后接文件路径。

## 确认用户需要什么

根据消息和对话推断需求。已明确场景的问题，例如“哪个技能可以审核 PR？”，直接进入对应部分。如果需求仍不明确，用以下选项问一个多选一问题，然后只回答用户所选部分：

- 完成设置
- 使用 `/poteto-mode` 开始任务
- 为某个场景选择技能
- 修正出错的运行
- 将 pstack 变成适合自己的工具

检查会改变答案的状态，仅在它确实影响答案时提及：

- 没有 `~/.cursor/rules/pstack-models.mdc`，表示该用户尚未运行 `/setup-pstack`，因此每个角色都使用默认模型。
- 项目中没有 `verify-*` 技能或其他应用操作工具，表示 Agent 没有通过脚本驱动应用的方式。当问题涉及如何证明改动有效时，提及 `/create-verification-skill`。
- 项目中没有形式化验证技能，表示没有性质被检查到测试所能覆盖的范围之外。当问题涉及竞态、不变量或其他测试很少触及的情况时，提及 `/create-formal-verification-skill`。如果已有此类技能，而它覆盖的代码在其记录的最近同步 commit 之后发生了变化，则在问题涉及这些代码时提及 `/maintain-formal-verification-skill`。

如果缺少模型规则，而且这会影响答案，询问用户是否现在为每个角色选择模型和推理预算。用户刚开始使用、问题涉及设置或成本，或答案依赖实际运行哪些模型时，这件事会影响答案。每个聊天最多问一次。如果需求也不明确，将两个问题一起问。提供两个选择：

- 现在设置：给出可输入的 `/setup-pstack`，同时回答用户的问题。
- 以后设置：回答用户的问题，并补充一句：在运行 `/setup-pstack` 前，各角色继续使用默认模型。

## 完成设置

1. 在聊天中使用 `/add-plugin pstack` 安装，或从侧栏的 Customize 安装。
2. 运行 [`/setup-pstack`](../setup-pstack/SKILL.md)。它会询问推理预算，为每个角色映射模型，并写入规则。规则应用于新聊天。随后，它会分别提议一次为项目生成验证技能和形式化验证技能，除非项目已经有相应技能。
3. 用 `/poteto-mode`、一个目标和一项能判定通过或失败的检查，开始真实任务。

用户调用技能之前，安装不会改变任何内容。只有 `/setup-pstack` 会根据用户的自然语言加载。[README](../../README.md) 和[指南第 1 页](../../docs/guide/01-setup.md) 提供了细节。按照 [`references/prompting.md`](references/prompting.md)，提议一起组织第一条提示词。

如果用户担心成本，说明 token 花在什么地方，以及如何减少开销。pstack 会在子 Agent 和审核面板上消耗额外 token。重新运行 `/setup-pstack`，选择较小预算或更便宜的模型。角色设为 `auto` 或 `inherit-parent` 时，会使用聊天的模型运行；聊天使用 Auto 或更便宜模型时，这样可以节省 token。缩短面板列表会减少子 Agent 数量，每个列表项对应一个子 Agent。将 `/poteto-mode` 留给需要严谨处理的工作。

pstack 为 Cursor 构建，也可以在 Claude Code 中通过 `/plugin marketplace add cursor/plugins`，然后 `/plugin install pstack@cursor-plugins` 安装。在那里，每个命令都带有 `pstack:` 前缀，例如 `/pstack:poteto-mode`。[Claude Code 适配器](../../docs/harness/claude-code.md) 映射了 Cursor 中的名称；需要 Cursor 专有功能的步骤，例如 Bugbot 或 Automations，会被跳过，并用一句话说明。

其他工具可以读取这些技能，因为它们使用 Agent Skills 格式。但大多数工作流技能，包括 `/poteto-mode`、`/how`、`/why` 和 `/teach`，都会按角色模型配置启动 Cursor 子 Agent；Custom Modes 和 `/loop` 也属于 Cursor 功能，因此这些部分在其他工具中可能无法工作。

## 使用 `/poteto-mode` 开始任务

`/poteto-mode` 将任务匹配到一个 playbook，把 playbook 的步骤复制到待办列表，再按步骤需要运行其他技能。跳过的步骤仍留在列表中，标为 `skip: <reason>`。好的提示词说明目标，以及如何判断完成。它不罗列技能，因为手工编排的顺序容易遗漏或重排 playbook 原本会保留的步骤。在帮助组织提示词之前，读取 [`references/prompting.md`](references/prompting.md)。[指南第 2 页](../../docs/guide/02-poteto-mode.md) 提供了示例。

`/poteto-mode` 是否持续启用，取决于用户如何启动它：

- 对 `/poteto-mode` 按 Enter，会将技能附加到一条消息上。随着聊天继续，它的影响会逐渐减弱。
- Mac 上按 Option+Enter，Windows 上按 Alt+Enter，或在技能条目中选择 Use as Mode，会将其设为 Custom Mode。它会在每一轮持续留在上下文中，直到用户退出该模式，同时不会介入随意聊天的轮次。
- Cursor 文档列出了 Agents Window 和 CLI 中的 Custom Modes。在其他位置，每个新任务都用 `/poteto-mode` 开始。

涉及此问题时，链接 [Cursor 的技能文档](https://cursor.com/docs/skills)。聊天中途说“新任务”，会让该模式重新匹配一个 playbook。`/poteto-mode` 已经为其 playbook 步骤启动的子 Agent 使用 `poteto-agent`。如果希望自己启动的子 Agent 具有相同风格，启动时设置 `subagent_type: "poteto-agent"`。

## 选择技能

默认答案是 `/poteto-mode`，它会在步骤需要时运行大多数其他技能。当用户希望某方面比 playbook 提供的更多或更少时，直接指定技能。推荐前先读取该技能，并提供一条示例提示词。

| 用户希望 | 技能 |
|---|---|
| 严谨地完成任何非简单任务 | [`/poteto-mode`](../poteto-mode/SKILL.md) |
| 在开始前确认 Agent 理解了目标和问题 | [`/in-your-own-words`](../in-your-own-words/SKILL.md) |
| 发送前将提示词改得更深入，而非更冗长：加入顶尖专业人士会补充的内容、他们的原始资料和方法，以及外部检查。它返回提示词，不执行任务 | [`/sharpen`](../sharpen/SKILL.md) |
| 了解代码现在如何工作，或新代码应该放在哪里 | [`/how`](../how/SKILL.md) |
| 了解代码为什么这样设计，或某个数字从何而来 | [`/why`](../why/SKILL.md) |
| 用平实语言理解某项改动或子系统 | [`/teach`](../teach/SKILL.md) |
| 回顾自己最近在某个主题上的工作 | [`/recall`](../recall/SKILL.md) |
| 用平实语言和小型图示了解本次聊天自上次发言以来的变化，列出所有等待自己决定的事项，并仅凭这条回复就能作出决定 | [`/ketchup`](../ketchup/SKILL.md) |
| 像 `/ketchup` 一样了解进展，但使用带字幕的简短幻灯片视频，并在视频下方以文字列出待决定事项 | [`/ketchup-video`](../ketchup-video/SKILL.md) |
| 了解一个小 diff 可能破坏哪些范围外的内容 | [`/blast-radius`](../blast-radius/SKILL.md) |
| 在编写跨越函数边界的代码前，确定类型和模块结构 | [`/architect`](../architect/SKILL.md) |
| 对同一份任务说明进行多次尝试，并合并成最佳版本 | [`/arena`](../arena/SKILL.md) |
| 以 cloud agents 按切片并行检查，或让 worker 竞赛 | [`/swarm`](../swarm/SKILL.md) |
| 让不同模型审核 diff，并尝试找出使它失败的情况 | [`/interrogate`](../interrogate/SKILL.md) |
| 在有低成本本地测试时，以测试先行的方式修复 bug | [`/tdd`](../tdd/SKILL.md) |
| 将 TypeScript 规则应用到 `.ts` 或 `.tsx` 工作中 | [`/typescript-best-practices`](../typescript-best-practices/SKILL.md) |
| 修改手写源码后，核对受影响的注释 | [`/no-comments`](../no-comments/SKILL.md) |
| 去除文章中明显的 AI 写作痕迹 | [`/unslop`](../unslop/SKILL.md) |
| 按标准编写文档、RFC、README、PR 描述或 commit 消息 | [`/technical-writing`](../technical-writing/SKILL.md) |
| 用平实语言重新听一遍上一条回复 | [`/bro`](../bro/SKILL.md) |
| 为 Agent 提供通过脚本驱动应用并证明行为的方法 | [`/create-verification-skill`](../create-verification-skill/SKILL.md) |
| 让验证技能及其功能地图重新与应用一致 | [`/maintain-verification-skill`](../maintain-verification-skill/SKILL.md) |
| 对竞态、不变量或其他测试很少触及的性质进行形式化验证 | [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) |
| 在所覆盖代码发生变化后，重新同步形式化验证，并判断失败来自漂移还是 bug | [`/maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md) |
| 用经过 TLA+ 模型检查的图表，向 PM 或设计师展示用户看到的行为，并给出到达每个违反规则状态的最短路径 | [`/statechart`](../statechart/SKILL.md) |
| 在报告性能数字或据此行动前，审查其可信性 | [`/benchmark-checklist`](../benchmark-checklist/SKILL.md) |
| 执行大型、跨范围的改动，或需要离开后再回来审核的改动 | [`/figure-it-out`](../figure-it-out/SKILL.md) |
| 在运行过程中记录决策日志，并在事后审核 | [`/show-me-your-work`](../show-me-your-work/SKILL.md) |
| 为每个角色选择模型和推理预算 | [`/setup-pstack`](../setup-pstack/SKILL.md) |
| 将自己的工作习惯转成个人模式技能 | [`/automate-me`](../automate-me/SKILL.md) |
| 将已完成任务带来的经验转成技能修改 | [`/reflect`](../reflect/SKILL.md) |
| 防止 Agent 在本仓库中重复相同错误 | [`/correct`](../correct/SKILL.md) |
| 了解如何使用 pstack | `/poteto-help` |

如果相邻技能目录未出现在表中，读取其 frontmatter，并根据 description 路由。`principle-*` 目录包含在下方的原则部分。

容易混淆的情况：

- `/how` 解释代码做什么。`/why` 解释原因。`/teach` 运行其中一个或两个，再用平实语言解释结果。
- `/arena` 为每个 worker 提供相同任务说明，并合并其中最好的部分。`/swarm` 将工作拆成切片或竞赛，返回一份报告。
- `/architect` 确定设计后会立即实现。添加“with checkpoint”，即可在写代码前审核设计。
- `/interrogate` 审核 diff。`/blast-radius` 查找 diff 之外的破坏，并证明使改动安全的那一个关键事实。
- `/recall` 跨近期聊天重建上下文。`/ketchup` 只覆盖当前聊天中用户上次发言以来的内容。恢复某个特定聊天或分支，应使用 Session pickup playbook。
- `/figure-it-out` 设计一次严谨的执行过程。Orchestrate playbook 运行一个跨越多天和多个 PR 的工作项目。Autonomous run playbook 将一个任务推进到完成条件。

不属于 pstack 的内容：

- `/deslop`、`control-cli` 和 `control-ui` 随 `cursor-team-kit` 插件提供。
- `/loop` 和 `/create-skill` 是 Cursor 内置功能。在 Codex 中，普通任务继续执行、显式设置 `/goal`、等待 watcher 和定时唤醒的选用方式见[循环规则](../../docs/harness/codex.md#loop)。
- pstack 没有 `/orchestrate` 技能。Orchestrate 是 `/poteto-mode` 的一个 playbook。如果 slash 菜单显示 `/orchestrate`，它来自其他插件。

## Playbook 与原则

Playbook 是 `/poteto-mode` 内部的步骤列表，不是技能，因此没有 slash 命令。在 `/poteto-mode` 中，描述任务即可选中一个 playbook，以下表达也可以直接指定：

- “babysit this pr”或“check on pr 123”运行 Babysit。它将 PR 推进到可合并状态后停止。除非用户要求 merge、land 或 ship，否则不会合并。
- “land the stack”运行 Shipping。
- “take over this branch”运行 Session pickup。
- “pause safely”运行 Pause safely。
- “full autopilot on this queue”运行 Autopilot-full。“autopilot, don't merge”运行 Autopilot-stack。
- “run the eval playbook”运行 Eval。

没有 `/poteto-mode` 时，“babysit this pr”之类的表达可能会启动 Cursor 自己执行相同工作的技能。[`poteto-mode`](../poteto-mode/SKILL.md) 的 Playbooks 部分列出了所有 playbook 及其适用时机。[指南第 6 页](../../docs/guide/06-verify-and-ship.md) 介绍创建、持续照看和合入 PR。

pstack 没有规划技能。Cursor 的 Plan Mode 可以与它配合使用。对于跨阶段或 stacked PR 的工作，让 `/poteto-mode` 制订计划，会运行 [Multi-phase plan playbook](../poteto-mode/playbooks/multi-phase-plan.md)，它只编写计划，不实现。对于设计问题，Prototype playbook 或 `/architect` 会先通过代码将问题确定下来。

原则是只包含一条规则的技能，`/poteto-mode` 会读取它们并在回复中引用。用户很少直接调用某条原则，通常通过名称引导，例如“应用 prove it works。给我看真实输出。”输入 `/principle-<name>` 仍可按需加载一条原则。[指南第 8 页](../../docs/guide/08-principles.md) 列出了这些原则。

## 修正出错的运行

| 现象 | 修正方式 |
|---|---|
| 模式在几轮之后不再生效 | 它是通过 Enter 启动的。将它作为 Custom Mode 启动，或每个任务都用 `/poteto-mode` 开始。 |
| 一个问题被当成了上个任务的下一步 | 说“新任务”，或说明这一轮不需要该模式。 |
| 新选择的模型没有生效 | `/setup-pstack` 写入的规则应用于新聊天。新建一个聊天。 |
| 运行成本超出预期 | 参见“完成设置”中的成本说明。 |
| 技能没有自动加载 | 只有 `/setup-pstack` 会根据用户的自然语言加载。其他技能由用户输入名称或由 `/poteto-mode` 运行时加载，而它不会运行每一个技能。 |
| 并行 Agent 覆盖了彼此的改动 | 为每个 Agent 提供独立 worktree，或让它们作为 cloud agents 运行，每个 cloud agent 都有独立机器。 |
| 通宵运行一直有动作，却没有完成任何事 | `/loop` 需要能判定通过或失败的检查，而不是运行时长。参见[指南第 7 页](../../docs/guide/07-overnight.md)。 |
| 回复仅凭构建通过就声称成功 | 要求提供真实命令、流程、存储值或性能分析结果。这就是 prove-it-works 原则。 |

对于逐渐偏离目标的运行，[`references/prompting.md`](references/prompting.md) 提供了单句引导语。[指南第 10 页](../../docs/guide/10-recipes-and-pitfalls.md) 包含更多陷阱及值得复用的做法。

## 将 pstack 变成适合自己的工具

- [`/automate-me`](../automate-me/SKILL.md) 根据用户自己的历史记录起草个人模式技能，与 `/poteto-mode` 一起使用。
- 会话结束后，使用 [`/reflect`](../reflect/SKILL.md) 将经验转成由用户批准的技能修改。
- `/poteto-mode write a skill for <workflow>` 运行 authoring playbook。eval playbook 会对技能改动进行盲测。
- 在独立 PR 中修复行为不正确的技能，不要混进它出错时所涉及的功能开发工作。

[指南第 9 页](../../docs/guide/09-make-it-yours.md) 介绍了以上各项。

## 回复

先给答案。最多提供一条放在代码块中的示例提示词；适合时从 [`references/recipes.md`](references/recipes.md) 改写，然后附上该文件的链接。除非用户要求完整地图，否则保持简短。
