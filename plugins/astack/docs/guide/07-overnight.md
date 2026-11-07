# 在你睡觉时运行工作 <a id="run-work-while-you-sleep"></a>

这是前面所有准备带来的回报。一个能让你信任其自行验证工作的 Agent，才值得让你把困难任务交给它独立完成。安全性不是来自希望，而是来自可检查的完成条件、隔离的 worktree 或 cloud agent，以及你早晨会审计的决策日志。

![她在门口挥手道晚安，机器人继续让工厂运转；其中一个在 BUILD LOOP ACTIVE 标牌下更新 DECISION LOG 墙板。](./images/overnight.jpg)

## 先建立信任，再启动循环 <a id="earn-the-trust-before-the-loop"></a>

不可信的循环，只会更快地产生未经检查的工作，而且每轮都会让混乱累积。让它独自运行前，先确认它值得信任：

- 你亲手做过一次该任务，或看过 Agent 完成，因此知道什么样才算好。
- Agent 拥有你自己会用的工具和信号：验证技能、性能分析器、日志。
- 每个阶段都能证明自己的工作，不达标时能停止整条流程。
- 你读过一些执行记录，并将重复失败转成工具、技能或检查。

只有四项都满足后，才让循环自主运行。在此之前，看着它运行。

## 通宵工作约定 <a id="the-overnight-contract"></a>

好的交接包含目标、完成条件、权限和退出条件，不需要很长：

```text
/poteto-mode 我要睡觉了。从 <base> 新建 worktree，将所有调用方迁移到新解析器。
完成意味着旧调用方为零、所有解析器 fixture 通过、旧 api 已删除。
记录决策日志。提交前不用问我。
/loop 持续推进直到完成。如果过了几个小时你确实仍被卡住，就停止并写明原因。
```

看看每一行带来什么：

- “我要睡觉了”只表示用户离开，Agent 按已有模式与授权继续推进。若要把范围内尚未明确的业务选择也交给 Agent，明确调用 Autonomous run 或说明这项委托；已有委托无需再次确认。
- “完成意味着……”将目标变成每轮都能运行的检查。
- “从 `<base>` 新建 worktree”避免本次运行与其他已打开的工作冲突。
- “提交前不用问我”提前回答了 Agent 原本会因此停下来的权限问题。
- 在 Codex 中按[循环规则](../harness/codex.md#loop)执行。明确要求设持续目标时使用 `/goal`；约定定时回查时使用当前对话的 heartbeat。
- `/loop` 是 Cursor 内置唤醒机制，不是 pstack 技能。[Autonomous run playbook](../../skills/poteto-mode/playbooks/autonomous-run.md) 用它在事件或心跳触发时重新检查完成条件。
- 退出条件允许它在确实走进死路时停止并写明原因，这比花八小时创造性地重新解释目标更好。

因为你将在离开后再审核工作，`/poteto-mode` 会将它路由到 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md)，在写代码前设计执行阶段，并接入决策日志。

要主动停止一次运行，明确告诉 Agent 暂停。[Pause safely playbook](../../skills/poteto-mode/playbooks/pause-safely.md) 会停在安全边界，按仓库规则保存本任务改动，并补齐必要恢复信息，不强制创建 `wip` Commit。新聊天明确接手时使用 Session pickup；同一聊天正常继续即可。离线或重启的说明不自动代表暂停指令；上下文压缩只按需保存检查点并继续，不执行暂停流程。

## 循环整晚做什么 <a id="what-the-loop-does-all-night"></a>

```mermaid
flowchart TD
    A[检查完成条件] --> B[做最小且有依据的改动]
    B --> C[针对真实产物验证]
    C --> D{有进展吗？}
    D -->|有| E[Commit]
    D -->|没有| F[丢弃]
    E --> G[记录一行决策]
    F --> G
    G --> A
```

每轮一项改动、一项检查、一行日志。没有帮助的改动会被丢弃，不会顺带保留。停滞意味着转向，而不是停止；完成条件也绝不会悄悄放宽，以便宣告胜利。

## 早晨审计 <a id="the-morning-audit"></a>

[`/show-me-your-work`](../../skills/show-me-your-work/SKILL.md) 让本次运行可供审核。它在 `decisions.tsv`（多个运行共享目录时使用 `.audit/<task-slug>.tsv`）中，以 TSV 每行记录时间、阶段、决策、理由、证据指针和结果。默认保存在本地。工作足够复杂、审核者需要轨迹才能信任结果时，再提交它。

回来之后，要求以便于审核的形式介绍本次运行：

```text
/show-me-your-work 让我了解你昨晚做了什么
```

技能交回摘要前，会派发一个使用不同模型家族的审核者阅读轨迹及对话记录；回复以 Attention 部分结尾，列出值得你仔细检查的事项。先读这一节，再看它指向的日志行。你是在审计决策，不是重读整晚记录。

如果只想快速了解状态，而非审计，在执行工作的聊天中运行 [`/ketchup`](../../skills/ketchup/SKILL.md)。它只读，用平实语言说明自你上次发言以来的变化，并附工作产出的截图和小型图示。随后逐项列出等待你决定的事项，例如合并、批准或方案选择，给出建议、证据和风险，让你只凭回复就能决定。

## 一晚面对的是队列，而非单个任务时 <a id="when-the-night-holds-a-queue-not-a-task"></a>

上面的约定将一个任务推进到一个完成条件。有些夜晚工作更多：一组独立改动，或整个工作项目。三个 playbook 将同样的信任扩展到更大规模。

[Autopilot-full](../../skills/poteto-mode/playbooks/autopilot-full.md) 将独立 PR 队列推进到合并。每个 PR 有一个负责 Agent，从实现一直负责到合并；任何负责人都不能凭自己的判定合并。一组新的验证者检查负责人的代码就绪版本。后续 rebase 或小修复使用一个新验证者，只有新行为或较大新 diff 才再次调用完整验证组。只有针对实际合并补丁的无问题判定，才授权合并：

```text
/poteto-mode 对这个队列执行 full autopilot。每项工作彼此独立。我希望早晨之前全部合并。
```

[Autopilot-stack](../../skills/poteto-mode/playbooks/autopilot-stack.md) 相当于不执行合并的 Autopilot-full。醒来后，你会看到已验证的 PR，每个都有判定，由你自行审核和合入。PR 只堆叠在它所依赖的 PR 上。如果希望任何改动合并前都由自己看过，选择它，而不是 Autopilot-full：

```text
/poteto-mode 自动推进这五项改动，但不要合并。我早晨自己合入。
```

[Orchestrate](../../skills/poteto-mode/playbooks/orchestrate.md) 用于超出任一单个 Agent 生命周期的工作项目：持续多天、包含许多 stacked PR，由一个常驻协调聊天管理成组子 Agent。协调者决定每项工作交给哪个 Agent，检查各自的产出，自己绝不写代码。如果一个 Agent 能在一次会话中完成，playbook 本身会将任务路由回上面的通宵工作约定：

```text
/poteto-mode 编排 store 迁移。持续负责，直到每个包都完成转换并合并。我每天查看两次进展。
```

## 并行运行多个项目 <a id="run-many-projects-in-parallel"></a>

[Cursor Project](https://cursor.com/blog/projects) 为一个协调 Agent 提供持久聊天。协调者不写代码，而是指挥子 Agent；子 Agent 默认在云端运行，因此合上笔记本后工作仍会继续。这就是 Orchestrate playbook 预期的结构。向协调者发提示词时，以 `/poteto-mode` 开头，它启动的子 Agent 就会遵循 playbook。

几个习惯会有帮助：

- 为每组工作创建独立 Project，例如一个功能、一次迁移、一轮性能改进或技术债清理。多个可以并行运行。
- 将相关聊天拖入 Project，包括已完成的聊天。它们会成为其中每个 Agent 的上下文。
- 每个 PR 合并前都安排一组验证者，让 Autopilot-stack 或 Autopilot-full 负责推进队列。
- 要求协调者提供有数据依据的计划，并在询问你之前，先通过原型回答未决问题。

一条提示词可以覆盖整个 Project，从调研一直到执行：

```text
/poteto-mode 重构这个仓库，让架构更适合 Agent 工作。对历史 commit 和审核评论使用 /correct 和 /architect，找出 Agent 在这里最常犯的错误。用 /recall 获取过去聊天的上下文。通过原型回答未决问题，不要直接问我。给我一份有真实数据支撑的计划。我批准后，用 autopilot-stack 或 autopilot-full 执行，并问我选择哪一个。
```

## 让循环自行启动 <a id="let-loops-start-themselves"></a>

前面的所有循环仍需要等你启动。定时或事件驱动自动化可以省去这一步。软件维护可拆成很适合这种方式的阶段：分诊报告、复现、修复、验证修复。两条规则使这样的流程可信：

- 每个阶段都可以停止整条流程。分诊可以判断报告属于预期行为，复现可能无法复现问题，修复者可以判定改动风险太高。每种结果都有价值，因为它阻止不合适的工作流入下一阶段，而到了下一阶段，撤销代价会更高。
- 每个阶段都交接证据。复现附上损坏状态的截图和视频，修复附上前后证据。这样，人甚至无需读一行代码，就能检查 Agent 是否修对了问题。

pstack 将其作为面向 Slack 问题报告、尚未启用的[自动化包](../../automations/benny/README.md) 提供。一个自动化分诊每条报告，另一个复现已确认的 bug，并可能准备一项小型 Draft 修复。让 Agent 读取 [`FOR_AGENTS.md`](../../automations/benny/FOR_AGENTS.md)，并指定目标仓库，即可开始设置。

**陷阱：**时长不是完成条件。“做四个小时”没有给 Agent 任何可检查的东西，醒来后你得到的会是四小时的动作，而非结果。给 `/loop` 一个能判定通过或失败的条件。

下一页：[用原则名称引导](./08-principles.md)。
