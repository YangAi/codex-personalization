# 写代码前先设计 <a id="design-before-you-write-code"></a>

对于困难设计，只尝试一次就会锁定模型最先想到的结构。`/architect` 在实现前确定类型和边界。`/arena` 对同一份任务说明进行多次尝试，并合并其中最好的部分。`/interrogate` 让其他模型尝试使结果失败。如果工作需要的是覆盖面而非综合设计，`/swarm` 会并行派发切片或竞赛，再汇总结果。

最常见的两个设计错误是接受 Agent 的第一个设计，以及打磨一个未经代码检验的计划。本页处理这两种错误。你通过代码来规划：原型回答未决问题，README 或教程设定目标，书面计划最后才写。

![三个机器人在各自桌上设计相互竞争的桥梁模型，上方分别是 /architect、/arena 和 /interrogate 面板；一个拿着写字板的裁判机器人在旁怀疑地检查。](./images/design.jpg)

## 用 `/architect` 确定结构 <a id="settle-the-shape-with-architect"></a>

```text
/architect 在写任何代码前，先设计导入流水线。我最关心调用方如何使用它。
```

[`/architect`](../../skills/architect/SKILL.md) 首先建立事实基础：对设计涉及的代码运行 `/how`，涉及职责归属或层次移动时运行 `/why`。然后运行 `/arena` 生成相互竞争的设计草图，每份先写调用方用法，再写类型、签名和模块图。

默认情况下，它会从综合后的设计直接进入实现。如果想先看设计，明确说出来：

```text
/architect with checkpoint。实现前停下来，先展示给我看。
```

开始写代码后，设计并非不可动摇。如果实现中在互不相关的位置反复出现同一种变通，或类型只有使用 `any` 或强制转换才能编译，`/architect` 会将其视为设计错误的证据。它会废弃草图、重新开始，而不是围绕问题打补丁。

## 用 `/arena` 并行尝试 <a id="fan-out-attempts-with-arena"></a>

```text
/arena 将我的提示词原样送进 arena。我想把它们的提案与你的比较。
```

[`/arena`](../../skills/arena/SKILL.md) 是底层通用工具。N 个子 Agent 并行尝试同一份设计或代码任务说明，各自写入独立 worktree 或目录。一个来自不同模型家族的只读评判者，按评分标准为每个候选打分。如果没有其他家族的模型能够运行，协调者跳过评判者，自行选择基底。协调者完整阅读每个候选，选择基底，将其他候选的最佳想法合入，再验证结果。

```mermaid
flowchart LR
    A[一个任务] --> B[已配置的面板]
    B --> C[候选 1]
    B --> D[候选 2]
    B --> E[候选 N]
    C --> F[跨模型评判者]
    D --> F
    E --> F
    F --> G[选择基底]
    G --> H[合入最佳部分]
    H --> I[验证]
```

面板来自 [`/setup-pstack`](../../skills/setup-pstack/SKILL.md) 配置，你也可以按任务调整。决策重要时要求更多候选，不那么重要时减少：

```text
/arena 处理这个问题，给 5 个候选。缓存键格式以后修改的代价很高。
```

## 用 `/swarm` 覆盖切片和竞赛 <a id="cover-slices-and-races-with-swarm"></a>

```text
/swarm 根据各自的 check.sh，检查 packages/ 下的每个包。每个包一个 worker。汇总成一份报告。
```

[`/swarm`](../../skills/swarm/SKILL.md) 将 N 个 worker 派到独立切片、覆盖矩阵、连续检查工作线、探索分区或已声明的竞赛分支。每个 worker 有自己的范围和检查，然后报告 `PASS`、`ISSUES` 或 `BLOCKED`。父 Agent 等待各 worker，返回一份精简报告，列出所有缺口或退出项。

并行能扩大覆盖面，或能让独立检查竞赛时，使用它。`/arena` 给每个 worker 相同的设计或代码任务说明，然后选择基底并合入最佳部分。`/swarm` 覆盖切片，或按预先声明的选择规则运行竞赛。它不采用选择基底再合并的流程。

## 用 `/interrogate` 尝试使其失败 <a id="break-it-with-interrogate"></a>

```text
/interrogate 审核整个分支，保持怀疑。除非是真实 bug 或回归，否则不要挑细枝末节。
```

[`/interrogate`](../../skills/interrogate/SKILL.md) 将改动及其意图交给配置模型上的对抗审查者，每个都通过真实代码运行尝试使它失败。不同审查者会发现不同故障。只有重跑其命令能展示违反意图的失败，发现才会被保留。报告列出每项已验证发现及找到它的审查者，然后说明各审查者舍弃了什么及原因，不应用任何修改。

也要阅读 Dropped 列表。你可以推翻判定。

## 做原型，不只争论 <a id="prototype-instead-of-debating"></a>

不要直接接受第一个设计。要求几种方案，再根据看得见的证据选择：

```text
/poteto-mode 为新的下拉菜单制作几种方案的原型。提供截图或视频供我比较。
```

[Prototype playbook](../../skills/poteto-mode/playbooks/prototype.md) 在临时目录中制作一次性草图，将各变体放在同一个切换器之后，逐一操作并采集截图或耗时。它也适用于行为和算法，不限于 UI。原型是用代码做规划。它让 Agent 通过运行某个东西来回答自己的未决问题，而不是问你；也为你原先不会想到的方案留出空间。

同样的思路可以扩展到真实设计。将 `/architect` 与原型结合，并保留审核关口：

```text
/poteto-mode 我们需要为外部 webhook 限流。先用 /architect 处理，通过原型回答未决问题。继续前让我审核。
```

不要把对抗审查资源花在抽象计划上。`/interrogate` 会舍弃所有未通过实际运行证明的发现，因此没有代码支撑的计划，几乎没有可供它们检验的对象。让原型解决问题，再审核构建出的内容。

## 共享代码先写 README <a id="write-the-readme-first-for-shared-code"></a>

对于其他代码会使用的包或 API，先写用户会阅读的文档：

```text
/poteto-mode 先写一篇我会如何使用新配置包的教程。然后用 /teach 解释它为什么优于当前方案。
```

先写教程，会迫使你采用调用方视角。你向假想用户描述 API，再反推实现。文档也成为具体目标，让 Agent 据此检查自己的工作。文档本身很重要时，点名 [`/technical-writing`](../../skills/technical-writing/SKILL.md)，让教程保持为教程，而不是同时混成参考资料和解释文档。

## 设计确定后再计划 <a id="plan-after-the-design-settles"></a>

pstack 有意不提供规划技能。确实需要书面计划时，在设计确定后提出：

```text
/poteto-mode 将这个设计转成计划。拆成小而可验证的 PR，每个都有自己的验证步骤。
```

[Multi-phase plan playbook](../../skills/poteto-mode/playbooks/multi-phase-plan.md) 先通过原型解决剩余未决问题，再为每个 PR 写一节，每节都以证明改动有效结束。仅测试套件通过不算这种证据。计划就是交付物。该 playbook 不实现计划，而会指出下一步应由哪个执行 playbook 运行它。

迁移时，在提示词中说明标准：

```text
/poteto-mode 规划将我们的 ui 库迁移到新样式系统。拆成小而可验证的 PR，每个都有视觉回归检查。结果必须与原版完全一致，包括 bug。
```

“包括 bug”避免迁移途中悄悄修东西，否则新旧输出就无法比较。跨越多天的项目，可以暂时将计划提交到仓库，让其他 Agent 看到进行中的工作。工作合入后，删除计划。

## 一个任务值得投入多少设计工作？ <a id="how-much-design-work-does-a-task-deserve"></a>

你可能想知道是否每项改动都需要这些。不是。多数改动什么都不需要。大致层级如下：

- 已完成但你仍不放心的小改动，只需 `/interrogate`。
- 高风险关键设计使用 `/architect`，具体见其[触发范围](../../skills/architect/SKILL.md#risk-trigger)；它会带上 `/arena`。简单跨函数改动不自动触发，已确定的设计不在每次后续修改时重复探索。
- 命名、格式或算法等独立决策，如果多次独立尝试有帮助，直接用 `/arena`。
- 覆盖矩阵、一组并行检查或已声明分支的竞赛，用 `/swarm`。
- 布局、耗时或方案等能通过运行来回答的未决问题，做原型，不只争论。
- 存在争议且撤销成本高的设计，先用 `/architect`，交付前再用 `/interrogate`。
- 跨多个 PR 的工作，在设计确定后编写计划。

`/poteto-mode` 已经应用了这个层级。高风险关键设计会触发 `/architect`，普通跨函数改动直接推进，因此主要在希望比默认更多或更少审查时，才直接调用这些技能。

下一页：[实现并整理改动](./05-build-and-clean.md)。
