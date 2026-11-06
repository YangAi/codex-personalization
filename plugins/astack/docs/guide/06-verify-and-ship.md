# 验证结果并创建 PR <a id="verify-the-result-and-open-a-pr"></a>

“能编译”不是证据。[Prove It Works 原则](../../skills/principle-prove-it-works/SKILL.md) 要求 Agent 在报告成功前检查真实产物，而你的任务是让“真实产物”可以检查。本页介绍如何声明完成条件、审查测量数字、为应用生成验证技能、形式化验证测试很少触及的性质、创建 PR，并将其推进到合并。

验证是多数 Agent 工作中最慢的一步，因为它通常需要等人。让 Agent 能自行完成验证，你就不再是瓶颈。跳过它，运行更多 Agent 只会产生更多未经检查、需要你审核的工作。

![原型飞机飞过真实测试航线，一位女士用秒表计时，机器人拍摄并逐项检查；终端显示 verify: pass、evidence: captured。](./images/verification.jpg)

## 一开始就说明完成条件 <a id="state-the-finish-condition-up-front"></a>

在第一条提示词里，用合适的语言写清什么算完成：

```text
/poteto-mode 为这个命令添加 json 输出。文本输出必须保持逐字节一致，json 可以解析，两种输出都要针对示例项目运行。给我看证据。
```

现在，Agent 有三项可运行的检查，而不是一种需要迎合的感觉。回复应包含确切命令及输出。如果某项检查无法运行，好的回复会说“无法得出结论”。只有自信表述、没有证据的回复，是警示信号。

让检查与改动相匹配：

- CLI 改动运行真实命令。
- UI 改动在运行中的应用里走一遍改变的流程。必须与参考逐像素一致时，[Visual parity playbook](../../skills/poteto-mode/playbooks/visual-parity.md) 会对照固定基线比较截图，而不是靠肉眼判断。
- 解析器或迁移重放保存的输入。
- 性能改动比较前后 profile。
- 存储改动读回写入值。

要求提供你能自行检查的证据产物：先失败后通过的测试、前后视频、trace、截图。修复已经合并时，要求在 main 上再做一次相同检查。产物胜过听起来合理的解释，因为你无需重放整次执行，就能质疑它。

对于不能完全放心的小 diff，[`/blast-radius`](../../skills/blast-radius/SKILL.md) 会找出它可能破坏的范围外内容。它找到使改动安全的那一个关键事实，并通过运行代码证明，而不是靠论辩。

## 用 `/benchmark-checklist` 审查测量数字 <a id="vet-a-measured-number-with-benchmark-checklist"></a>

前后对比数字是最容易无意弄错的证据。热缓存、某一侧使用 debug 构建，或实际工作没有发生在计时区间内，都可能产生看似可信的加速。在报告数字或据此行动前，输入：

```text
/benchmark-checklist 在将导出加速结果写入 PR 之前，审查它是否可信
```

[`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md) 提出七个问题，并要求每个答案都有实际运行证据：

1. 什么限制了这个数字，为什么它不是两倍？
2. 选型时双方是否按生产方式调优？测配置改动时是否保留改动前的真实配置？
3. 结果是否突破了磁盘带宽、核心数量等物理上限？
4. 是否出现错误或返回了错误输出？
5. 交替运行时能否复现，是否有中位数和范围？
6. 对用户等待的端到端路径是否有实际意义？
7. 工作是否真的发生在计时区间内？

判定会是更快、更慢、没有可测差异或无法得出结论，并附运行次数、范围和限制因素。如果无法指出限制因素，或选型时某一侧未调优，就判为无法得出结论。`/poteto-mode` 已在 Perf issue 和 Hillclimb playbook 内运行该清单，因此你主要在这些流程之外做了测量，或别人的数字好得可疑时自行调用。它是 [Explain the Number 原则](../../skills/principle-explain-the-number/SKILL.md) 的具体执行形式。

## 创建项目验证技能 <a id="create-a-project-verification-skill"></a>

上面的 UI 条目隐藏着一个真实前提：Agent 需要通过脚本驱动应用的方法。如果项目已有，很好。否则运行：

```text
/create-verification-skill
```

[`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md) 调查仓库，而不是盘问你。它查明用户会操作什么、应用如何在本地启动、什么能驱动它（优先已有工具，否则是浏览器与 CDP、PTY 或普通 HTTP）、什么证据能证明行为，以及两个实例能否并行运行。只有代码无法回答的问题，才会问你。

它写入 `.cursor/skills/verify-<app>/`，提供面向 Agent 的指令，包含名称固定的 Launch、Doctor、Drive、Evidence、Cleanup 部分，随附脚本则有 Helpers 部分；同时在 `features/` 下建立功能地图，索引应用功能及证明每项功能有效的结果。技能附带一个[完整功能地图示例](../../skills/create-verification-skill/references/feature-map-example/)，包含 README 索引及每个功能一份文件，使用四个必需的 H2。交付前，生成器会端到端证明一次技能：启动、环境诊断、驱动一项功能、采集证据、清理，再确认证据在清理后仍然保留。证明失败时，不要使用输出。

此后，“在应用中验证它”就成了任何 Agent 都能在这个仓库执行的步骤，无需再讨论设置。希望证据采用特定形式时，在提示词中点名技能：

```text
/poteto-mode 实现批量归档操作。用 /verify-<app> 验证改动，并给我看视频和截图证据。
```

```text
/poteto-mode 用 /verify-<app> 复现这个问题。如果在 main 上也能复现，就修复，并给我看视频证据。
```

verify 技能可用后，[`/swarm`](../../skills/swarm/SKILL.md) 可以按功能地图条目拆分一次完整检查，再汇总结果。一组验证者还可以通过足够大的样本确认性能收益，或在 PR 交付前对应用做 fuzz 测试，寻找回归。

将验证技能视为基础设施，而不是一次性产物。提交它，让团队中的每个人和每个 Agent 都以相同方式操作应用。然后应用 [Build the Lever](../../skills/principle-build-the-lever/SKILL.md)。如果 Agent 不断编写一次性脚本来点击应用，要求写一个由技能调用的小型控制 CLI。Agent 消耗的 token 更少，每次运行也都能重复。适合 Agent 使用的 CLI 具有以下特点：

- 少量可组合、每个都完成真实工作的命令，而不是许多薄弱的小命令。
- 所有破坏性操作都提供 `--dry-run` 选项。
- 子命令逐步展示功能，而不是一次全部展开。
- 错误消息说明应该怎么做。
- 丰富的 `--help` 文本。
- JSON 等机器可读输出。

同时，让开发环境设置也能重复：预置数据、测试用户，以及一条每次都以相同方式启动环境的命令。

## 让验证技能保持可信 <a id="keep-the-verification-skill-honest"></a>

应用会变，功能地图也会过时。至少每天运行一次以下命令，最好通过定时自动化执行，让人不必记着：

```text
/maintain-verification-skill
```

[`/maintain-verification-skill`](../../skills/maintain-verification-skill/SKILL.md) 审计生成的技能：按验收目标和改动影响选择功能，查源码并实际操作相关路径。审计整张地图时覆盖所有功能。它最终只会给出三种结果之一。`clean` 表示本次范围内的必验行为均已通过，没有需要交付的内容。`changed` 表示一个包含已证明修正的 PR，范围限于验证技能自己的目录。`blocked` 指明阻塞。它绝不编辑产品代码。如果实际操作发现产品回归，就报告回归，而不是用文档编辑将其掩盖。

## 用形式化验证技能证明性质 <a id="prove-a-property-with-a-formal-verification-skill"></a>

验证技能证明你实际走过的路径。有些 bug 存在于没人走过的路径：两次重试重叠、写入途中锁过期、状态变化乱序到达。测试很少触及这些情况。对于这类 bug 代价高的代码，运行：

```text
/create-formal-verification-skill
```

[`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) 从代码中选择目标：代码作出的一项承诺，违反时会伤害用户，而测试很少覆盖使其失败的情况。它选择最值得验证的目标，不选最容易验证的目标。也可以指定一个区域或 bug，让它从那里开始：

```text
/create-formal-verification-skill 检查任务租约和重试逻辑。一个任务绝不能同时运行两次。
```

由问题决定工具。事件是否可能以错误顺序发生，适合用模型检查器检查小型设计模型；任何语言下，这类问题默认使用 TLA+。代码是否对每个输入都行为正确，适合直接运行于代码的验证器。如果没有支持所用语言的验证器，Agent 会说明，并用生成输入测试真实代码，而不是手写函数模型。必须对任意规模成立的性质，可能需要证明。Agent 会告诉你选择了什么工具，以及原因。

它验证一项性质。直接检查代码时，临时破坏实现，确认检查能发现错误；使用独立模型时，在模型中引入错误并取得反例，再分别说明模型与实现的对应关系有哪些自动证据、哪些经过人工核对、哪些仍待证明。如果当前代码已经违反性质，你会得到用代码自身术语描述的简短反例步骤。性质保持原样，因此发现也仍然是发现。除非你要求，否则不改变产品代码。

它写入项目本地技能，告诉下个 Agent：某项改动是否涉及被验证代码、如何用一条命令运行检查，以及如何区分真实 bug 与建模错误。交付前，生成器会按技能，对一个临时破坏该性质的改动执行一次，检查必须捕获它。交付说明包括验证了什么、使用的工具与边界、检查发现及未覆盖内容。通过只覆盖模型或所设边界，不覆盖整个系统。

技能还记录每项检查覆盖的代码，以及最近与其一致的 commit。绕过技能的合并和重构，可能使检查仍然通过，却描述着已经不存在的代码。之后运行 [`/maintain-formal-verification-skill`](../../skills/maintain-formal-verification-skill/SKILL.md)。它根据代码更新验证、重跑、证明每项更新后的检查仍能失败，并说明每次失败属于验证漂移还是代码 bug。

## 用状态图展示行为 <a id="show-the-behavior-as-a-statechart"></a>

模型术语中的反例能说服你。负责行为的 PM 或设计师，则需要用他们的语言看到它。运行：

```text
/statechart 用户离线编辑笔记时会看到什么
```

[`/statechart`](../../skills/statechart/SKILL.md) 根据 TLA+ 模型，绘制展示用户所见行为的 Mermaid 状态图，使图与被检查模型不会彼此漂移。读者的规则（“离线时绝不会看到 Synced”）成为不变量。图表标记每个违反规则的状态，报告用读者的语言给出到达它的最短路径。交付前，Agent 会在真实代码中复现每条 bug 路径，避免将建模错误作为 bug 交给读者。

## 创建 PR <a id="open-the-pr"></a>

```text
/poteto-mode 创建 PR。使用小而有序的 commit，将证据放进描述。
```

[Opening a PR playbook](../../skills/poteto-mode/playbooks/opening-a-pr.md) 在 worktree 中工作，将工作 rebase 为小而有序的 commit，整理 diff，用 unslop 清理文字，并返回 PR 链接。五个范围狭窄的 PR 胜过一个臃肿的 PR；后续改动采用 stacked PR，胜过让一个分支不断膨胀。

## 用 Babysit 将 PR 推进到可合并 <a id="drive-the-pr-to-merge-ready-with-babysit"></a>

PR 一创建就会开始累积阻塞：检查失败、审核者留言、主干前进。将这些持续变化交给 [Babysit playbook](../../skills/poteto-mode/playbooks/babysit.md)：

```text
/poteto-mode 持续照看这个 PR，让它通过检查。
```

Babysit 使用随附的 GitHub 监视器，或在 Origin CLI 可用时使用它，持续观察 PR，并依次处理阻塞：先冲突，再审核讨论串，最后 CI。所有已知修复集中到一次 push，让检查只重启一次，而不是每修一项就重启。评论分诊保持怀疑，因为人和 bot 会把真实发现与噪声放在同一列表中。真实发现得到修复；噪声则通过在讨论串发布反证予以驳回。如果只想知道状态，缩小请求，Babysit 会回答而不启动循环：

```text
/poteto-mode 检查 PR 123。还有什么未完成？
```

Babysit 在可合并状态停止。即使全部检查通过，也绝不合并，因为合并是另一个决定。

## 用 Shipping 合入 stacked PR <a id="land-the-stack-with-shipping"></a>

检查通过不等于安全。准备好合入时，明确说出来：

```text
/poteto-mode 合入这组 stacked PR。
```

[Shipping playbook](../../skills/poteto-mode/playbooks/shipping.md) 在启动任何合入动作前，独立验证每个 PR。每个 PR 由一个新的 Agent 实际证明行为，判断改动的 Agent 永远不是编写它的那个。随后，Shipping 只从最底部开始，逐个合入连续通过验证的 PR；默认通过 GitHub，Origin CLI 可用时则使用 Origin，并报告第一个中断验证链的 PR。位于未验证 PR 上方的已验证 PR 必须等待，因为合并它会将下方缺口一并带入。

下一页：[在你睡觉时运行工作](./07-overnight.md)。
