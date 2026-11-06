### Multi-phase or multi-PR plan

**你负责计划，不负责代码。计划是一份清单，负责人逐项执行，操作者根据证据审计。** 计划就是交付物，不要实施。

1. 改动只有一两个文件，且方法显而易见时，跳过计划。说明这一点，然后停止。
2. 编写计划前，通过原型解决未决问题。每个问题都运行 `playbooks/prototype.md`。保留分支、SHA 和截图，放入附录 A。业务选择遵循主入口的“自主性”规则：默认模式下，把运行无法决定的关键产品或偏好选择交给操作者；已明确委托的 Autonomous run 中自行选择、记录理由并事后汇报，用户保留的决定除外。见 **never-block-on-the-human** 原则技能。本流程仍只交付计划；第 7 步的执行关卡保持有效。
3. 使用 Subagent 探索，设置 `subagent_type: "poteto-agent"`，并按 Subagent 一节显式指定模型，见 **guard-the-context-window** 原则技能。按 Subagent 一节，为每个 Subagent 选择适合任务的推理档位以及快速或标准速度。每个返回文件引用、惯例、测试命令和入口。不内联倾倒内容。
4. 将下面的骨架复制到计划文件，并填满每个占位符。除非操作者指定路径，否则写到 Agent 存储的 `docs/` 下。保留每个标题和子块，并保持所示顺序。每个 PR 一节。一个 PR 是一项有自己证据的改动，见 **sequence-verifiable-units** 原则技能。在 **How to read this** 中写明执行流程。执行可以合并时选 `playbooks/autopilot-full.md`。由操作者合并 PR 时选 `playbooks/autopilot-stack.md`。持续项目计划采用 `playbooks/orchestrate.md`。
5. 完整遵循 `/technical-writing` 编写，再应用 `/unslop`。正文只采用一种 Diátaxis 模式，即 How-to。解释与参考资料放入附录。每个标题都说明任务或发现。不使用长破折号，不用冒号连接句中成分。
6. 运行 `node pstack/skills/poteto-mode/scripts/check-plan.mjs <plan.md>`，修复它输出的每一行问题，见 **encode-lessons-in-structure** 原则技能。
7. 交付。贴出计划路径和脚本输出，然后停止。只有操作者明确允许开始后，才按计划指定的执行流程实施。

**验证。** 仅有测试不足以构成充分验证。只有 Unit、Live 和 Perf 复选框全部勾选，一个 PR 才算已验证。这句话就是验证规则。每个验证块都以它开头。Live 块是强制要求。按 **swarm** 技能，在 PR Head 上安排十条验证路径，通过对应控制技能操作真实界面或运行载体，使用 `swarm workers` 模型，默认 `grok-4.7-xhigh-fast`。每条路径对应一个复选框，包含具体场景、保存的截图和通过条件。其中一条是 **Regression lane against trunk.**，在主干和 Head 上运行同一个关键场景。如果主干没有该功能，该路径记录这一事实，并检查 Diff 新增的行为及用户等待的最终状态，不要编造主干结果。性能关卡是双边的，主干和 Head 都必须产出指定指标。如果主干没有该功能，还要隔离 Diff 新增的工作，为这部分工作以及用户等待的端到端状态设定绝对预算。不要对不同场景声称相对比率。Perf 块写明指标、交错执行的探测、先测得的主干基线，以及带有失败数值阈值的规则。改变交互的 PR 必须经过 Review Gate。合并前，操作者在聊天中通过截图和视频审阅。不改变交互的 PR 写入 `**Review gate.** None. <PR id> is not review-gated.`，其下不放复选框。

**控制技能。** 按界面或运行载体选择。浏览器、Electron 和 Web UI 使用 `control-ui`，来自 `cursor-team-kit`。CLI 和 TUI 使用 `control-cli`，来自 `cursor-team-kit`。原生移动端使用仓库已有的 Simulator 驱动技能。触及两个界面或运行载体的 PR，要在两者上都安排验证路径。没有控制技能的界面或运行载体，在附录 C 中列为风险；其 Live 块仍须写明每条路径如何操作它。

````markdown
# <Program> 计划

<少于十行。说明改变什么、面向谁、项目计划落实的规则，以及按顺序排列的 PR ID。>

## How to read this

One box is one unit of work. Every box names the evidence that checks it. 嵌套复选框是上一级复选框的子步骤。Check a box only when its evidence exists，证据可以是文件、日志行、截图、测试运行或 SHA。正文是操作指南，附录负责解释和记录。

项目计划运行 `pstack/skills/poteto-mode/playbooks/<执行流程文件名>.md`。<谁负责合并，以及哪些 PR ID 属于操作者保留的事项，只推进到可合并。>

Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked.

## Program checklist

### Arm the program

- [ ] 向操作者说明协议和本计划，然后停止。只有操作者明确允许开始，才启动执行。
- [ ] 项目计划启动及每次触发时都核对流程来源。Codex 从本次选定的 astack 安装版本读取流程和技能，项目控制技能从项目声明的位置读取。以下主干命令仅用于 Cursor。
  - [ ] `git show origin/main:pstack/skills/poteto-mode/playbooks/<执行流程文件名>.md`
  - [ ] `git show origin/main:pstack/skills/swarm/SKILL.md`
  - [ ] `git show origin/main:<控制技能路径>`
  - [ ] `git show origin/main:pstack/skills/poteto-mode/playbooks/opening-a-pr.md`
  - [ ] `git show origin/main:pstack/skills/<本计划使用的其他独立技能>`
- [ ] 操作者允许开始后，使用下方提示词启用 `/loop 1h` 审计。Codex 按本次 astack 安装包的 `docs/harness/codex.md#loop` 将每小时 heartbeat 绑定当前对话；把实际安装路径带入提示，读回登记结果。计划阶段只列出这一步。
- [ ] 逐字使用此触发提示词。"从本计划指定的宿主来源重新读取执行流程。对照它审计当前操作，并在本次触发中修正偏差。探查每条活跃验证路径，只根据实际副作用判断进展。停止卡住的路径；替换写入执行者前，确认旧 Agent 及其相关写入操作已停止，再派发替代者。无法确认时报告该任务阻塞，不另开分支或竞速接管，其他独立任务继续。随后，仅当审计发现之前状态消息尚未报告的已跟踪变化时，才在聊天中向操作者发送简短 status message，例如打开 PR、代码就绪的 Head、某轮启动或结束、判定、合并、卡住的 Agent 及采取的动作、阻塞新增或解除，或者只有操作者能作的决定。逐项说明这些变化，不说其他内容。不重复表格、已合并列表或未变化的阻塞。如果审计没有发现这些变化，结束轮次且不输出回复文字。无论哪种情况，都在决定记录中记下本次触发的一行。该行写明报告的事项，或注明没有事项。"
- [ ] 操作者要求暂缓或停止时，立即向每位负责人发送零写入命令。

### Spawn owners

- [ ] 每个 PR 派发一位负责人，承担执行流程规定的完整生命周期。
- [ ] 遵循此依赖图。只有父 PR 合并后才开始依赖工作；如果执行流程采用堆叠，则将其基于父分支。
  - [ ] <PR id> 和 <PR id> 相互独立且先行。两者都从 `main` 创建分支。
  - [ ] <PR id> 在 <PR id> 之后。
- [ ] 守住文件边界。<PR ID 或类别> 只触及 `<glob>`。
- [ ] 守住 Review Gate。<PR ids> 改变交互。它们在合并前等待操作者在聊天中通过截图和视频审阅。

### PR mechanics，适用于每个 PR

- [ ] 统一确定一次代码托管平台。默认 `gh`；如果 `command -v origin` 成功且 Origin 能解析仓库，所有 PR 操作都用 `origin pr`。记录任何回退到 `gh` 的情况。绝不要求 `gt`。
- [ ] 按 **Opening a PR** 核对仓库约定与授权，将实际 base、分支、Draft/Ready、推送及合并条件写进各负责人任务。堆叠且仓库允许时子 PR 指向父分支。
- [ ] 向 PR 推送前，运行一次仓库的 Lint 和 Typecheck。推送时保持 Hook 开启。
- [ ] 每次 Commit 前运行 `/deslop`，手写源码改动由实现者执行 `no-comments`，Review 前只补查增量。
- [ ] 按 `../references/bugbot-triage.md` 分诊每条 Bugbot 和安全审查者评论。
- [ ] 报告代码就绪及执行 Babysit 之前，Rebase 到当前主干。修复轮次保持该合并基线。只有合并准备时、与主干发生 `git merge-tree` 冲突、CI 失败源自主干改动，或针对同一文件的已知并发改动已合入时，才再次 Rebase。

### Verdict and merge，适用于每个 PR

- [ ] 在代码就绪的 Head 上完整运行一次 swarm。只有新增行为、重新设计或大量新增 Diff 才再完整运行。Rebase、合并冲突解决或小修复，在新 Head 上安排一个验证者；纯措辞改动不安排验证者。每次完整 swarm 都按 `pstack/skills/swarm/SKILL.md` 运行。一条关卡验证路径。PR 的 **Verify, live** 块中的十条实际运行验证路径。其 **Verify, perf** 块中的性能路径。至少两条审计路径，各有重点，读取 Diff 和证据凭据，不信任 PR 正文。根 Agent 在给出判定前，核查可合并报告中的凭据。
- [ ] 按执行流程的阻塞规则判断每个发现。没有阻塞项时，判定为无问题。标为 `Regression lane against trunk.` 的路径中，主干行为的失败记到主干名下，不阻塞 PR。新 Head 需要新判定；符合 `playbooks/shipping.md` 中 patch-id 规则而仍有效的结果除外。
- [ ] <执行流程中的合并或交接规则，加上 `playbooks/shipping.md` 中的 patch-id 规则。>

### Boot recipe，适用于每条实际运行验证路径

每条实际运行验证路径都在自己的 Cloud VM 上，基于 PR Head 运行。通过 `control-ui` 或 `control-cli` 操作，它们来自 `cursor-team-kit`。

- [ ] `git fetch origin <head-branch> && git checkout <head SHA>`。
- [ ] <启动后端和界面或运行载体，等待就绪。>
- [ ] <只通过控制技能的命令输入操作，写明只读诊断手段。>
- [ ] 将每张截图保存到 `/tmp/swarm-<pr-id>/worker-<n>/<slug>.png`，在报告中返回路径。

## <用动词短语说明任务> (<PR id>)

**Depends on.** <PR id，或 None。>

**Files.**

- [ ] 编辑 `<path>`。
- [ ] 创建 `<path>`。
- [ ] 删除 `<path>`。

**Build.**

- [ ] <一项改动，写明符号和文件。>

**You see.**

- [ ] <一个可观察结果，包含确切日志行或屏幕状态。>

**Verify, unit.** Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked.

- [ ] <测试文件及其新增用例。> 运行 `<command>`。

**Verify, live.** Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked. Ten lanes on `<swarm workers model>` at the PR head，按启动步骤运行。

- [ ] Lane 1. Regression lane against trunk. 在主干和 Head 上运行<同一个关键场景>。如果主干没有该功能，记录这一点，并检查<Diff 新增的行为及用户等待的最终状态>。Save `<slug>.png`。Pass when <判定条件>。
- [ ] Lane 2. <场景。> Save `<slug>.png`。Pass when <判定条件>。
- [ ] Lane 3. <场景。> Save `<slug>.png`。Pass when <判定条件>。
- [ ] Lane 4. <场景。> Save `<slug>.png`。Pass when <判定条件>。
- [ ] Lane 5. <场景。> Save `<slug>.png`。Pass when <判定条件>。
- [ ] Lane 6. <场景。> Save `<slug>.png`。Pass when <判定条件>。
- [ ] Lane 7. <场景。> Save `<slug>.png`。Pass when <判定条件>。
- [ ] Lane 8. <场景。> Save `<slug>.png`。Pass when <判定条件>。
- [ ] Lane 9. <场景。> Save `<slug>.png`。Pass when <判定条件>。
- [ ] Lane 10. <场景。> Save `<slug>.png`。Pass when <判定条件>。

**Verify, perf.** Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked.

- [ ] Metric. <在主干和 Head 上测量什么。如果主干没有该功能，还要写明 Diff 新增的工作，以及用户等待的端到端状态。>
- [ ] Probe. <交错运行于主干和 Head 的命令或过程。两边都必须产出该指标。>
- [ ] Baseline. 先记录主干的 <value>。
- [ ] Rule. <Head 相对主干的规则，包含导致失败的数值阈值。如果场景不同，为 Diff 新增的工作和用户可见的最终状态增加绝对预算，不使用无效比率。>

**Review gate.** 操作者在合并前审阅。

- [ ] 将路径 <n> 的 screenshot 复制到 `<媒体文件路径>/<pr-id>-review-<slug>.png`。
- [ ] 在路径的 VM 上录制展示改动的 30 到 60 秒 video，保存为 `<媒体文件路径>/<pr-id>-review.mp4`。
- [ ] 在聊天中发布截图和视频。停在可合并状态，等待 operator 点击。

**Merge.**

- [ ] 根 Agent 针对确切 Head SHA 给出无问题判定。
- [ ] Bugbot 分诊完成。
- [ ] 判定之后已 Rebase 到当前主干，patch-id 未变。
- [ ] <负责人 Squash-merge 自己的 PR，或根 Agent 将它加入 Base 分支栈，由操作者从底向上合并。>

## Close the program

- [ ] 上方每个复选框都有证据支持并已勾选。
- [ ] 按执行流程规定的报告内容回复操作者。

## Appendix A. Prototype evidence

<每个由原型回答的未决问题，附分支、SHA 和产物链接。每个仍未证明的问题。>

## Appendix B. 被否决的备选方案

<每个考虑过的方案，以及它未被采用的原因。>

## Appendix C. 风险

<每项风险、它在哪个 PR 中落地，以及负责人要观察什么。>

## Appendix D. 链接和阅读清单

<编辑前要读的文档。哪些 PR 使用 `pstack/skills/how/SKILL.md` 和 `pstack/skills/interrogate/SKILL.md`。按 `pstack/skills/show-me-your-work/SKILL.md` 留下记录。>
````

**回复：** 计划路径、PR ID 及其依赖和需要 Review Gate 的集合、原型证明了什么以及哪些仍未证明、检查脚本的输出。
