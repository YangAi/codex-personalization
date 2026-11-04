# 通过 `/poteto-mode` 路由工作 <a id="route-work-through-poteto-mode"></a>

`/poteto-mode` 是主入口。你给它一个目标，它会匹配 23 个 playbook 之一，将该 playbook 的步骤复制到待办列表，再按步骤需要调用其他技能。本页介绍好的提示词是什么样，以及它实际可以有多简短。

![调度员拉动道岔操纵杆，让轨道手推车上的机器人驶向亮着灯的入口；上方的 /poteto-mode 发车牌列着 BUG FIX、FEATURE 和 INVESTIGATION。](./images/router.jpg)

## 提示词会经历什么 <a id="what-happens-to-your-prompt"></a>

```mermaid
flowchart TD
    A[你的提示词] --> B[poteto-mode]
    B --> C[阅读 Principles 部分]
    C --> D{匹配任务}
    D -->|只读问题| E[Investigation]
    D -->|缺陷| F[Bug fix]
    D -->|新行为| G[Feature]
    D -->|仅调整结构| H[Refactoring]
    D -->|测量确认的缓慢| I[Perf issue]
    D -->|大型工作或没有匹配项| J[figure-it-out]
    E --> K[验证并报告]
    F --> K
    G --> K
    H --> K
    I --> K
    J --> K
```

图中展示常见路线。其他 playbook 还包括：持续优化指标、诊断运行时症状和捕获的 trace、原型、视觉一致性、编写和评估技能、自主运行、创建 PR、持续照看 PR 或 stacked PR 直到可合并、交付已验证的 stacked PR、自动推进 PR 队列或 stacked PR、编排项目规模的工作、恢复会话、安全暂停、多阶段计划，以及清理 worktree。[playbook 目录](../../skills/poteto-mode/playbooks/) 包含完整集合。

## 说清目标，不必安排仪式 <a id="say-the-goal-not-the-ceremony"></a>

不需要写规约。只需说明哪里有问题或想要什么，再加上能替 Agent 节省时间的已知信息：

```text
/poteto-mode 重试后，用户会收到两条通知。先复现，再修复和验证。
```

这是一条 Bug fix 提示词。“先复现”是真实约束，不是客气话，playbook 会遵守它。观察待办列表填入 Bug fix 步骤。被跳过的步骤仍然可见，标为 `skip: <reason>`。

## 提示词应该包含什么 <a id="what-goes-in-a-prompt"></a>

一条有用的提示词最多包含五件事，每件都能用一句话说清：

- **目标。**说明哪里有问题，或想要什么。
- **完成检查。**必须能够判定通过或失败。“让它更好”和“做一个小时”不是检查。
- **你想看到的证据。**要求真实命令输出、流程视频、存储值，或前后对比数字。
- **你已经知道的内容。**症状、复现步骤、日志行或链接，可以让 Agent 少做一次搜索。
- **真实约束。**“先复现”“暂时不要改任何代码”“行为完全不变”和“继续前让我审核”，都会改变 Agent 的行动。

下面这条提示词同时包含五项：

```text
/poteto-mode 昨天部署后，csv 导出会漏掉最后一行。失败的 job id 是 4812。先复现，再修复。完成条件是 60k 行的 fixture 能导出全部行。给我看前后行数。
```

有两件事值得省略：

- **如何实现。**说明要达到什么结果，给 Agent 留出寻找比你预想更好路径的空间。技能列表也是如此，下方陷阱部分会介绍。
- **起初先不要说你对原因的猜测。**说出的猜测会把搜索限制在你指向的位置。先让 Agent 复述问题，再分享直觉。

对于长讨论串或含糊 bug 等信息嘈杂的报告，将复述设为第一步：

```text
/poteto-mode 阅读这个讨论串。用你自己的话，以平实英语复述根本问题。暂时不要改任何代码。
```

误读会在复述中暴露，此时还没有代码。现在纠正，只花一条消息，而不是做出一次错误修复。只想复述、不运行 playbook 时，使用 [`/in-your-own-words`](../../skills/in-your-own-words/SKILL.md)。它会复述 Agent 认为你的目标是什么，以及你正在尝试解决什么问题。

不确定提示词是否找准方向时，在发送前对它运行 [`/sharpen`](../../skills/sharpen/SKILL.md)：

```text
/sharpen 为 v2 配置格式编写迁移指南。
```

Agent 会说明：顶尖专业人士会做哪些你没有要求的事，会从什么最原始的材料开始，会使用哪些方法和工具，以及除了你或 Agent 之外，什么能证明结果正确。然后，它会重写提示词，准确提出这些要求，让它更深入而非更冗长，同时保留你的选择空间。它不执行任务。阅读改写结果，再发送出去，例如加上 `/poteto-mode`。

## 后续指令保持简短 <a id="follow-up-short"></a>

对话已有上下文时，提示词可以缩到几乎什么都没有。以下每条都足够：

```text
/poteto-mode 执行
```

```text
继续
```

```text
持续推进直到完成
```

简短也有效，因为 playbook 提供结构，而 Custom Mode 让 `/poteto-mode` 每一轮都留在上下文中。[设置 pstack](./01-setup.md#run-your-first-task) 介绍了如何启动。你的话传达意图，技能负责严谨执行。

## 用“新任务”切换任务 <a id="switch-tasks-with-new-task"></a>

长聊天会积累上一个任务的上下文。切换主题时，明确说出来：

```text
/poteto-mode 新任务。查明为什么退出登录后缓存条目还在。暂时不要改任何代码。
```

“新任务”告诉 `/poteto-mode` 重新匹配，而不是继续上一个 playbook。“暂时不要改任何代码”将这次任务限定为 Investigation。没有这两句话，正在执行 Feature 的模式容易把问题视为下一个功能步骤。

## 为并行工作提供独立机器 <a id="give-parallel-work-its-own-machine"></a>

多个 Agent 在同一台电脑上操作同一仓库时，会争用工作区、端口和构建输出。最彻底的隔离是 [cloud subagent](https://cursor.com/docs/subagents#cloud-subagents)。每个都有独立 VM 和分支，因此可以安装依赖、运行应用并录制结果视频，而不触碰你的机器。任务前输入 `/in-cloud`，或让父聊天将工作交给 cloud subagents。

工作必须留在本地时，提前要求 worktree：

```text
/poteto-mode 新任务。从 <base> 创建分支和全新 worktree，再将解析器改动移植到那里。
```

每个任务使用独立分支和 worktree，意味着 Agent 不会踩到彼此的文件。worktree 会消耗磁盘和机器资源，因此笔记本一次只能运行少数几个。[Opening a PR playbook](../../skills/poteto-mode/playbooks/opening-a-pr.md) 对代码改动本来就使用 worktree，因此通常只在特定基线或位置很重要时，才需要明确提出。

worktree 会不断累积。磁盘紧张时，可以问：

```text
/poteto-mode 是什么占满了磁盘？清理那些可以安全清理的 worktree。
```

[Worktree cleanup playbook](../../skills/poteto-mode/playbooks/worktree-cleanup.md) 根据合并状态、未提交工作及仍在使用它的聊天，对每个 worktree 分类。只有证据允许的才删除；包含未提交工作的则暂停，等你决定。

## 让它继续运行 <a id="leave-it-running"></a>

离开时，说清怎样算完成，然后离开即可：

```text
/poteto-mode 我要离开一会儿。持续推进，直到迁移检查报告旧调用方数量为零。记录你的决策。
```

你将在稍后审核的工作，会路由到 [`/figure-it-out`](../../skills/figure-it-out/SKILL.md)。它设计执行阶段，并维护 [`/show-me-your-work`](../../skills/show-me-your-work/SKILL.md) 决策日志。[在你睡觉时运行工作](./07-overnight.md) 介绍完整的通宵工作约定。

**陷阱：**不要在提示词中枚举技能（“先用 /how，再用 /architect，再用 /arena……”）。playbook 已经安排好顺序，手写序列通常会重排或遗漏它本来会保留的步骤。只有希望覆盖某个具体选择时，才点名技能。

完整路由规则见 [`poteto-mode`](../../skills/poteto-mode/SKILL.md) 本身。

下一页：[理解代码](./03-understand.md)。
