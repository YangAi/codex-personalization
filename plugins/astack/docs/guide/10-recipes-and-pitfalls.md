# 实用做法与陷阱 <a id="recipes-and-pitfalls"></a>

先列值得复用的提示词，再列每个人都容易犯一次的错误。替换为自己的路径和完成条件。这些做法刻意使用口语表达，因为实际输入时就是这样，而技能能读懂意图。

![她品尝做好的菜，机器人按照食谱盒里的做法烹饪；柜台上方钉着写有 /how、/tdd 和 /loop 的卡片。](./images/recipes.jpg)

## 理解不熟悉的子系统 <a id="understand-an-unfamiliar-subsystem"></a>

```text
先用 /how 理解这段初始化如何工作。再用 /why 查明它最近为什么出问题。
```

先机制，后历史。每个技能的报告都会说明搜索过哪些来源，让你知道答案基于什么。

## 动代码前先复述信息嘈杂的报告 <a id="restate-a-noisy-report-before-touching-code"></a>

```text
/poteto-mode 阅读这个讨论串。用你自己的话，以平实英语复述根本问题。暂时不要改任何代码。
```

误读会在复述中暴露，此时只需一条消息就能纠正。在 Agent 说出自己的理解前，先保留你的原因猜测。`/in-your-own-words` 只要求复述，不运行 playbook。

## 发送前打磨提示词 <a id="sharpen-a-prompt-before-you-send-it"></a>

```text
/sharpen 为新的计费服务编写入门文档。
```

Agent 会指出专家会做哪些你未要求的事，会从什么原始材料开始，采用什么方法和工具，以及什么外部检查能证明结果正确。它将提示词重写为包含这些要求的版本，不执行任务。改写结果合适时，再发送。

## 选择前先做原型 <a id="prototype-before-you-pick"></a>

```text
/poteto-mode 为设置页面布局制作几种方案的原型。放在一个切换器后面，给我每种方案的截图。
```

你从能运行的东西中选择，而不是从描述中选择。Agent 会在过程中自行回答布局和耗时方面的问题。

## 将已确定设计转为计划 <a id="turn-a-settled-design-into-a-plan"></a>

```text
/poteto-mode 将这个设计转成计划。拆成小而可验证的 PR，每个都有自己的证据。
```

只在设计确定后提出。计划就是交付物，并会指出执行它的 playbook。

## 获取设计的第二意见 <a id="get-a-second-opinion-on-a-design"></a>

```text
请 /arena 对这个聊天及我们的做法提供第二意见
```

当前设计会成为多个候选之一，综合结果告诉你面板找到了更好方案，还是确认现有方案。与撤销成本很高的设计相比，这点开销很小。

## 并行检查独立切片 <a id="check-independent-slices-in-parallel"></a>

```text
/swarm 根据各自的 check.sh，检查 packages/ 下的每个包。每个包一个 worker。汇总成一份报告。
```

每个 worker 负责一个包。父 Agent 等待每个切片，返回一份标为 `PASS`、`ISSUES` 或 `BLOCKED` 的报告，而不是倾倒 worker 的原始输出。

## 怀疑式审核分支 <a id="review-a-branch-skeptically"></a>

```text
/interrogate 审核整个分支，保持怀疑。暂时不要修改任何内容。除非是真实 bug 或行为回归，否则不要挑细枝末节。
```

这些限定确实有作用。“暂时不要修改任何内容”让它保持只读；不挑细枝末节的规则预先过滤噪声，让经过验证的发现值得你花时间。

## 通过失败测试修复 bug <a id="fix-a-bug-through-a-failing-test"></a>

```text
/poteto-mode 先复现重复写入。如果有低成本测试路径，就用 /tdd 处理。然后修复并重跑。
```

“如果有低成本测试路径”很重要。借助脆弱 mock 强行构造测试，证明力弱于运行真实命令，而 playbook 可以明确说明这一点。

## 复现并修复报告，附上证据 <a id="repro-and-fix-a-report-with-proof"></a>

```text
/poteto-mode 用 /verify-<app> 复现这个问题。如果在 main 上也能复现，就修复，并给我看视频证据。
```

“如果在 main 上也能复现”允许在 bug 已消失时提前停止。视频让你在读 diff 之前，就能检查修复。

## 证明测试很少触及的性质 <a id="prove-a-property-tests-rarely-reach"></a>

```text
/create-formal-verification-skill 检查重试队列。一条消息绝不能被投递两次。
```

你会得到：一项在声明范围内所有情况下都被检查的性质；代码已违反它时，用代码术语描述的反例；以及下个 Agent 在相关代码发生任何改动时运行的项目技能。

## 发布数字前先审查 <a id="vet-a-number-before-you-post-it"></a>

```text
/benchmark-checklist 在将这项 40% 加速写入 PR 描述前，审查它是否可信
```

你会得到更快、更慢、没有可测差异或无法得出结论的判定，以及运行次数、范围和限制数字的因素。

## 不再重复纠正同一错误 <a id="stop-correcting-the-same-mistake"></a>

```text
/correct Agent 不断添加新配置标志，却没有在 schema 中注册
```

修复以架构、类型、lint 或测试的形式进入仓库，让下个 Agent 无法再犯。

## 询问如何做，但不启动工作 <a id="ask-how-without-starting-the-work"></a>

```text
/poteto-help 如何让 poteto-mode 每一轮都持续启用？
```

你会得到答案、一条可发送的提示词和来源链接。发送那条提示词之前，不会开始执行。

## 离开时让运行保持可信 <a id="keep-a-run-honest-while-youre-away"></a>

```text
我要睡觉了，自主推进，直到每个 fixture 都通过。不要停止。记录决策日志，让我早晨可以审计。
```

完整约定见[通宵工作页面](./07-overnight.md)。任务和完成条件已经在对话中时，简写就有效。

## 纠正偏离方向的运行 <a id="redirect-a-drifting-run"></a>

引导提示词只需一行：

```text
我说的目标是复现。我还没有要求修复。
```

```text
应用 prove it works。给我看真实输出，不是构建日志。
```

```text
/unslop 整理这段，不要使用 em dash
```

你很少需要更多文字，需要的是正确名称，而[原则页面](./08-principles.md) 就是这套词汇。

## 用平实语言重新听一遍回复 <a id="get-the-reply-in-plain-words"></a>

```text
/bro
```

整条提示词就是这个。[`/bro`](../../skills/bro/SKILL.md) 会像一个人对另一个人说话那样复述上一条消息，不堆术语，更简短。回复技术上很完整、但你仍不明白说了什么时，使用它。

## 了解你离开后仍在运行的聊天 <a id="catch-up-on-a-chat-you-left-running"></a>

```text
/ketchup
```

[`/ketchup`](../../skills/ketchup/SKILL.md) 用平实语言说明自你上次发言以来的变化，再逐项列出等待你决定的事项，给出建议、证据和风险。报告时不改变任何内容。

如果想通过视频了解进展，运行 [`/ketchup-video`](../../skills/ketchup-video/SKILL.md)。它用带字幕的简短幻灯片视频展示发生的事情，并在视频下方以文字列出待决定事项。

## 陷阱 <a id="the-pitfalls"></a>

- **在提示词中枚举技能。**“先用 /how，再用 /architect，再用 /arena”会重排 playbook 已安排的步骤。说明目标和约束；只有要覆盖默认选择时才点名技能。
- **完成条件含糊。**“让它更好”没有给 `/loop` 任何可检查的东西。给出能判定通过或失败的命令或产物。
- **先说自己的原因猜测。**Agent 会沿着你指的位置搜索。先让它复述问题，再分享直觉。
- **接受第一个设计。**一次尝试会锁定模型最先想到的结构。要求原型或 `/architect`，再根据证据选择。
- **打磨抽象计划。**对没有代码支撑的计划做对抗式审核，会虚构实际不会发生的风险。先用原型解决未决问题，再审核构建出的东西。
- **并行 Agent 共用一个 worktree。**它们覆盖彼此的修改，没人能说清哪个 Agent 改了什么。让它们作为 cloud agents 运行，或明确说“每次尝试使用独立 worktree”。
- **尚未信任循环就开始循环。**不能验证自己工作的循环，只会更快地产生未经检查的工作。先让验证技能真正可用。
- **信任未经审查的数字。**热缓存或被跳过的代码路径，可能伪造加速。数字用于任何地方前，先运行 `/benchmark-checklist`。
- **手工反复纠正相同错误。**聊天中的纠正只帮助一次运行。`/correct` 修正仓库，让后续运行不再重犯。
- **用 `/arena` 扩大覆盖面。**`/arena` 重复同一份设计或代码任务说明，再选择基底、合入最佳部分。`/swarm` 划分切片或已声明的竞赛分支，汇总成一份报告。
- **接受每条审核评论。**bot 和人都会把真实发现与噪声放在同一个列表中。`/interrogate` 只保留重跑能证明的发现，并列出舍弃了什么及原因；两种判定你都可以推翻。
- **将 `auto` 视为模型 slug。**`auto` 和 `inherit-parent` 表示“省略模型字段，让子 Agent 继承父聊天模型”。[设置](./01-setup.md) 介绍角色配置。
- **仅凭构建通过就报告成功。**构建只能证明能编译。要求真实命令、流程、存储值或 profile，并期待回复中提供证据。
- **徒手编写 `SKILL.md`。**通过 [Authoring or modifying a skill playbook](../../skills/poteto-mode/playbooks/authoring-a-skill.md) 路由，确保执行验证和审核。

指南到此结束。如果你跳着读，现在回到[设置](./01-setup.md)，运行一个真实任务。习惯来自使用，不是阅读。

返回[指南索引](./README.md)。
