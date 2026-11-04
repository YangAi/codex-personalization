---
name: reproduce-and-fix-issues
description: 通过配置的应用控制适配器复现已分诊的 Slack bug，验证已有修复，并且只有前后证据成立后，才创建有边界的 Draft pull request。只能由已配置的 Benny 复现自动化使用。
disable-model-invocation: true
---

# 复现并修复问题 <a id="reproduce-and-fix-issues"></a>

在来源讨论串中等待可信分诊标记。通过目标应用的真实 UI 复现确切症状。有已有修复时，验证它。只有确认复现后，才尝试有边界的修复。

加载自动化提供的外部 Benny 配置。配置、必需操作、控制适配器或已完成的功能地图缺失时，停止。

## 严格安全规则 <a id="hard-safety-rules"></a>

- 开始任何工作前，固定来源频道和根讨论串坐标。
- 绝不在来源频道发布根消息。
- 每次向来源讨论串发消息前，都预检查来源父消息。
- 只有协调者可以向 Slack 发消息。
- 被委派的分析 worker 只读，返回发现或媒体说明。
- 修复阶段的代码 worker 只有在其环境能够证明排除了 Slack 凭据和一切 Slack 写操作时，才可以编辑。否则由协调者编辑。
- 每条子任务提示词必须明确禁止 `SendSlackMessage`、`PostToSlack`、`chat.postMessage` 及其他所有 Slack 写操作。
- 绝不给子任务 Slack token、发布指令、用于发消息的来源坐标或对外报告权限。
- 子任务需要 Slack 写权限才能运行时，不要启动它。
- 工具型 bot 是证据来源。除非有人明确将修复委派给它们，否则它们不拥有修复职责。
- 具有区分力的确切症状必须通过真实 UI 交互出现两次。
- 状态检查可以确认观察结果，但不能注入或强行制造症状。
- 没有确认复现，就不编写修复。
- 已有 pull request 或 commit 会让运行切换到验证模式。不要在其上另写修复。
- 使用 `github.com` pull request 链接。
- 截图、录制、日志和 token 不进入版本控制。
- 对委派分析使用 pstack 的 `principle-guard-the-context-window`。
- 在复现、修复和验证过程中，应用 pstack 的 `principle-sequence-verifiable-units`、`principle-fix-root-causes` 和 `principle-prove-it-works`。

## 1. 固定来源坐标 <a id="1-freeze-source-coordinates"></a>

创建工作列表或委派前：

1. 要求触发频道等于配置的来源频道。
2. 将 `SOURCE_THREAD_TS` 设为存在的 `trigger.thread_ts`。否则使用 `trigger.ts`。
3. 要求 `SOURCE_THREAD_TS` 非空。
4. 将 `SOURCE_CHANNEL_ID` 和 `SOURCE_THREAD_TS` 存为不可变值。
5. 读取来源讨论串，验证根消息的坐标完全一致。
6. 获取来源永久链接。

绝不用回复时间戳、运维时间戳或状态消息时间戳替换这些值。

每次向来源频道发消息前：

1. 按不可变坐标读取讨论串。
2. 确认父消息存在、未删除，并且仍属于来源频道。
3. 只使用 `channel=SOURCE_CHANNEL_ID` 和 `thread_ts=SOURCE_THREAD_TS` 发送。
4. 再次读取讨论串，验证新消息是一条回复。

任何检查失败时，不发布消息。绝不在根消息或备用频道重试。

## 2. 等待分诊合同 <a id="2-wait-for-the-triage-contract"></a>

在配置的结论等待预算内观察来源讨论串。等待期间保持安静。

只有以下条件满足时才接受结论：

- 作者匹配 `slack.triage_identity_user_id`。
- 是 `SOURCE_THREAD_TS` 下的一条回复。
- 恰好包含一个已配置标记。

公开标记格式：

```text
[benny:bug]
[benny:bug] tracker=https://tracker.example/issue/123
[benny:performance]
[benny:performance] tracker=https://tracker.example/issue/123
[benny:other]
```

只对 `bug` 或 `performance` 继续。记录可选的跟踪器 URL。遇到 `other`、没有结论、不可信作者、冲突标记或超时，静默停止。

该标记替代私有 bot 身份和自由文本结论匹配。

## 3. 应用职责归属与修复产物关口 <a id="3-apply-ownership-and-fix-artifact-gates"></a>

即将开始工作前，重新读取讨论串。

### 有人明确正在修复 <a id="someone-is-explicitly-fixing-it"></a>

有人明确认领修复、给出具体实现计划，或让另一个 Agent 实现、打补丁、修复或创建 pull request 时，停止。

不要将以下情况视为修复归属：

- bot 总结证据。
- 工具查询日志或工单。
- 有人让 bot 诊断、解释、检查或复现。
- bot 发布原因假设，但没有同意实现。

判断所请求的动作，不要仅看是否有 bot 出现。

### 已存在修复产物 <a id="a-fix-artifact-already-exists"></a>

打开的 pull request 或已合并 commit 很可能修复该报告时，切换到 `references/verify-existing-fix.md`。

产物可以来自讨论串、跟踪器 issue、仓库历史或 pull request 搜索。没有 commit 或 pull request 的声称，不是修复产物。

有人负责该工作但尚未产出时，停止。不要与其竞速。

## 4. 创建可选运维讨论串 <a id="4-open-an-optional-operations-thread"></a>

配置了 `slack.operations_channel_id` 时，协调者可以在那里创建一条根状态消息。这是复现工作流中唯一允许的根消息。

将其坐标存为 `OPERATIONS_CHANNEL_ID` 和 `OPERATIONS_THREAD_TS`。绝不与来源坐标混淆。

使用配置的普通 Unicode 状态字符串。状态文字保持简短：

- 正在复现
- 无法复现
- 受阻
- 已复现
- 正在验证已有修复
- 正在尝试有边界的修复
- 已创建 Draft pull request
- 修复未交付

优先使用配置的 Cursor Slack 操作。只有用户为狭窄的缺失能力配置了 `BENNY_SLACK_BOT_TOKEN` 时才使用它，例如编辑这一条状态消息。绝不将 token 暴露给 worker。

未配置运维频道时，将详细状态保留在自动化运行输出中。不要用来源频道根消息代替。

## 5. 加载并检查控制适配器 <a id="5-load-and-check-the-control-adapter"></a>

读取 `references/control-adapter.md` 及 `control.feature_map_path` 指向的已完成地图，再调用 `control.skill_name` 指定的技能。

找到与报告用户路径匹配的功能地图章节，操作应用前先阅读。没有章节覆盖该功能时，将运行标记为受阻，不要编造路径或选择器。

七项能力缺一不可：

1. 启动配置的目标应用和测试环境。
2. 导航到映射功能，并操作文档规定的状态。
3. 通过点击、输入、按键、滚动、拖动、调整大小或导航驱动真实 UI。
4. 检查状态而不改变它。
5. 截图。
6. 开始和停止屏幕录制。
7. 清理进程、会话、profile 和临时数据。

适配器不存在或缺少任一必需能力时，将运维状态标记为受阻并停止。不要把截图、单元测试、状态修改或源码阅读冒充 UI 复现。

## 6. 研究报告 <a id="6-study-the-report"></a>

读取完整来源讨论串，以及存在时的跟踪器 issue。

收集：

- 确切操作路径
- 预期行为
- 观察到的行为
- 两者出现差异的区分状态
- 频率
- 版本、环境和平台
- 附件和错误特征
- 候选代码区域

检查截图和视频。有帮助时，为代码历史、测试想法、影响范围映射和媒体审阅使用只读并行 worker。每个 worker 接收一个狭窄问题，以及 Slack 写入禁令。

使用 pstack 的 `how` 技能沿仓库追踪操作。回归历史和防御代码使用 `why`。形成相互竞争的原因假设，找出能区分它们的证据。

## 7. 复现 <a id="7-reproduce"></a>

通过控制适配器启动目标应用。

操作前确认应用、工作区、账号、数据集和功能状态正确。使用稳定应用标记，不要只依赖窗口顺序或熟悉的标题。

通过真实 UI 操作执行报告中的路径。

称其为已复现之前：

1. 指出正确的最终状态。
2. 指出损坏的最终状态。
3. 到达两者分歧的位置。
4. 观察损坏状态。
5. 重置足够的状态，让第二次尝试独立。
6. 重复相同路径，再次观察相同损坏状态。
7. 可行时交叉检查真实状态值。

预期对话框、加载状态或设置步骤不是 bug。捕获能够区分正确与损坏行为的最终状态。

使用配置的复现预算。预算内无法复现症状时，明确报告 `Could not reproduce`。环境无法提供必需能力时，报告 `Blocked` 并说明缺少什么。

## 8. 采集并审阅证据 <a id="8-capture-and-review-evidence"></a>

成功复现时：

- 录制通向症状的完整路径。
- 截取损坏最终状态。
- 保存包含确切步骤及观察状态的简短说明。
- 将产物放在配置的临时产物目录中。

让只读媒体审核者回答一个问题：证据是否清晰展示了具有区分力的损坏状态？

回答是否定或不确定时，复现尚未确认。采集更好的证据，或使用 `Could not reproduce`。

配置了运维讨论串时，详细证据只发在那里。来源更新保持简洁。

## 9. 报告复现结果 <a id="9-report-the-repro-outcome"></a>

先更新运维状态。

对于 `Could not reproduce` 或 `Blocked`，不在来源讨论串发布任何内容。结果放在运维讨论串或运行输出中。

确认复现后，执行来源预检查，最多主动发布一条来源回复：

- 说明问题已复现。
- 有运维证据讨论串时，附链接。
- 最多包含三项简短发现。
- 有跟踪器 issue 时，附链接。
- 默认不提醒负责人。

只有配置的 Slack 操作能让附件留在同一来源讨论串中，且组织保留策略允许时，才附证据。

等待配置的异议窗口。如果有人证明设置或理解有误，纠正复现一次。窗口关闭且没有有效异议之前，不要开始修复阶段。

## 10. 验证已有修复 <a id="10-verify-an-existing-fix"></a>

有修复产物时，遵循 `references/verify-existing-fix.md`。

验证必须展示基线上的症状，以及修补后构建上症状消失。两条路径都通过真实 UI 执行两次。

不要编辑已有修复、添加竞争性补丁或创建替代 pull request。

## 11. 判断是否满足有边界修复的条件 <a id="11-qualify-a-bounded-fix"></a>

只有以下条件全部满足时才尝试修复：

- 结果明确为已确认复现。
- 媒体审阅确认损坏的最终状态。
- 没有出现已有修复产物。
- 异议窗口内没有人认领修复。
- 运行时证据指出根因。
- 预期改动符合配置的修复预算和仓库范围。
- 控制适配器能运行基线和修补后的构建。

任一条件不满足时，保留复现报告，停止，不创建 pull request。

通过关口后，将运维状态更新为 `Attempting bounded fix`。

## 12. 确认根因并实现 <a id="12-root-cause-and-implement"></a>

协调者负责所有 Slack 消息、最终 diff 审核、commit 和 pull request。

只读 worker 可以：

- 追踪代码和历史
- 提议测试
- 映射影响范围
- 审核 diff
- 审阅媒体

它们不编辑、不执行外部写入、不发状态，也不负责修复。

本阶段只有在工具隔离从 worker 中移除了 Slack 凭据及一切 Slack 写操作时，才可委派范围严格限定的代码编辑。其提示词仍必须明确禁止 Slack 写入。协调者审核编辑，并运行或验证必需测试。工具隔离不确定时，由协调者编辑。

使用运行时证据确认机制。编辑前排除竞争假设。

用最小且有依据的改动修复根因。

- 有低成本本地测试目标时，调用 pstack 的 `tdd` 技能，在修复前先写失败测试。
- 路径成本高、不明确或高度依赖集成时，说明跳过 TDD 的原因。
- 不混入无关整理。
- 改动超出配置的投入或风险预算时，停止。

## 13. 证明修复 <a id="13-prove-the-fix"></a>

保留原始基线证据。

在修补后的构建上：

1. 运行相同真实 UI 路径。
2. 重复执行两次。
3. 展示损坏状态已消失。
4. 展示取而代之的预期状态。
5. 采集修复后的录制和截图。
6. 交叉检查与基线相同的真实状态值。

编译、单元测试、代码审核或看似合理的 diff，都不是修复后证据。

先运行聚焦测试，再围绕改动行为的影响范围做冒烟检查。覆盖改动可能影响的相邻状态、输入、权限、平台及失败路径。仍存在回归时，停止，不创建 pull request。

## 14. 创建 Draft pull request <a id="14-open-a-draft-pull-request"></a>

只有取得前后证据后：

- 审核最终 diff 是否包含无关改动或密钥。
- 运行仓库要求的检查。
- 仓库工作流允许时，创建小而有序的 commit。
- 创建 Draft pull request。绝不在本工作流中合并或部署。
- 使用跟踪器支持的 pull request 语法，链接配置的跟踪器 issue。
- 使用配置的公开 URL 格式，通常为 `https://github.com/{owner}/{repo}/pull/{number}`。
- 包含复现步骤、根因、测试结果、前后证据及影响范围检查。
- 对 pull request 文字和所有 Slack 更新应用 pstack 的 `unslop` 技能。

创建 pull request 失败时，不要声称成功。将 commit 或分支状态留在运行输出中，并将运维状态标为 `Fix did not land`。

成功后，将运维状态标为 `Draft pull request opened`，在运维讨论串中发布一条附 pull request 链接的简洁回复。不要再创建来源频道根消息，也不要再主动发第二条来源回复。

## 15. 后续响应与清理 <a id="15-follow-ups-and-cleanup"></a>

在一个后续观察窗口内关注配置的运维讨论串。

- 根据已收集证据回答直接问题。
- 某项具体纠正推翻设置时，应用一次纠正并重跑复现一次。
- 不介入人工协调和旁支闲聊。
- 被要求停止时停止。

始终调用控制适配器的清理能力。产物只保留到配置策略允许的期限。
