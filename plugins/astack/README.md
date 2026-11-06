# astack

astack 0.1.14 提供按任务选择的中文研发技能。日常调查、设计、修复与验证可以独立调用；`poteto-mode` 保留为用户显式选择的完整流程。

插件包含 57 个技能和 23 条 poteto-mode 流程。上游固定于 `180939f9e59cc9512e9330649175763e81fad16f`，原文、脚本、测试、许可证和资源保留在 `upstream/pstack/`。历史中文基线见 tag [`astack-baseline-2026-11-04`](https://github.com/YangAi/codex-personalization/tree/astack-baseline-2026-11-04/plugins/astack)。Bot UI 已从适配层排除，原文仍保留。

已有讨论与实施边界见 [DISCUSSION.md](DISCUSSION.md)，按需调用决定见 D34，日常流程迁移见 D35。Benny 自动化、station 交接和外部系统写入并不因安装插件而启用。

## 按需调用

| 任务 | 技能 |
| --- | --- |
| 代码如何工作、设计为何如此 | `how`、`why` |
| 高风险关键设计 | `architect` |
| 复现并修复缺陷 | `principle-fix-root-causes`、`tdd` |
| 手写源码改动后的注释检查 | `no-comments` |
| 检查测试行为、改动影响及完成证据 | `principle-test-behavior-not-implementation`、`blast-radius`、`principle-prove-it-works` |
| 性能测量、减少不必要的复杂度 | `benchmark-checklist`、`principle-laziness-protocol` |
| TypeScript 实现与审查、技术文档 | `typescript-best-practices`、`technical-writing` |

以上 13 个技能可按描述自动选用，其余 44 个保留显式入口。自动选用不意味着每次都运行全部技能。简单调查由当前 Agent 完成；局部修复不启动架构竞赛。委派依据任务的独立边界和已有授权，角色及模型由实际宿主配置决定。

手写源码改动成形后执行 `no-comments`；实现、修复或配置交付前执行 `principle-prove-it-works`。先完成必要修正，再核对最终产物证据；同一版本只补查增量。这些执行节点由全局规则与技能正文衔接，不是后台 hook。旧 `business-code-comments` 仅在用户或项目明确要求时执行。

需要完整 poteto-mode 流程时明确调用 `astack:poteto-mode`。单独调用其他技能或读取一条相关原则，不会启用其整套触发规则。

## 在 Codex 中使用

在本仓库根目录运行以下命令会将 astack 安装到当前 Codex 环境。打开新会话后直接描述任务，或在技能选择器中选择具体技能。明确选择 `astack:poteto-mode` 才进入完整流程；`astack:setup-pstack` 只读检查当前角色。

```sh
codex plugin marketplace add "$PWD"
codex plugin add astack@codex-personalization
```

[Codex 宿主说明](docs/harness/codex.md)规定主入口和单独技能共用的执行方式。日常工作留在当前供应商内；外部审查按仓库约定单独执行。0.1.13 已在 Codex CLI 0.159.2 中通过隔离安装、57 个技能加载和 5 项代表性入口检查，覆盖 Sol xhigh 与 Astra high。详见[验证记录](docs/harness/validation-0.1.13.md)；这不代表全部技能的业务流程已经验证，也不替代两套 harness 的效果对比。

0.1.14 的源码迁移、实际部署顺序与验证范围见[迁移说明](docs/harness/migration-0.1.14.md)。0.1.13 的入口结果只作为历史记录，不代表本版已在日常机器部署或完成原生角色验收。

Codex 的 [`/loop` 规则](docs/harness/codex.md#loop)覆盖即时迭代、用户明确指定的持续目标（`/goal`）、PR 监听和当前对话的定时审计（`heartbeat`）。

## 阅读入口

| 内容 | 中文译文 | 固定版本原文 |
| --- | --- | --- |
| `poteto-mode` 主入口，包含全部 23 条流程描述 | [SKILL.md](skills/poteto-mode/SKILL.md) | [SKILL.md](upstream/pstack/skills/poteto-mode/SKILL.md) |
| `figure-it-out` 独立技能 | [SKILL.md](skills/figure-it-out/SKILL.md) | [SKILL.md](upstream/pstack/skills/figure-it-out/SKILL.md) |
| 上游 README 全文 | [README.pstack.md](README.pstack.md) | [README.md](upstream/pstack/README.md) |
| 上游使用指南 | [指南索引](docs/guide/README.md) | [原文索引](upstream/pstack/docs/guide/README.md) |

项目名称保留 astack。技能名、目录名、流程 ID、专有名词、命令、参数、模型标识和配置键保留原文；其余说明文字翻译为中文。此阶段保留 `poteto-mode` 原名，不先改名或改写引用。

## 理解、设计与审查技能

| 技能 | 中文译文 | 固定版本原文 | 配套资料 |
| --- | --- | --- | --- |
| `how` | [SKILL.md](skills/how/SKILL.md) | [原文](upstream/pstack/skills/how/SKILL.md) | 2 份探索与解释模板 |
| `why` | [SKILL.md](skills/why/SKILL.md) | [原文](upstream/pstack/skills/why/SKILL.md) | 12 份证据规则、模板与来源流程 |
| `architect` | [SKILL.md](skills/architect/SKILL.md) | [原文](upstream/pstack/skills/architect/SKILL.md) | 3 份设计检查与模板 |
| `arena` | [SKILL.md](skills/arena/SKILL.md) | [原文](upstream/pstack/skills/arena/SKILL.md) | 原版无附属文件 |
| `swarm` | [SKILL.md](skills/swarm/SKILL.md) | [原文](upstream/pstack/skills/swarm/SKILL.md) | 原版无附属文件 |
| `interrogate` | [SKILL.md](skills/interrogate/SKILL.md) | [原文](upstream/pstack/skills/interrogate/SKILL.md) | 原版无附属文件 |

17 份附属资料同样全文翻译，未缩写为摘要：

- `how`：[探索者提示词](skills/how/references/explorer-prompt.md)、[解释者提示词](skills/how/references/explainer-prompt.md)。
- `architect`：[设计警示信号](skills/architect/references/design-red-flags.md)、[设计理由模板](skills/architect/references/rationale-template.md)、[参赛者提示词](skills/architect/references/runner-prompt.md)。
- `why`：[认知与置信度](skills/why/references/epistemics.md)、[调查者提示词](skills/why/references/investigator-prompt.md)、[综合者提示词](skills/why/references/synthesizer-prompt.md)、[来源流程索引](skills/why/references/source-playbook.md)。
- `why` 来源流程：[代码考古](skills/why/references/sources/code-archaeology.md)、[Linear](skills/why/references/sources/linear.md)、[Notion](skills/why/references/sources/notion.md)、[Slack](skills/why/references/sources/slack.md)、[Datadog](skills/why/references/sources/datadog.md)、[Sentry](skills/why/references/sources/sentry.md)、[Databricks](skills/why/references/sources/databricks.md)、[事故与复盘补充](skills/why/references/sources/incident-postmortem.md)。

模板中的 `{QUESTION}` 等替换标识、`[Direct]` 等置信度标签保留英文。为保持原始相对链接可用，`architect` 的两个中文标题保留了对应英文锚点。原文自身的阶段引用差异及编号跳号照原样保留；它们不代表本机已采用这些要求。

## 意图、测试与验收技能

| 技能 | 中文译文 | 固定版本原文 | 配套资料 |
| --- | --- | --- | --- |
| `in-your-own-words` | [SKILL.md](skills/in-your-own-words/SKILL.md) | [原文](upstream/pstack/skills/in-your-own-words/SKILL.md) | 原版无附属文件 |
| `tdd` | [SKILL.md](skills/tdd/SKILL.md) | [原文](upstream/pstack/skills/tdd/SKILL.md) | 原版无附属文件 |
| `blast-radius` | [SKILL.md](skills/blast-radius/SKILL.md) | [原文](upstream/pstack/skills/blast-radius/SKILL.md) | 原版无附属文件 |
| `benchmark-checklist` | [SKILL.md](skills/benchmark-checklist/SKILL.md) | [原文](upstream/pstack/skills/benchmark-checklist/SKILL.md) | 原版无附属文件 |
| `create-verification-skill` | [SKILL.md](skills/create-verification-skill/SKILL.md) | [原文](upstream/pstack/skills/create-verification-skill/SKILL.md) | 3 份功能地图示例 |
| `maintain-verification-skill` | [SKILL.md](skills/maintain-verification-skill/SKILL.md) | [原文](upstream/pstack/skills/maintain-verification-skill/SKILL.md) | 原版无附属文件 |

功能地图示例：[Notes 索引](skills/create-verification-skill/references/feature-map-example/README.md)、[创建笔记](skills/create-verification-skill/references/feature-map-example/create-note.md)、[搜索笔记](skills/create-verification-skill/references/feature-map-example/search.md)。示例中四个 H2 名称及 `Preconditions:` 是原版明文规定的格式标识，保持英文；按钮名、测试数据、命令和参数也原样保留，其余说明全文翻译。D26 已补齐创建快捷键和浏览器搜索截图的操作步骤；示例应用仍待实际运行。

## 其余功能技能

| 技能 | 作用 | 中文译文 | 固定版本原文 |
| --- | --- | --- | --- |
| `correct` | 将重复错误转成结构、类型、检查与规则 | [SKILL.md](skills/correct/SKILL.md) | [原文](upstream/pstack/skills/correct/SKILL.md) |
| `no-comments` | 默认检查手写源码改动中的注释 | [SKILL.md](skills/no-comments/SKILL.md) | [原文](upstream/pstack/skills/no-comments/SKILL.md) |
| `typescript-best-practices` | TypeScript 类型、边界、测试与遥测规范 | [SKILL.md](skills/typescript-best-practices/SKILL.md) | [原文](upstream/pstack/skills/typescript-best-practices/SKILL.md) |
| `unslop` | 去除 AI 写作痕迹 | [SKILL.md](skills/unslop/SKILL.md) | [原文](upstream/pstack/skills/unslop/SKILL.md) |
| `technical-writing` | 技术文档与工程文字规范 | [SKILL.md](skills/technical-writing/SKILL.md) | [原文](upstream/pstack/skills/technical-writing/SKILL.md) |
| `bro` | 用平实语言复述上一条回复 | [SKILL.md](skills/bro/SKILL.md) | [原文](upstream/pstack/skills/bro/SKILL.md) |
| `sharpen` | 改进提示词的专业深度，不执行任务 | [SKILL.md](skills/sharpen/SKILL.md) | [原文](upstream/pstack/skills/sharpen/SKILL.md) |
| `recall` | 从近期聊天恢复相关工作上下文 | [SKILL.md](skills/recall/SKILL.md) | [原文](upstream/pstack/skills/recall/SKILL.md) |
| `teach` | 结合 how 与 why，逐步解释机制与理由 | [SKILL.md](skills/teach/SKILL.md) | [原文](upstream/pstack/skills/teach/SKILL.md) |
| `automate-me` | 从工作习惯及用户反馈起草个人模式 | [SKILL.md](skills/automate-me/SKILL.md) | [原文](upstream/pstack/skills/automate-me/SKILL.md) |
| `reflect` | 从会话提取经验，提出技能修改 | [SKILL.md](skills/reflect/SKILL.md) | [原文](upstream/pstack/skills/reflect/SKILL.md) |
| `create-formal-verification-skill` | 生成项目本地形式化验证技能 | [SKILL.md](skills/create-formal-verification-skill/SKILL.md) | [原文](upstream/pstack/skills/create-formal-verification-skill/SKILL.md) |
| `maintain-formal-verification-skill` | 让形式化验证重新与代码一致 | [SKILL.md](skills/maintain-formal-verification-skill/SKILL.md) | [原文](upstream/pstack/skills/maintain-formal-verification-skill/SKILL.md) |
| `statechart` | 检查 TLA+ 模型并绘制状态及 bug 路径 | [SKILL.md](skills/statechart/SKILL.md) | [原文](upstream/pstack/skills/statechart/SKILL.md) |
| `ketchup` | 同步当前聊天进展及待用户决定的事项 | [SKILL.md](skills/ketchup/SKILL.md) | [原文](upstream/pstack/skills/ketchup/SKILL.md) |
| `ketchup-video` | 以字幕视频同步进展 | [SKILL.md](skills/ketchup-video/SKILL.md) | [原文](upstream/pstack/skills/ketchup-video/SKILL.md) |
| `show-me-your-work` | 记录并审阅 TSV 决策日志 | [SKILL.md](skills/show-me-your-work/SKILL.md) | [原文](upstream/pstack/skills/show-me-your-work/SKILL.md) |
| `setup-pstack` | 设置各角色模型及推理预算 | [SKILL.md](skills/setup-pstack/SKILL.md) | [原文](upstream/pstack/skills/setup-pstack/SKILL.md) |
| `poteto-help` | 解释入口、技能选择、成本与故障处理 | [SKILL.md](skills/poteto-help/SKILL.md) | [原文](upstream/pstack/skills/poteto-help/SKILL.md) |

本批附属资料共 9 份：

- `typescript-best-practices`：[类型与代码模式](skills/typescript-best-practices/references/patterns.md)。
- `reflect`：[判断审阅者](skills/reflect/references/judgment-reviewer.md)、[工具审阅者](skills/reflect/references/tooling-reviewer.md)、[发散审阅者](skills/reflect/references/divergent-reviewer.md)、[综合者](skills/reflect/references/synthesizer.md)。
- `statechart`：[Pele 渲染说明](skills/statechart/references/render.md)。
- `show-me-your-work`：[TSV 表头模板](skills/show-me-your-work/references/decision-log-template.tsv)，字段原样保留。
- `poteto-help`：[组织提示词](skills/poteto-help/references/prompting.md)、[提示词示例](skills/poteto-help/references/recipes.md)。

`unslop` 和 `technical-writing` 中作为分析对象的英文正反例保留原文，否则会失去原例所说明的英语写作问题。自然语言提示词示例已翻译；其中 slash 命令、占位符、技能名及其他标识保持英文。`reflect` 的输出分类、TSV 字段、模型配置角色及模型值也保留原文。


## 上游说明与 benny 自动化

上游 README 的基线译文单独保存为 [README.pstack.md](README.pstack.md)，其中的原版行为说明供对照，当前自主决策规则以主入口和 D01 为准；保留其原有相对链接；当前 README 继续作为 astack 翻译索引，并保留已确认的后续适配记录。原文中指向根 README 的链接仍指向本索引，可从上方入口阅读上游全文。

| 指南 | 中文译文 |
| --- | --- |
| 设置 pstack | [01-setup.md](docs/guide/01-setup.md) |
| 通过 poteto-mode 路由工作 | [02-poteto-mode.md](docs/guide/02-poteto-mode.md) |
| 修改前理解代码 | [03-understand.md](docs/guide/03-understand.md) |
| 设计与原型 | [04-design.md](docs/guide/04-design.md) |
| 实现与整理 | [05-build-and-clean.md](docs/guide/05-build-and-clean.md) |
| 验证与交付 | [06-verify-and-ship.md](docs/guide/06-verify-and-ship.md) |
| 通宵工作与自动化 | [07-overnight.md](docs/guide/07-overnight.md) |
| 用原则名称引导 | [08-principles.md](docs/guide/08-principles.md) |
| 个人模式与技能维护 | [09-make-it-yours.md](docs/guide/09-make-it-yours.md) |
| 实用做法与陷阱 | [10-recipes-and-pitfalls.md](docs/guide/10-recipes-and-pitfalls.md) |

另有 [Claude Code 适配说明](docs/harness/claude-code.md)。这是上游已有适配器的翻译，不是新增 Codex 适配。为保持原版跨文档链接可用，译后标题保留对应英文 HTML 锚点。6 张指南插图逐字节保留原版，没有重绘或改动图中文字。

`benny` 是尚未启用的自动化包，其中 3 个 `SKILL.md` 由自动化直接读取，不计入主插件的 58 个 slash 技能：

| 文件 | 作用 |
| --- | --- |
| [README](automations/benny/README.md) | 包说明及设置入口 |
| [FOR_AGENTS.md](automations/benny/FOR_AGENTS.md) | 两个自动化的意图、边界与引导步骤 |
| [setup-benny](automations/benny/skills/setup-benny/SKILL.md) | 复制包、配置依赖并准备自动化 |
| [triage-issue-reports](automations/benny/skills/triage-issue-reports/SKILL.md) | 分诊、路由、去重及单条结论 |
| [reproduce-and-fix-issues](automations/benny/skills/reproduce-and-fix-issues/SKILL.md) | 真实 UI 复现、验证已有修复、有限修复与 Draft PR |

配套资料：[控制适配器合同](automations/benny/skills/reproduce-and-fix-issues/references/control-adapter.md)、[功能地图示例](automations/benny/skills/reproduce-and-fix-issues/references/feature-map.example.md)、[已有修复验证](automations/benny/skills/reproduce-and-fix-issues/references/verify-existing-fix.md)、[路由表示例](automations/benny/skills/triage-issue-reports/references/routing.example.md)、[配置示例](automations/benny/templates/configuration.example.yaml)、[分诊提示词](automations/benny/templates/triage-automation-prompt.md)、[复现提示词](automations/benny/templates/reproduce-automation-prompt.md)。配置示例的键、值和占位符逐字节保留；其余说明全文翻译。

文件树复核还补齐了 [Bugbot 分诊参考](skills/poteto-mode/references/bugbot-triage.md)。其中模式模板的 `Confidence`、`Skip when`、`Do not skip when`、`Example signal`、`Source` 字段及置信度值保留原文。

## 23 条完整流程

| 编号 | 流程 ID 与中文译文 | 固定版本原文 |
| --- | --- | --- |
| 01 | [investigation](skills/poteto-mode/playbooks/investigation.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/investigation.md) |
| 02 | [bug-fix](skills/poteto-mode/playbooks/bug-fix.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/bug-fix.md) |
| 03 | [perf-issue](skills/poteto-mode/playbooks/perf-issue.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/perf-issue.md) |
| 04 | [hillclimb](skills/poteto-mode/playbooks/hillclimb.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/hillclimb.md) |
| 05 | [runtime-forensics](skills/poteto-mode/playbooks/runtime-forensics.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) |
| 06 | [trace-forensics](skills/poteto-mode/playbooks/trace-forensics.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/trace-forensics.md) |
| 07 | [feature](skills/poteto-mode/playbooks/feature.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/feature.md) |
| 08 | [refactoring](skills/poteto-mode/playbooks/refactoring.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/refactoring.md) |
| 09 | [prototype](skills/poteto-mode/playbooks/prototype.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/prototype.md) |
| 10 | [visual-parity](skills/poteto-mode/playbooks/visual-parity.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/visual-parity.md) |
| 11 | [authoring-a-skill](skills/poteto-mode/playbooks/authoring-a-skill.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) |
| 12 | [eval](skills/poteto-mode/playbooks/eval.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/eval.md) |
| 13 | [babysit](skills/poteto-mode/playbooks/babysit.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/babysit.md) |
| 14 | [shipping](skills/poteto-mode/playbooks/shipping.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/shipping.md) |
| 15 | [autonomous-run](skills/poteto-mode/playbooks/autonomous-run.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/autonomous-run.md) |
| 16 | [orchestrate](skills/poteto-mode/playbooks/orchestrate.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/orchestrate.md) |
| 17 | [autopilot-full](skills/poteto-mode/playbooks/autopilot-full.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/autopilot-full.md) |
| 18 | [autopilot-stack](skills/poteto-mode/playbooks/autopilot-stack.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) |
| 19 | [session-pickup](skills/poteto-mode/playbooks/session-pickup.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/session-pickup.md) |
| 20 | [pause-safely](skills/poteto-mode/playbooks/pause-safely.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/pause-safely.md) |
| 21 | [multi-phase-plan](skills/poteto-mode/playbooks/multi-phase-plan.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) |
| 22 | [worktree-cleanup](skills/poteto-mode/playbooks/worktree-cleanup.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md) |
| 23 | [opening-a-pr](skills/poteto-mode/playbooks/opening-a-pr.md) | [原文](upstream/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) |

## 24 个原则技能

| 编号 | 技能与中文译文 | 固定版本原文 |
| --- | --- | --- |
| 01 | [principle-laziness-protocol](skills/principle-laziness-protocol/SKILL.md) | [原文](upstream/pstack/skills/principle-laziness-protocol/SKILL.md) |
| 02 | [principle-foundational-thinking](skills/principle-foundational-thinking/SKILL.md) | [原文](upstream/pstack/skills/principle-foundational-thinking/SKILL.md) |
| 03 | [principle-redesign-from-first-principles](skills/principle-redesign-from-first-principles/SKILL.md) | [原文](upstream/pstack/skills/principle-redesign-from-first-principles/SKILL.md) |
| 04 | [principle-attack-the-premise](skills/principle-attack-the-premise/SKILL.md) | [原文](upstream/pstack/skills/principle-attack-the-premise/SKILL.md) |
| 05 | [principle-subtract-before-you-add](skills/principle-subtract-before-you-add/SKILL.md) | [原文](upstream/pstack/skills/principle-subtract-before-you-add/SKILL.md) |
| 06 | [principle-minimize-reader-load](skills/principle-minimize-reader-load/SKILL.md) | [原文](upstream/pstack/skills/principle-minimize-reader-load/SKILL.md) |
| 07 | [principle-outcome-oriented-execution](skills/principle-outcome-oriented-execution/SKILL.md) | [原文](upstream/pstack/skills/principle-outcome-oriented-execution/SKILL.md) |
| 08 | [principle-experience-first](skills/principle-experience-first/SKILL.md) | [原文](upstream/pstack/skills/principle-experience-first/SKILL.md) |
| 09 | [principle-exhaust-the-design-space](skills/principle-exhaust-the-design-space/SKILL.md) | [原文](upstream/pstack/skills/principle-exhaust-the-design-space/SKILL.md) |
| 10 | [principle-build-the-lever](skills/principle-build-the-lever/SKILL.md) | [原文](upstream/pstack/skills/principle-build-the-lever/SKILL.md) |
| 11 | [principle-model-the-domain](skills/principle-model-the-domain/SKILL.md) | [原文](upstream/pstack/skills/principle-model-the-domain/SKILL.md) |
| 12 | [principle-boundary-discipline](skills/principle-boundary-discipline/SKILL.md) | [原文](upstream/pstack/skills/principle-boundary-discipline/SKILL.md) |
| 13 | [principle-type-system-discipline](skills/principle-type-system-discipline/SKILL.md) | [原文](upstream/pstack/skills/principle-type-system-discipline/SKILL.md) |
| 14 | [principle-make-operations-idempotent](skills/principle-make-operations-idempotent/SKILL.md) | [原文](upstream/pstack/skills/principle-make-operations-idempotent/SKILL.md) |
| 15 | [principle-migrate-callers-then-delete-legacy-apis](skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | [原文](upstream/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) |
| 16 | [principle-separate-before-serializing-shared-state](skills/principle-separate-before-serializing-shared-state/SKILL.md) | [原文](upstream/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) |
| 17 | [principle-prove-it-works](skills/principle-prove-it-works/SKILL.md) | [原文](upstream/pstack/skills/principle-prove-it-works/SKILL.md) |
| 18 | [principle-fix-root-causes](skills/principle-fix-root-causes/SKILL.md) | [原文](upstream/pstack/skills/principle-fix-root-causes/SKILL.md) |
| 19 | [principle-sequence-verifiable-units](skills/principle-sequence-verifiable-units/SKILL.md) | [原文](upstream/pstack/skills/principle-sequence-verifiable-units/SKILL.md) |
| 20 | [principle-test-behavior-not-implementation](skills/principle-test-behavior-not-implementation/SKILL.md) | [原文](upstream/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) |
| 21 | [principle-explain-the-number](skills/principle-explain-the-number/SKILL.md) | [原文](upstream/pstack/skills/principle-explain-the-number/SKILL.md) |
| 22 | [principle-guard-the-context-window](skills/principle-guard-the-context-window/SKILL.md) | [原文](upstream/pstack/skills/principle-guard-the-context-window/SKILL.md) |
| 23 | [principle-never-block-on-the-human](skills/principle-never-block-on-the-human/SKILL.md) | [原文](upstream/pstack/skills/principle-never-block-on-the-human/SKILL.md) |
| 24 | [principle-encode-lessons-in-structure](skills/principle-encode-lessons-in-structure/SKILL.md) | [原文](upstream/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) |

## Agent 定义

| Agent | 中文译文 | 固定版本原文 |
| --- | --- | --- |
| `poteto-agent` | [poteto-agent.md](agents/poteto-agent.md) | [原文](upstream/pstack/agents/poteto-agent.md) |
| `comment-sicko` | [comment-sicko.md](agents/comment-sicko.md) | [原文](upstream/pstack/agents/comment-sicko.md) |

当前版的 `comment-sicko` 仅在需要独立意见时提供只读审查，具体标准由 `no-comments` 维护。

## 版本与来源

- 上游仓库：[cursor/plugins](https://github.com/cursor/plugins)。
- 固定提交：[180939f9e59cc9512e9330649175763e81fad16f](https://github.com/cursor/plugins/commit/180939f9e59cc9512e9330649175763e81fad16f)。
- 取得日期：2026-11-04，Asia/Shanghai。
- 原文路径：上述索引对应的 `pstack/skills/` 与 `pstack/agents/` 文件，完整逐文件路径见来源锁定清单；本轮累计新增 54 份文本文件：19 个主插件功能技能、9 份附属资料、25 份上游说明与 benny 文件，以及 1 份漏列的 Bugbot 分诊参考；另补齐 6 张原版插图。
- 原文文件与 SHA-256：[source-lock.json](source-lock.json)。
- 上游 MIT 版权与许可：[LICENSE.pstack](LICENSE.pstack)。

`upstream/pstack/` 已完整保留固定提交中的 573 份文件，逐文件核对 Git blob SHA-1，文件权限按 Git 树保留。中文文件按原版相对目录保存，只有上游根 README 单独命名为 `README.pstack.md`，避免覆盖本索引。原文快照保留英文，是核对依据。

2026-11-04 资源迁移新增 429 份目标资源和 428 份原文快照。目标目录现有 435 份原样资源（含此前的 6 张指南插图），与快照逐字节一致，全部 6 个原版可执行文件的权限已保留。137 份既有交付文件的 SHA-256 与迁移前一致。逐文件资源路径、哈希及权限记录于 `source-lock.json` 的 `resource_sources`；迁移结果记录于 `resource_migration`。

## 原样保留的工具与资源

| 入口或资源 | 用途与运行影响 |
| --- | --- |
| `skills/poteto-mode/scripts/watch-pr/watch-pr` | 查询 PR、CI、审核线程和依赖 PR 的状态；不执行合并、评论或重跑 CI。启动依赖准备可能调用 `bootstrap.ts`。 |
| `skills/poteto-mode/scripts/bootstrap.ts` | 必要时执行 `bun install --frozen-lockfile`，写入依赖目录并重新启动工具。 |
| `skills/poteto-mode/scripts/worktree-audit.sh` | 盘点 worktree 并给出清理建议；会执行 `git fetch`、读取 Cursor 对话记录，不删除 worktree。 |
| `skills/poteto-mode/scripts/check-plan.mjs` | 只读检查计划文档的规定结构与必要字段。 |
| `skills/show-me-your-work/scripts/log.sh` | 创建或追加 TSV 决策日志。 |
| `skills/statechart/scripts/statechart` | 运行 TLC 检查 TLA+ 模型并输出报告和适用的 Mermaid 状态图；可能通过 `mise` 安装 Java 与 TLC。 |
| 测试及 `statechart/scripts/test/corpus/` | 保留测试代码、模型、配置、退出码与预期输出；包括 33 份不翻译的 `report.md`。 |
| `plugin.json`、`.cursor-plugin/plugin.json` | 基线保留上游身份。当前通用清单和 Codex 清单声明 `astack`；Cursor 专属清单沿用基线。 |
| `package.json`、`bun.lock`、`tsconfig.json` | 依赖声明、锁定版本、测试命令和类型检查配置。 |
| `LICENSE`、`.gitignore`、图片 | 原版许可、忽略规则、Logo 和指南插图。原有 `LICENSE.pstack` 同时保留。 |

迁移仅复制和校验资源，没有安装依赖、运行新增工具、启用插件或修改本机配置。`benny` 的配置样例已在此前交付，仍为未启用的样例。

## 基线翻译边界

基线 tag 中的译文逐段保留原有结构、触发条件、强制程度、例外、停止条件及依赖引用，不加入本机适配规则。当前工作副本仅修改下方已确认并落实的事项；未讨论部分继续保留基线。原版的 Cursor 机制、Subagent 策略、模型配置、审批习惯、注释要求和 PR 规则均照实翻译；原文中的冲突或疑点也不在翻译时修正。

个人日常环境未安装或启用此插件。保留或修改技能说明不代表本次任务获得了执行其中操作的授权。`source-lock.json` 继续作为最初导入与资源迁移的来源凭证，后续适配由 Git 差异记录，不改写上游哈希。

以下内容尚未交付或不属于本轮翻译：

- `statechart/scripts/test/corpus/` 的 33 份 `report.md` 是脚本测试预期输出，不作为使用说明翻译；本轮未改写测试数据。
- 真实任务中的多 Agent 验证、审核服务及 station 交互。Codex 打包和 setup 入口见上节。

23 个流程和 24 个原则文件已齐备。上游脚本、测试和资源已完整交付。流程的外部依赖及真实任务仍需分别验证。

## 已确认的适配

每项分别说明是否已落实；插件均尚未安装启用。

### D01：按决定性质与明确委托推进（已写入）

2026-11-04 确认并落实。默认模式中，技术方案自主推进，关键业务规则、玩法和偏好由用户选定；明确委托的 Autonomous run 中，范围内业务决定也自行实施、记录并事后汇报。不可逆或重要外部操作在两种模式下都核对对应授权；已有授权不重复请求。用户已确定的目标、规则和保留关卡继续有效。

“继续”“我要睡了”、循环调度或任务时长不自动扩大委托。详细规则集中在 [主入口的自主性一节](skills/poteto-mode/SKILL.md#自主性)，执行步骤见 [Autonomous run](skills/poteto-mode/playbooks/autonomous-run.md)，讨论沿革见 [D01](DISCUSSION.md)。全局 AGENTS.md 尚未调整，因此本机实际执行仍受现行全局规则约束。

### D02：任务外问题记录 Linear（已写入）

2026-11-04 确认。完成当前任务所必需的问题和相关同根因问题，在 D01 边界内处理；与当前任务无关的问题记录到 Linear，继续主线，不自动修复。Autonomous run 不自动扩大任务范围。

DEC-01 已选用现有 Linear 插件。无法写入或回读时，明确标为待补录。详见[任务范围](skills/poteto-mode/SKILL.md#task-scope)。

### D03：Git 操作遵循仓库原则（已写入）

Worktree、分支、重置、推送、PR 状态和合并等操作遵循目标仓库规则及既有授权，插件不写死与仓库相冲突的上游默认值。

### D04、D14、D15：清理确认、接手与暂停（已写入）

三个流程均保留，仅做已确认的小修。D04 只在用户主动要求清理时进入，所有删除目标先展示清单并取得确认，不能把未跟踪内容视为可丢弃。D14 用于明确接手，复用有效证据并只补查变化和缺口。D15 只在明确暂停时停止；上下文压缩留下必要检查点后继续，保存方式遵循仓库规则，不强制创建 `wip` Commit。未改动清理脚本、宿主配置或原文快照，也未实际执行删除、接手或暂停。

### D06：高风险关键设计才自动触发 architect（触发条件已写入）

简单改动不因跨函数而进入设计竞赛。高风险条件统一在 [architect 的触发范围](skills/architect/SKILL.md#risk-trigger)维护；关键设计形成时运行一次，出现实质设计变化再运行。Feature、Bug fix、Refactoring 已同步，简单写法差异不强制 arena。用户明确要求架构探索或竞赛时仍按请求执行。Codex 已按同一宿主选派；候选角色与覆盖范围仍待决定。

### D07：先停止旧写入者，再接管（已写入）

新 Agent 或主 Agent 接管写入前，确认旧 Agent 及其相关写入操作已经停止。无法确认则报告该任务阻塞，不另开替代分支、不竞速替换、不合并新旧两份结果；其他独立任务继续。规则见 [写入任务交接](skills/poteto-mode/SKILL.md#writer-handoff)，已同步负责人更替和定时审计入口。尚未验证具体宿主的停止语义。

### D21：复用验证，保留证据（已写入 Build the Lever）

2026-11-04 确认：优先使用项目已有的测试、脚本、检查工具和验收流程完成工作并验证结果。记录验证对象及其版本或状态、验证场景、执行方式、实际结果和未覆盖项，让后来者能够复核。

只有现有方式不足以完成工作或证明结果时，才补充最小必要工具；有复用价值的工具再沉淀为项目能力。不以新增工具文件作为应用本原则的必要条件。

留痕优先复用已有 CI 结果、测试输出、PR 验证说明等载体，无需每次新增报告。证据须对应具体版本和场景，不能只写“已测试，通过”。

## 规划模板中的英文标识

`multi-phase-plan` 的模板由原版 `check-plan.mjs` 按固定英文字符串解析。以下机器标识保留英文。模板中给人填写的自由文本与机器标识分开处理，文档核查结果见 [D18](DISCUSSION.md#d18-中文复刻中的英文机器标识与自然语言)。

- 章节与子块名称，例如 `How to read this`、`Program checklist`、`Verify, live.`、`Review gate.`。
- 验证规则固定句，以及 `One box is one unit of work`、`names the evidence`、`Check a box only when its evidence exists` 等匹配片段。
- 验证路径和判定标记，例如 `Ten lanes on`、`Lane 1.`、`Save`、`Pass when`，以及 `Metric.`、`Probe.`、`Baseline.`、`Rule.`。
- 原脚本要求的关键词 `status message`、`screenshot`、`video`、`operator`，以及附录识别标记。

保留这些标识是保持原模板接口，不是本地适配。原版脚本也未改成匹配中文。

## 基线核对结果

以下为适配前基线的检查记录，不表示修改后的文件仍与原文结构相同。D01 已完成文本一致性与来源保留检查，尚未完成真实任务运行验证。

- `poteto-mode`：原文与译文均为 150 行，8 个标题、73 个列表条目；段落类型及顺序一致，68 个行内技术字面量内容及顺序一致。
- `figure-it-out`：原文与译文均为 52 行，7 个标题、10 个列表条目；段落类型及顺序一致。
- 60 份技能与 2 份 Agent 定义的 YAML 元数据均可解析；除翻译 `description` 外，键和值与原文一致，包括 `disable-model-invocation`，以及原版已有的 `icon`、`color` 和 `is_background`。
- 23 篇流程均逐篇核对了全文段落顺序、空行、列表层级、步骤编号、标题层级和行内技术字面量。原文与译文的对应结构一致。
- 24 个原则技能与 2 份 Agent 定义逐篇核对了全文结构、原文标题、行内技术字面量和引用顺序；与原文一致。
- 137 份文本交付物共 7878 行，2028 个行内代码片段。除自然语言提示词示例外，行内技术字面量内容及顺序与原文一致；示例的技能命令、参数和占位符保持原文。原文 SHA-256 均记录在来源文件中。
- 理解、设计与审查批次的 6 个技能与 17 份附属资料共 1245 行，逐篇核对了段落结构、步骤编号、列表层级、行内技术字面量、模板占位符和链接目标。原文的 Git blob hash 与固定提交的文件树一致；SQL、shell 命令及 MCP 工具名称保持原文，代码块中的说明和注释翻译为中文。
- 意图、测试与验收批次的 6 个技能与 3 份示例共 352 行、137 个行内技术字面量；逐篇核对结构、技术字面量与链接目标，原文 Git blob hash 与固定提交一致。两个功能示例的四个 H2、`Preconditions:`、选择器和完整命令均保持原文。本轮检查的是翻译完整性，没有运行生成或维护验收技能的流程。
- 本批 19 个技能与 9 份附属资料共 1788 行，逐篇核对行数、段落类型、列表层级、步骤编号、链接目标和技术标识。TypeScript 示例的可执行代码与 Pele CSS 保持原样，代码注释已翻译；TSV 表头逐字节一致，配置中的角色和模型值不变。28 份对应原文及待处理的 `make-bot-ui` 原文，其 Git blob hash 均与固定提交文件树一致。
- 上游说明与 benny 批次的 25 份文本共 3146 行，另有 142 行 Bugbot 分诊参考；均核对段落结构、列表编号、链接目标与技术标识。JSON、YAML、安装命令和标记模板保持原文；自然语言提示词与 Mermaid 标签已翻译。保留 230 个英文标题锚点。
- 137 份文本的来源 Git blob hash 与固定提交一致，62 份 YAML frontmatter 除 `description` 外均与原文一致；340 处已存在的本地 Markdown 链接及其标题锚点检查通过，基线中另有 3 处链接指向当时缺少译文的 `make-bot-ui`；D33 已从适配版移除这些入口。6 张插图与原版逐字节一致。
- 从中文 `multi-phase-plan` 提取模板，仅为结构检查将模型占位符填为原版默认值 `grok-4.7-xhigh-fast`，运行未修改的原版 `check-plan.mjs`，结果为 `1 PR sections, 0 problems`。这证明模板仍通过原版结构检查，不代表实际项目计划或执行链路已经验证。
- 人工逐段核对了否定、强制、例外、回退和结束条件。结构检查证明条目及技术字面量的覆盖情况，不单独证明翻译语义或运行效果。
- 独立 Agent 对读了此前 25 份入口、流程原文与译文，阅读部分原则和 Agent 原文，并完整阅读理解、设计与审查批次的 23 份原文，以及上一批 9 份原文；本轮又完整阅读 20 份技能与 9 份附属原文、25 份上游说明及 benny 原文，并补读 Bugbot 分诊参考，以整理讨论事项；尚未对全部新增译文做独立语义审校。审阅范围在 [DISCUSSION.md](DISCUSSION.md) 中单独说明。

未执行 Codex 安装、自动选路或执行链路测试；这轮没有做运行机制适配。

## 上一版草稿

[2026-11-03 适配稿](archive/2026-11-03-adapted/README.md) 保留用于以后比较。它包含先前简化和本地化的规则，不属于当前忠实翻译基线。
