# 修改前先理解代码 <a id="understand-the-code-before-changing-it"></a>

修改不理解的代码，会让隐蔽的回归进入交付；对 Agent 和对你都是如此。Agent 通常以两种方式之一失败：误解你的意图，或缺少把工作做对所需的上下文。[提示词应该包含什么](./02-poteto-mode.md#what-goes-in-a-prompt) 处理第一种情况，本页处理第二种。

pstack 提供四个入口。`/how` 解释代码现在做什么。`/why` 挖掘它为何形成这种结构。`/teach` 将两者融合成一份解释。`/recall` 重建你近期在某个主题上的上下文。它们也都会让 Agent 用你能核查的语言解释自己。这就是你监督一个可能比你更了解代码的 Agent 的方式。

![侦探用放大镜研究机器蓝图，机器人取来案卷；身后的证据板在 /how 和 /why 下连接着各条线索。](./images/understanding.jpg)

## 从只读调查开始 <a id="start-with-a-read-only-investigation"></a>

原因不清楚时，要求调查发现，而不是修复：

```text
/poteto-mode 调查后台任务为什么每隔几个小时就超时。告诉我已知事实、使用的数据，以及你认为最可能的假设。暂时不要改任何代码。
```

“暂时不要改任何代码”会将任务路由到 [Investigation playbook](../../skills/poteto-mode/playbooks/investigation.md)。它运行 `/how`，遇到动机问题时加入 `/why`，并返回带引用的解释。需要在方案间选择时，它会给出建议和取舍表。询问“使用了什么数据”，会促使 Agent 区分证据与猜测。发现指向某项修复后，将修复作为新任务启动。

## 用 `/how` 追踪行为 <a id="trace-behavior-with-how"></a>

```text
/how 我们如何对通知去重？查找订阅者时是否存在 n+1？
```

直接问你真正想问的问题。[`/how`](../../skills/how/SKILL.md) 会阅读代码，像高级工程师带你了解子系统那样回答，包括运行流程、关键类型和不明显的部分。对于大型子系统，它会先并行派发两到四个只读探索者；对于狭窄问题，则直接阅读并解释。

## 用 `/why` 挖掘历史 <a id="dig-up-history-with-why"></a>

```text
/why 为什么将重试上限设为五次？当时的理由现在还成立吗？
```

[`/why`](../../skills/why/SKILL.md) 从版本控制开始，再并行查询 MCP 所提供的各种证据类别，例如 issue 跟踪器、长篇文档、团队聊天、可观测性、错误跟踪和分析。报告会引用所有依据，区分直接证据和推断；记录薄弱时，会说“看起来”。没有结果也会报告，因为“没人写下为什么”本身就是一个答案。

两者可以自然组合。怀疑历史能解释当前混乱时，`先做 why，再做 how` 是一条好提示词。

## 用 `/teach` 真正理解 <a id="actually-understand-it-with-teach"></a>

```text
/teach 向我解释这个 PR 如何改变重试。说服我，它修复的是原因而非症状。
```

[`/teach`](../../skills/teach/SKILL.md) 适用于摘要还不够的情况。它运行 `/how` 和 `/why`；小改动也许只需其中一个，然后将发现组织为平实解释，通过一张接一张的图逐步建立理解。“说服我”这种表达值得复用。它让解释成为你能检验的论证，而不是走马观花的介绍。

它也适用于 Agent 自己作出的选择：

```text
/teach 向我解释为什么这样实现，而不是使用队列。你做了哪些取舍，为什么？
```

教学对 Agent 和对你一样有帮助。必须解释自己工作的 Agent，就必须阅读代码并为每项主张提供证据，而不是自信地说完就继续。

## 用 `/recall` 重建自己的上下文 <a id="rebuild-your-own-context-with-recall"></a>

```text
/recall 帮我回顾上周的导出工作
```

[`/recall`](../../skills/recall/SKILL.md) 会挖掘你近期的聊天和共享记录（issue、此前的修复、仍在出现的错误），返回当前进展及下一步的简报。旧聊天包含新 Agent 缺少的上下文，因此在旧主题上开始新工作时，先加载它，再交付新输入：

```text
/recall 我昨天在虚拟化列表上的工作，然后阅读这份 bug 报告。
```

如果想恢复某个特定聊天，应使用下方的 Session pickup playbook，而不是 `/recall`。

## 用 Session pickup 接手已有工作 <a id="take-over-prior-work-with-session-pickup"></a>

另一个 Agent（或上周的你）留下一个做到一半的分支时：

```text
/poteto-mode 接手这个分支。阅读决策日志，弄清已经完成什么，再从那里继续。不要重做已完成的工作。
```

[Session pickup playbook](../../skills/poteto-mode/playbooks/session-pickup.md) 将先前记录视为权威依据。它重建分支状态和决策，指出恢复位置，并对照原始目标验证继承的主张，而不是从头推导一切。

**陷阱：**不要因为“Agent 反正也会读代码”就跳过本页技能。没有追踪形成理解就开始编辑的 Agent，容易在第一个看似合理的位置修补症状。先用 `/how`，比处理第二个 bug 更便宜。

下一页：[设计改动](./04-design.md)。
