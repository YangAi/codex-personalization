# pstack

我是 [poteto](https://x.com/poteto)。我不是总裁或 CEO，但曾在 Meta、Netflix 和 Cursor 与数百万行代码打交道。我也是 React 核心团队成员，参与构建和维护 React Compiler。

越来越多人觉得 AI 写了太多劣质代码。我同意。我不想像一个由二十个劣质代码制造者组成的团队那样交付。只有吞吐量、没有质量，不是我追求的目标。想要快，先做深。

**pstack 是我的回答。**这些就是我每天在 Cursor 交付高质量代码时使用的技能。它将 Cursor 变成真正的工程团队。目标不是最大化代码行数，恰恰相反。pstack 帮助你写更少、但质量更高的代码。

**pstack 让你放心并行。**当你能深入打磨一个 Agent，并信任它写出良好、可验证的代码时，才真正能放心并行。用 `poteto-mode` 启动多个 Agent，相信它们会在工作中应用严谨的工程原则。

**Cursor 让你兼得各家之长。**每个前沿模型都有优缺点。pstack 可以配合任何模型。事实上，我的很多技能使用多模型工作流，发挥各模型的独特优势。

Fork 它，改进它，让它适合你。欢迎 PR！

## 安装 <a id="install"></a>

```bash
/add-plugin pstack
```

在 Claude Code 中：

```bash
/plugin marketplace add cursor/plugins
/plugin install pstack@cursor-plugins
```

Claude Code 默认关闭第三方 marketplace 的自动更新，因此 pstack 会停留在你安装的版本。要启用自动更新，运行 `/plugin`，打开 **marketplaces** 标签页，选择 `cursor-plugins`，再选择 **enable auto-update**。要手动更新一次，运行 `claude plugin update pstack@cursor-plugins`。

Claude Code 为插件命令和 Agent 添加前缀，因此 `/poteto-mode` 在那里是 `/pstack:poteto-mode`。[Claude Code 适配器](./docs/harness/claude-code.md) 映射其他所有 Cursor 名称。在 Claude Code 中，`/pstack:setup-pstack` 将模型选择写入 `~/.claude/rules/pstack-models.md`；需要 Bugbot 或 Automations 等 Cursor 专有功能的步骤，会被跳过，并用一句话说明。

Claude Code 从仓库根目录的 [`harness/pstack/`](https://github.com/cursor/plugins/tree/main/harness/pstack) 安装生成的 pstack 副本，包括本 README 和指南。修改 pstack 后，从仓库根目录运行 `node scripts/generate-pstack-harness-trees.mjs`，并提交结果。生成副本过时时，CI 会失败。

## 开始使用 <a id="get-started"></a>

两步即可：

1. 运行 [`/setup-pstack`](./skills/setup-pstack/SKILL.md)，选择推理预算和想用的模型。
2. 进行任何需要严谨处理的工作时，使用 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)。

第一次使用？[pstack 指南](./docs/guide/README.md) 会带你完成第一个真实任务，从设置、提示词，一直到验证和通宵运行。遇到困难或不确定哪个技能适合？询问 [`/poteto-help`](./skills/poteto-help/SKILL.md)。

就是这样。其他技能按场景使用，模式技能会在需要时替你调用。默认情况下，模式按模型长处分配工作：代码执行者（feature、refactoring、bug fix、perf、hillclimb）使用 Grok，而最困难的改动、文字和判断使用 Opus 5.5。默认面板是 Opus 5.5 / Grok。[`/setup-pstack`](./skills/setup-pstack/SKILL.md) 可以修改其中任何选择。

## 用法 <a id="usage"></a>

任务开始时使用 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)。它读取请求，从一组 playbook 中选择，并按步骤需要运行其他技能。

输入任务前，先选择 `/poteto-mode`，位置在 `/` 菜单中，让 Cursor 将技能附加到消息上。

### 直接使用 [`/poteto-mode`](./skills/poteto-mode/SKILL.md) <a id="just-use-poteto-mode"></a>

这个技能是主要快捷入口。需要 Agent 做严谨工程工作时，我都会用它。它包含 23 个 playbook：

```
/poteto-mode 这个 PR 有个隐蔽 bug：即使空闲时，滚动位置也会每隔 750ms 漂移。先复现，
再修复和验证。
```

```
/poteto-mode 我要睡觉了。即使 CI 偶发失败，也要合入 stacked PR。我希望所有内容
在早晨之前合并。
```

<details>
<summary>23 个 playbook</summary>

| playbook | 用途 |
|---|---|
| [investigation](./skills/poteto-mode/playbooks/investigation.md) | 只读问题：x 如何工作，y 为什么这样构建，我们是否确定。 |
| [bug fix](./skills/poteto-mode/playbooks/bug-fix.md) | 复现缺陷，找到根因，并以运行时证据完成修复。 |
| [perf](./skills/poteto-mode/playbooks/perf-issue.md) | 追踪已测量的缓慢，对照基线改进。 |
| [hillclimb](./skills/poteto-mode/playbooks/hillclimb.md) | 围绕目标持续、科学地改进一个指标，循环检验假设，测量前后变化，每项接受的改进一个 commit。 |
| [runtime forensics](./skills/poteto-mode/playbooks/runtime-forensics.md) | 通过观测诊断实时症状，例如泄漏、空闲 CPU 空转或异常。 |
| [trace forensics](./skills/poteto-mode/playbooks/trace-forensics.md) | 诊断已捕获的性能分析产物，例如 cpuprofile、trace、spindump、heap snapshot。 |
| [feature](./skills/poteto-mode/playbooks/feature.md) | 基于明确命名的数据结构，构建新行为或改变行为。 |
| [refactoring](./skills/poteto-mode/playbooks/refactoring.md) | 保持行为不变，调整结构或形态。 |
| [prototype](./skills/poteto-mode/playbooks/prototype.md) | 通过一次性草图，以低成本作出设计或行为决定，或通过观察解决需实证判断的分歧。 |
| [visual parity](./skills/poteto-mode/playbooks/visual-parity.md) | 两种实现之间逐像素精确的 UI 一致性。 |
| [authoring a skill](./skills/poteto-mode/playbooks/authoring-a-skill.md) | 编写或编辑 SKILL.md。 |
| [eval](./skills/poteto-mode/playbooks/eval.md) | 以盲测检查技能或提示词改动如何影响 Agent 行为。 |
| [babysit](./skills/poteto-mode/playbooks/babysit.md) | 将 PR 或 stacked PR 推进到可合并：处理冲突、审核讨论串和 CI。 |
| [shipping](./skills/poteto-mode/playbooks/shipping.md) | 独立验证已通过检查的 stacked PR，再从底部合入连续验证通过的部分；默认通过 GitHub，Origin 可用时使用 Origin。 |
| [autonomous run](./skills/poteto-mode/playbooks/autonomous-run.md) | 不停顿地将长任务推进到完成。 |
| [orchestrate](./skills/poteto-mode/playbooks/orchestrate.md) | 将常驻项目交给一个协调聊天：跨多天、许多 stacked PR、成组子 Agent。 |
| [autopilot-full](./skills/poteto-mode/playbooks/autopilot-full.md) | 每个 PR 一个负责人，将独立 PR 推进到合并。一组验证者检查每个代码就绪版本，补丁后续每次变化都有新的检查。 |
| [autopilot-stack](./skills/poteto-mode/playbooks/autopilot-stack.md) | 不执行合并的 autopilot-full。实现并验证 PR，交操作者审核和合入；PR 只堆叠在它所依赖的 PR 上。 |
| [session pickup](./skills/poteto-mode/playbooks/session-pickup.md) | 恢复或接手先前 Agent 尚未完成的工作。 |
| [pause safely](./skills/poteto-mode/playbooks/pause-safely.md) | 干净地暂停进行中的工作，使其可在之后恢复。 |
| [multi-phase plan](./skills/poteto-mode/playbooks/multi-phase-plan.md) | 跨阶段或 stacked PR 的工作。 |
| [worktree cleanup](./skills/poteto-mode/playbooks/worktree-cleanup.md) | 通过安全关口，清理已合并或已放弃的 worktree 及过时 iOS simulator，回收磁盘。 |
| [opening a pr](./skills/poteto-mode/playbooks/opening-a-pr.md) | 从小而有序的 commit 创建就绪 PR，标题遵循 Conventional Commits，正文采用简报式表达。在每个其他 playbook 结束时调用。 |

</details>



调用后，它会：

1. 将任务匹配到一个 [playbook](./skills/poteto-mode/playbooks/)，打开待办列表，并将该 playbook 的步骤逐字复制为最前面的项目。
2. 每个步骤开始时，路由到其他技能。
3. 写出经过 unslop 整理、面向使用者和维护者的回复。

完整规则和 playbook 位于 [`skills/poteto-mode/SKILL.md`](./skills/poteto-mode/SKILL.md)。

要让 [`/poteto-mode`](./skills/poteto-mode/SKILL.md) 跨轮次持续启用，从 `/` 菜单选择后按 Option+Enter（Mac）或 Alt+Enter（Windows），而不是 Enter。这样会创建 [Custom Mode](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode)，Cursor 在 Agents Window 和 CLI 中提供此能力。它会在每一轮留在上下文中，直到退出模式。普通 Enter 只将它附加到一条消息。

[`/poteto-mode`](./skills/poteto-mode/SKILL.md) 与 Cursor 的 `/loop` 命令配合非常好。你可以让 Cursor 工作很多小时，而不牺牲严谨性。

## 技能 <a id="skills"></a>

[`/poteto-mode`](./skills/poteto-mode/SKILL.md) 会在步骤需要时替你运行其中大多数（`how`、`why`、`architect`、`arena`、`swarm`、`interrogate`、`unslop`、`no-comments`、`technical-writing`、`tdd` 和原则）。下表用于你想直接调用某个技能时：

```
/how 我们如何取消运行？逐个查询待取消的运行时，是否存在 n+1？
```

```
/interrogate 审核这个 PR。
```

<details>
<summary>全部技能</summary>

| 技能 | 适用时机 |
|---|---|
| [`/poteto-mode`](./skills/poteto-mode/SKILL.md) | 任何非简单任务的默认入口。 |
| [`/poteto-help`](./skills/poteto-help/SKILL.md) | 刚接触 pstack，或不确定哪个技能、playbook、原则适合。它了解你要做什么，回答对应部分，并给出可输入的提示词。只有输入 `/poteto-help` 时才运行。 |
| [`/in-your-own-words`](./skills/in-your-own-words/SKILL.md) | 希望 Agent 开始前复述你的目标和问题。只有输入 `/in-your-own-words` 时才运行。 |
| [`/sharpen`](./skills/sharpen/SKILL.md) | 发送前，希望提示词更深入而非更冗长：顶尖专业人士会做哪些未被要求的事、从什么原始材料开始、使用哪些方法和工具，以及什么外部检查能证明结果正确。返回改写后的提示词，保留你的选择空间，不执行任务。只有输入 `/sharpen` 时才运行。 |
| [`/how`](./skills/how/SKILL.md) | 希望有人带你理解子系统如何工作。 |
| [`/why`](./skills/why/SKILL.md) | 想知道为什么这样构建。运行时发现可用 MCP，并并行查询各证据类别：版本控制、issue 跟踪器、长篇文档、实时聊天、基础设施可观测性、错误跟踪、分析仓库。 |
| [`/recall`](./skills/recall/SKILL.md) | 开始或恢复工作，希望根据自己的聊天历史和共享记录重建某个主题的近期上下文，得到简洁的现状简报。 |
| [`/ketchup`](./skills/ketchup/SKILL.md) | 希望用平实语言和小型图示了解本聊天自上次发言以来的变化，并列出所有待你处理的事项，让你只凭回复就能决定，即使这会让回复变长。 |
| [`/ketchup-video`](./skills/ketchup-video/SKILL.md) | 希望将 `/ketchup` 近况更新做成带字幕的简短幻灯片视频，并在下方用文字列出待决定事项。 |
| [`/blast-radius`](./skills/blast-radius/SKILL.md) | 改动看起来很小，但想知道还可能破坏什么，并通过运行代码证明使它安全的那个事实，而不是只作断言。 |
| [`/architect`](./skills/architect/SKILL.md) | 将要编写跨函数边界的代码，希望先确定调用方用法、类型和模块结构。 |
| [`/arena`](./skills/arena/SKILL.md) | 希望对同一件事并行尝试 N 次，再取各自最好的部分。 |
| [`/swarm`](./skills/swarm/SKILL.md) | 希望 N 个 worker 并行处理不同切片或竞赛，再汇总为一份报告。 |
| [`/interrogate`](./skills/interrogate/SKILL.md) | 已有 diff，希望不同模型尝试使其失败，只保留实际运行证明的发现。 |
| [`/automate-me`](./skills/automate-me/SKILL.md) | 希望根据自己的真实工作方式，起草个人 `-mode` 技能。 |
| [`/make-bot-ui`](./skills/make-bot-ui/SKILL.md) | 希望构建页面或面板，让按钮通过 webhook 唤醒 Grok Bot，包括 sender key 交接及 Tailscale。 |
| [`/setup-pstack`](./skills/setup-pstack/SKILL.md) | 希望选择 pstack 各角色的模型。它检测模型并写入配置规则。 |
| [`/reflect`](./skills/reflect/SKILL.md) | 一个长任务已交付，希望将做法沉淀为技能修改。 |
| [`/correct`](./skills/correct/SKILL.md) | 不断纠正 Agent 的同类错误。它挖掘历史中的错误类别，在最高可行层次修复每类错误（先架构，再类型、lint 和 CI，再测试，最后文档），并维护规则与执行机制的对应表。 |
| [`/teach`](./skills/teach/SKILL.md) | 希望真正理解改动或子系统，而不只是获得摘要。运行 how + why，将结果组织成平实解释，通过一张接一张的图建立理解。 |
| [`/tdd`](./skills/tdd/SKILL.md) | 正在修 bug，而且有低成本本地测试路径。先写失败测试，再修复。 |
| [`/benchmark-checklist`](./skills/benchmark-checklist/SKILL.md) | 已运行 benchmark 或测量了加速、回归。在报告或据此行动前，审查数字的限制因素、调优、错误、重复运行和端到端相关性。 |
| [`/no-comments`](./skills/no-comments/SKILL.md) | 审核前清理注释；派发 Comment Sicko，修复接受的发现，并为声称的约束提出编码方式。 |
| [`/typescript-best-practices`](./skills/typescript-best-practices/SKILL.md) | 正在阅读或编辑 TypeScript。将 type-system-discipline 原则落实到语法。 |
| [`/figure-it-out`](./skills/figure-it-out/SKILL.md) | 没有随附 playbook 适合。为任务设计严谨、可审计的 playbook。 |
| [`/show-me-your-work`](./skills/show-me-your-work/SKILL.md) | 希望有可审核的决策轨迹。将决策记录到可提交的 TSV 中。 |
| [`/create-verification-skill`](./skills/create-verification-skill/SKILL.md) | 项目没有通过脚本证明应用行为的方法。为任何语言或平台生成带功能地图的项目本地 verify 技能。 |
| [`/maintain-verification-skill`](./skills/maintain-verification-skill/SKILL.md) | verify 技能的功能地图与应用发生漂移。执行一轮源码检查和一次实际操作，最多产生一个包含已证明修正的 PR。 |
| [`/create-formal-verification-skill`](./skills/create-formal-verification-skill/SKILL.md) | 测试无法触及使竞态、重试、状态机、解析器或不安全代码出错的情况。用适合的工具验证一项性质，并生成项目本地技能，以便每次改动后重查。 |
| [`/maintain-formal-verification-skill`](./skills/maintain-formal-verification-skill/SKILL.md) | 形式化验证覆盖的代码自上次检查后发生变化。更新模型、工具或性质以匹配代码，重跑，并说明每次失败属于验证漂移还是代码 bug。 |
| [`/statechart`](./skills/statechart/SKILL.md) | 行为负责人需要看到行为，而不只是读规约。检查 TLA+ 模型，将用户所见绘制为 Mermaid 状态图，标记每个违反规则的状态，并给出到达它的最短路径。 |
| [`/unslop`](./skills/unslop/SKILL.md) | 整理文字，去除 AI 写作痕迹。 |
| [`/bro`](./skills/bro/SKILL.md) | 希望用平实人话、不堆术语，复述上一条消息。 |
| [`/technical-writing`](./skills/technical-writing/SKILL.md) | 用于文档、RFC、README、PR 描述和 commit 消息的分层标准：Diátaxis + Google developer style + STE + Global English。 |

</details>



### 示例 <a id="examples"></a>

大多数时候，我在任务开始时输入 [`/poteto-mode`](./skills/poteto-mode/SKILL.md)，让它路由到 playbook。其他技能按步骤需要触发。也有少数技能我会直接使用。


<details>
<summary>全部示例</summary>

```
bug fix:           /poteto-mode 这个 PR 有个隐蔽 bug：即使空闲时，滚动位置也会每隔 750ms
                   漂移。先复现，再修复和验证。
perf:              /poteto-mode 即使已经做了虚拟化，大列表仍要一两秒才能加载。
                   运行 CPU trace，告诉我为什么。
feature:           /poteto-mode 在 feature flag 后实现一个小功能。验证它确实有效。
prototype:         /poteto-mode 为 Markdown 渲染器做两个原型，供我们比较。
                   每个原型派发一个 Agent。
multi-phase:       /poteto-mode 将这些技能作为插件开源。不能泄露内部内容，在临时目录
                   中工作，先给我看依赖图。
overnight run:     /poteto-mode 我要睡觉了。即使 CI 偶发失败，也要合入 stacked PR。我希望
                   所有内容早晨前合并。
babysit:           /poteto-mode 检查 PR 123。还有什么未完成？
visual parity:     /poteto-mode 开启这个标志时，行间距过大。第二张图
                   是正确的。复现并修复，直到一致。
figure it out:     /poteto-mode 我要离开一会儿。将所有调用方从同步 store 迁移到
                   新的异步 store，保持行为完全一致。我希望回来后可以信任
                   这项工作已经正确完成。
how:               /how 我们如何取消运行？逐个查询待取消的运行时，是否存在 n+1？
why:               /why 这个 feature flag 为什么还没打开？
architect:         设计这套观测，使其信号明确且无误报。先用 /architect
                   处理。
arena:             /arena 将我的提示词原样送进 arena。我想将它们的提案
                   与你的比较。
swarm:             /swarm 根据各自的 check.sh，检查 packages/ 下每个包。每个包一个
                   worker。汇总成一份报告。
interrogate:       /interrogate 审核这个 PR。
tdd:               /tdd 实现
unslop:            能否用 unslop 整理并精简新改动？
reflect:           /reflect 这次太久了。记录学到的内容，避免下次运行
                   重蹈覆辙。
correct:           /correct
show-me-your-work: /show-me-your-work 记录决策轨迹，让我回来后可以审核。
automate-me:       /automate-me
help:              /poteto-help 我应该用哪个技能审核这个分支？
```

</details>

## `poteto-agent` 与 Comment Sicko 子 Agent <a id="the-poteto-agent-and-comment-sicko-subagents"></a>

[`/poteto-mode`](./skills/poteto-mode/SKILL.md) 在收到它的聊天中运行。该聊天负责 playbook、待办列表及每次子 Agent 派发。

pstack 还提供 [`subagent_type: "poteto-agent"`](./agents/poteto-agent.md)，作为运行中派发执行者的包装。它在做任何工作前，会完整读取 `poteto-mode`，包括内联原则索引。替换为 `generalPurpose` 会跳过这次读取并导致偏离。不要派发 `poteto-agent` 来运行 playbook 本身。

[`/poteto-mode`](./skills/poteto-mode/SKILL.md) 和 [`subagent_type: "poteto-agent"`](./agents/poteto-agent.md) 通过同一个包装路由。

pstack 还提供 [Comment Sicko](./agents/comment-sicko.md)，一个以 `subagent_type: "comment-sicko"` 使用的只读注释审核者。通常通过 [`/no-comments`](./skills/no-comments/SKILL.md) 调用，不直接调用。

## 原则 <a id="principles"></a>

24 个简短技能，每个一条原则。`poteto-mode` 内联索引它们，在任务开始时读取该索引。独立文件让其他技能能按名称引用原则，也让索引能指向每条完整规则。

<details>
<summary>全部 24 条原则</summary>

| 原则 | 分组 | 规则 |
|---|---|---|
| [laziness-protocol](./skills/principle-laziness-protocol/SKILL.md) | 核心 | 优先删除，并采用能解决问题的最小改动。 |
| [foundational-thinking](./skills/principle-foundational-thinking/SKILL.md) | 核心 | 写逻辑前应用：选择核心类型和数据结构，安排骨架与功能工作的顺序，明确并发参与者共享什么。把数据结构选对，让下游代码变得自然。 |
| [redesign-from-first-principles](./skills/principle-redesign-from-first-principles/SKILL.md) | 核心 | 重新设计时，将需求视为从第一天就存在的基础假设，而不是后来外挂。 |
| [attack-the-premise](./skills/principle-attack-the-premise/SKILL.md) | 核心 | 共享同一前提的两次或更多修复都未通过同一关口时应用。写下前提，在下一次依赖它的修复前直接检验。 |
| [subtract-before-you-add](./skills/principle-subtract-before-you-add/SKILL.md) | 核心 | 先删除冗余、重复校验器和桩引用，再在更简单的基础上构建。 |
| [minimize-reader-load](./skills/principle-minimize-reader-load/SKILL.md) | 核心 | 计算问题与答案之间的层数，以及读者脑中的隐藏状态；合并只有一个调用者的包装，缩小可变范围。 |
| [outcome-oriented-execution](./skills/principle-outcome-oriented-execution/SKILL.md) | 核心 | 用于具有明确阶段边界的计划性重写和迁移。收敛到目标架构；不要用最终会丢弃的兼容代码维持平滑中间状态。 |
| [experience-first](./skills/principle-experience-first/SKILL.md) | 核心 | 优先用户体验而非实现便利；宁可交付更少但打磨好的功能，也不要更多粗糙功能。 |
| [exhaust-the-design-space](./skills/principle-exhaust-the-design-space/SKILL.md) | 核心 | 作出承诺前，制作 2–3 个竞争原型并排比较。 |
| [build-the-lever](./skills/principle-build-the-lever/SKILL.md) | 核心 | 适用于任何非简单工作，不限于批量工作：编辑、迁移、分析、检查。构建完成工作或证明结果的工具（codemod、脚本、生成器，或子 Agent 遵循的技能），而不是手工完成。工具就是审核者可重跑的产物。 |
| [model-the-domain](./skills/principle-model-the-domain/SKILL.md) | 架构 | 用结构编码领域，而不是散落的条件判断。 |
| [boundary-discipline](./skills/principle-boundary-discipline/SKILL.md) | 架构 | 将保护集中在系统边界（CLI、配置、网络、外部 API）；信任内部类型，将业务逻辑放在纯函数中。 |
| [type-system-discipline](./skills/principle-type-system-discipline/SKILL.md) | 架构 | 让非法状态无法表达，为有语义的基础类型加品牌，在边界解析外部数据，穷尽变体，从权威 schema 派生类型。 |
| [make-operations-idempotent](./skills/principle-make-operations-idempotent/SKILL.md) | 架构 | 无论此前是否只运行一部分，都收敛到相同最终状态。 |
| [migrate-callers-then-delete-legacy-apis](./skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | 架构 | 在同一轮迁移调用方并删除旧 API，而不是保留兼容层。 |
| [separate-before-serializing-shared-state](./skills/principle-separate-before-serializing-shared-state/SKILL.md) | 架构 | 先消除共享；只有单一共享写入者是真实不变量时，才从结构上串行化。 |
| [prove-it-works](./skills/principle-prove-it-works/SKILL.md) | 验证 | 完成任务后、宣告完成前应用。对照真实产物验证（运行功能、读取实际值、检查 diff），而不是替代指标、自我报告或“能编译”。 |
| [fix-root-causes](./skills/principle-fix-root-causes/SKILL.md) | 验证 | 将每个症状追溯到系统最先出错的位置，在那里修复。保护只有在处理的状态合法时才是修复。 |
| [sequence-verifiable-units](./skills/principle-sequence-verifiable-units/SKILL.md) | 验证 | 用于多步骤工作（批量处理、迁移、相似编辑），以及 commit 和 PR 的堆叠方式。拆成每个都以可验证状态结束的小单元，检查后再做下一个，并安排交付顺序，让审核者能沿序列看到证据。 |
| [test-behavior-not-implementation](./skills/principle-test-behavior-not-implementation/SKILL.md) | 验证 | 编写、修改或保留测试时应用。断言代码使用者能观察到的行为，让测试在行为损坏时失败，仅内部改变时仍通过。 |
| [explain-the-number](./skills/principle-explain-the-number/SKILL.md) | 验证 | 信任、报告或依据测量数字行动前应用：加速、回归、吞吐量、延迟或 eval 结果。找出限制因素，并排除实际测量的不是预想工作的可能。 |
| [guard-the-context-window](./skills/principle-guard-the-context-window/SKILL.md) | 委派 | 将批量内容交给子 Agent；主聊天保留摘要，不保留原始数据。 |
| [never-block-on-the-human](./skills/principle-never-block-on-the-human/SKILL.md) | 委派 | 先推进、展示结果，让人在事后纠正方向；只为不可逆操作保留确认。 |
| [encode-lessons-in-structure](./skills/principle-encode-lessons-in-structure/SKILL.md) | 元原则 | 将规则编码为 lint、元数据标志、运行时检查或脚本，而不是更多文字。 |

</details>

## 未随本插件提供的内容 <a id="not-shipped-here"></a>

`poteto-mode` 引用但未打包的一些内容：

- `/deslop` 和 `deslop` 技能随 `cursor-team-kit` 插件提供。
- `control-cli`（用于 CLI 和 TUI）及 `control-ui`（用于浏览器、Electron、Web）也随 `cursor-team-kit` 提供。
- `/create-skill` 是 Cursor 内置功能。Cursor 也内置了观察 PR 的 `/autopilot`；在 `poteto-mode` 中，PR 状态请求改为进入 [babysit playbook](./skills/poteto-mode/playbooks/babysit.md)。

想获得完整能力集，可在 pstack 之外同时安装 `cursor-team-kit`。

## 为什么没有规划技能？ <a id="why-are-there-no-planning-skills"></a>

Cursor 已有很好的 Plan Mode，能与 pstack 很好地配合。但就我个人而言，我不相信规划。最好的规约是代码。如果确实想制订计划，[`/poteto-mode`](./skills/poteto-mode/SKILL.md) 可以处理，但这不是默认选择。

## 使其适合自己 <a id="make-it-yours"></a>

`poteto-mode` 是我的风格。你未必想完全照搬。

输入 [`/automate-me`](./skills/automate-me/SKILL.md)。它挖掘近期对话记录，根据真实工作方式起草 `<your-name>-mode` 技能，并在底层通过 pstack 路由。你保留 pstack 作为基础，最终在 `poteto-mode` 旁拥有自己的路由技能。

模型也可配置。输入 [`/setup-pstack`](./skills/setup-pstack/SKILL.md)。它检测你有权使用的模型，写入一条始终应用的小规则，将每个角色（代码、判断、审核面板）映射到模型。每个技能都读取它，规则缺失时回到合理默认值，因此只需覆盖你想改的部分。

默认值变化后，之前写入的规则仍会固定旧默认值。删除那些角色行或整个文件，再次运行 `/setup-pstack`。重跑会保留模型与默认值不同的角色。

## 自动化 <a id="automations"></a>

pstack 还提供尚未启用的 [benny 自动化包](./automations/benny/)。benny 分诊 Slack 问题报告，再用真实 UI 证据复现并修复已确认 bug。其文件不注册为 slash 技能。

要设置它，让 Cursor 读取 [`FOR_AGENTS.md`](./automations/benny/FOR_AGENTS.md)。设置会将包复制到目标仓库的 `.cursor/automations/benny/`，在那里启用 pstack 共享技能，并将用户配置保存在复制的包之外。benny 运行于 Cursor Automations，因此仅支持 Cursor。

## 许可证 <a id="license"></a>

MIT
