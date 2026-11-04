# astack

当前阶段建立 pstack 的完整中文翻译基线，再讨论与本机机制的差异。当前已完成 57 / 58 个主插件技能（24 个原则技能、33 个功能技能）、`benny` 的 3 个自动化专用技能、全部 23 个独立流程、2 份 Agent 定义及 52 份说明、参考资料与模板，共 137 份文本文件。另已完整保留 435 份原版脚本、测试、配置、插件清单、许可证和图片资源；`upstream/pstack/` 保存全部 573 份上游文件。唯一尚未写入的技能译文是被本机 Hook 拦截的 `make-bot-ui`。这仍是翻译基线，不是已经安装或验证可运行的插件。

需要逐项讨论的原版要求、内部张力与本机差异，单独记录在 [DISCUSSION.md](DISCUSSION.md)。记录问题不代表修改或启用对应规则。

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

功能地图示例：[Notes 索引](skills/create-verification-skill/references/feature-map-example/README.md)、[创建笔记](skills/create-verification-skill/references/feature-map-example/create-note.md)、[搜索笔记](skills/create-verification-skill/references/feature-map-example/search.md)。示例中四个 H2 名称及 `Preconditions:` 是原版明文规定的格式标识，保持英文；按钮名、测试数据、命令和参数也原样保留，其余说明全文翻译。示例的步骤缺口照原文保留，见讨论清单 D26；没有在本机运行这些示例。

## 其余功能技能

| 技能 | 作用 | 中文译文 | 固定版本原文 |
| --- | --- | --- | --- |
| `correct` | 将重复错误转成结构、类型、检查与规则 | [SKILL.md](skills/correct/SKILL.md) | [原文](upstream/pstack/skills/correct/SKILL.md) |
| `no-comments` | 调用 Comment Sicko，处理注释及其约束 | [SKILL.md](skills/no-comments/SKILL.md) | [原文](upstream/pstack/skills/no-comments/SKILL.md) |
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
| `make-bot-ui` | 构建通过 webhook 唤醒 Grok Bot 的页面 | 暂未写入，见下方说明 | [原文](upstream/pstack/skills/make-bot-ui/SKILL.md) |

本批附属资料共 9 份：

- `typescript-best-practices`：[类型与代码模式](skills/typescript-best-practices/references/patterns.md)。
- `reflect`：[判断审阅者](skills/reflect/references/judgment-reviewer.md)、[工具审阅者](skills/reflect/references/tooling-reviewer.md)、[发散审阅者](skills/reflect/references/divergent-reviewer.md)、[综合者](skills/reflect/references/synthesizer.md)。
- `statechart`：[Pele 渲染说明](skills/statechart/references/render.md)。
- `show-me-your-work`：[TSV 表头模板](skills/show-me-your-work/references/decision-log-template.tsv)，字段原样保留。
- `poteto-help`：[组织提示词](skills/poteto-help/references/prompting.md)、[提示词示例](skills/poteto-help/references/recipes.md)。

`unslop` 和 `technical-writing` 中作为分析对象的英文正反例保留原文，否则会失去原例所说明的英语写作问题。自然语言提示词示例已翻译；其中 slash 命令、占位符、技能名及其他标识保持英文。`reflect` 的输出分类、TSV 字段、模型配置角色及模型值也保留原文。

`make-bot-ui` 原文已保存并核对固定版本。保存其 Markdown 译文时，本机 PreToolUse Codex guard 拒绝写入，理由为“high-risk secret access, exfiltration, or destructive path operation”。该操作仅拟保存含安装命令与凭据操作说明的译文，没有执行文中命令或读取密钥。未绕过 Hook；该文件不计入已完成数量。

## 上游说明与 benny 自动化

上游 README 全文单独保存为 [README.pstack.md](README.pstack.md)，保留其原有相对链接；当前 README 继续作为 astack 翻译索引，并保留已确认的后续适配记录。原文中指向根 README 的链接仍指向本索引，可从上方入口阅读上游全文。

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

Agent 定义同样保留原始字段与行为要求。`comment-sicko` 要求逐字输出的首句 `Yes... Ha ha ha... Yes!` 作为固定输出标识保留英文，没有改成中文台词。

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
| `plugin.json`、`.cursor-plugin/plugin.json` | 保留原版插件身份及发现路径；其中名称和版本仍为 `pstack`、`0.15.36`，尚未做 astack 安装适配。 |
| `package.json`、`bun.lock`、`tsconfig.json` | 依赖声明、锁定版本、测试命令和类型检查配置。 |
| `LICENSE`、`.gitignore`、图片 | 原版许可、忽略规则、Logo 和指南插图。原有 `LICENSE.pstack` 同时保留。 |

迁移仅复制和校验资源，没有安装依赖、运行新增工具、启用插件或修改本机配置。`benny` 的配置样例已在此前交付，仍为未启用的样例。

## 翻译边界

逐段保留原有结构、触发条件、强制程度、例外、停止条件及依赖引用，不加入本机适配规则。原版的 Cursor 机制、Subagent 策略、模型配置、审批习惯、注释要求和 PR 规则均照实翻译；原文中的冲突或疑点也不在翻译时修正。

这是一份待审阅的翻译基线，尚未安装或启用。文中指令是在翻译上游内容，不代表本次任务获得了执行这些操作的授权。

以下内容尚未交付或不属于本轮翻译：

- 受 Hook 拦截的 `make-bot-ui` 译文。
- `statechart/scripts/test/corpus/` 的 33 份 `report.md` 是脚本测试预期输出，不作为使用说明翻译；本轮未改写测试数据。
- Cursor 与 Codex 的能力映射、插件打包、setup、审核服务及 station 交互。

译文中的原始相对路径全部保留。23 个流程和 24 个原则文件已齐备，`blast-radius` 引用的 `unslop`、形式化验证技能引用的 `statechart` 等本批已补齐。上游指南和 Claude Code 适配说明已补齐；已交付译文中的 Markdown 文件链接，仅 3 处指向尚未写入的 `make-bot-ui`。上游自带的运行脚本、测试和资源已完整交付；外部依赖未安装，宿主兼容性与实际运行尚未验证，因此不能据此认定插件已经可用。`make-bot-ui` 仍仅保留原文，没有用英文文件填充中文技能目录。

## 已确认的后续适配

以下决定用于后续 astack 适配，独立于上面的忠实翻译基线；尚未改写对应译文或安装启用。

### Build the Lever：复用验证，保留证据

2026-11-04 确认：优先使用项目已有的测试、脚本、检查工具和验收流程完成工作并验证结果。记录验证对象及其版本或状态、验证场景、执行方式、实际结果和未覆盖项，让后来者能够复核。

只有现有方式不足以完成工作或证明结果时，才补充最小必要工具；有复用价值的工具再沉淀为项目能力。不以新增工具文件作为应用本原则的必要条件。

留痕优先复用已有 CI 结果、测试输出、PR 验证说明等载体，无需每次新增报告。证据须对应具体版本和场景，不能只写“已测试，通过”。

## 规划模板中的英文标识

`multi-phase-plan` 的模板由原版 `check-plan.mjs` 按固定英文字符串解析。以下内容属于机器标识，因此保留英文，其余说明已翻译为中文：

- 章节与子块名称，例如 `How to read this`、`Program checklist`、`Verify, live.`、`Review gate.`。
- 验证规则固定句，以及 `One box is one unit of work`、`names the evidence`、`Check a box only when its evidence exists` 等匹配片段。
- 验证路径和判定标记，例如 `Ten lanes on`、`Lane 1.`、`Save`、`Pass when`，以及 `Metric.`、`Probe.`、`Baseline.`、`Rule.`。
- 原脚本要求的关键词 `status message`、`screenshot`、`video`、`operator`，以及附录识别标记。

保留这些标识是保持原模板接口，不是本地适配。原版脚本也未改成匹配中文。

## 核对结果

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
- 137 份文本的来源 Git blob hash 与固定提交一致，62 份 YAML frontmatter 除 `description` 外均与原文一致；340 处已存在的本地 Markdown 链接及其标题锚点检查通过，3 处指向被拦截的 `make-bot-ui`，已明确列为缺口。6 张插图与原版逐字节一致。
- 从中文 `multi-phase-plan` 提取模板，仅为结构检查将模型占位符填为原版默认值 `grok-4.7-xhigh-fast`，运行未修改的原版 `check-plan.mjs`，结果为 `1 PR sections, 0 problems`。这证明模板仍通过原版结构检查，不代表实际项目计划或执行链路已经验证。
- 人工逐段核对了否定、强制、例外、回退和结束条件。结构检查证明条目及技术字面量的覆盖情况，不单独证明翻译语义或运行效果。
- 独立 Agent 对读了此前 25 份入口、流程原文与译文，阅读部分原则和 Agent 原文，并完整阅读理解、设计与审查批次的 23 份原文，以及上一批 9 份原文；本轮又完整阅读 20 份技能与 9 份附属原文、25 份上游说明及 benny 原文，并补读 Bugbot 分诊参考，以整理讨论事项；尚未对全部新增译文做独立语义审校。审阅范围在 [DISCUSSION.md](DISCUSSION.md) 中单独说明。

未执行 Codex 安装、自动选路或执行链路测试；这轮没有做运行机制适配。

## 上一版草稿

[2026-11-03 适配稿](archive/2026-11-03-adapted/README.md) 保留用于以后比较。它包含先前简化和本地化的规则，不属于当前忠实翻译基线。
