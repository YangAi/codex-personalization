---
name: setup-benny
description: 配置 Benny 并准备其分诊与复现自动化。用于安装 Benny，或更改其 Slack、跟踪器、仓库、路由、控制、模型或预算设置。
disable-model-invocation: true
---

# 设置 Benny <a id="set-up-benny"></a>

Benny 作为未启用的自动化包随 pstack 提供。插件清单只公开 pstack 的常规技能根目录；本文件及另外两个操作文件都不是 slash 技能。

用户通过让 Cursor 读取该包的 `FOR_AGENTS.md` 进入设置。引导流程将整个包复制到目标仓库，然后直接读取 `.cursor/automations/benny/skills/setup-benny/SKILL.md` 中的本文件。

Benny 需要外部配置和两个实际运行的 Cursor 自动化。

用户没有明确要求时，不要创建或更新自动化。绝不把密钥值放进插件文件、提示词或已提交的配置中。

## 1. 复制包并启用共享 pstack 技能 <a id="1-copy-the-pack-and-enable-shared-pstack-skills"></a>

在询问 Benny 配置以及调用内置 `/automate` 技能之前，先完成此步骤。

询问将在哪个仓库运行自动化。源包是包含 `FOR_AGENTS.md` 的目录。目标位置是 `<target-repository>/.cursor/automations/benny/`。

将整个源包合并到目标位置：

1. 目标位置不存在时创建它。
2. 将每个源文件复制到相同的相对路径。
3. 保留仅存在于目标位置的文件。安装或刷新时，绝不删除无关文件。
4. 将用户拥有的配置、功能地图和路由表保存在目标目录之外。绝不覆盖它们。
5. 已有的源托管文件存在差异时，检查 diff，并在不丢弃本地修改的前提下合并。归属不明确时，停止，并在替换前询问。
6. 验证目标位置包含 `FOR_AGENTS.md`、本设置文件、两个操作文件、它们的参考资料及模板。

如果本文件已经从目标位置读取，则视为复制已完成，但继续之前仍执行同样的验证。

将 pstack 添加到目标仓库的 `.cursor/settings.json`。文件或 `.cursor` 目录不存在时创建它。

将以下条目合并到已有 JSON 或 JSONC 中：

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

保留所有无关的顶层设置及其他插件条目。如果 `plugins.pstack` 已存在，只修改其 `enabled` 值。文件使用 JSONC 时，保留注释及有效的 JSONC 语法。编辑后验证文件。

重新加载目标项目，或启动一个以该项目为根目录的新 Agent。验证以下共享 pstack 技能能从项目范围解析：

- `how`
- `why`
- `tdd`
- `unslop`
- `principle-separate-before-serializing-shared-state`
- `principle-minimize-reader-load`
- `principle-guard-the-context-window`
- `principle-sequence-verifiable-units`
- `principle-fix-root-causes`
- `principle-prove-it-works`

从当前会话或用户级插件加载的技能不算。检查必须证明，目标仓库中的新 Agent 是通过项目设置获得 pstack 的。

如果无法在项目范围安装插件，或任一共享依赖无法解析，停止并说明失败原因。

Benny 文件直接从 `.cursor/automations/benny/` 读取。不要将该目录加入插件清单，也不要期待其中的 `SKILL.md` 文件出现在 slash 技能列表里。

告诉用户，在启用任一自动化之前，必须提交 `.cursor/settings.json`、`.cursor/automations/benny/` 及引用的所有不含密钥的配置。用户未要求时，不要提交它们。

这项检查通过后，实际自动化的提示词可以通过稳定的仓库相对路径读取已提交的操作文件。不得嵌入插件缓存路径，也不得复制文件内容。

## 2. 调整配置 <a id="2-adapt-the-configuration"></a>

打开以下已复制的示例：

- `../../templates/configuration.example.yaml`
- `../reproduce-and-fix-issues/references/feature-map.example.md`

在 `.cursor/automations/benny/` 之外创建由用户拥有的副本。这些是配置文件，不属于包文件。位置示例：

- 项目配置，例如 `.cursor/benny/configuration.yaml`
- 项目功能地图，例如 `.cursor/benny/feature-map.md`
- 项目路由表，例如 `.cursor/benny/routing.md`
- 用户配置，例如 `~/.config/benny/configuration.yaml`
- 用户功能地图，例如 `~/.config/benny/feature-map.md`

为自动化可能复现的每项用户可见功能填写一个功能地图章节。保持用户视角。不要在地图中固化实现细节或当前代码路径。

不要编辑已复制的示例。包刷新可以在检查冲突后更新源托管文件，但绝不能触碰用户拥有的副本。

新的自动化 checkout 必须读取这些文件时，优先使用目标仓库中已提交且不含密钥的文件。否则，将所需值用自己的话写入实际提示词。只有内置 `/automate` 技能确认文件已提交到自动化运行的仓库后，才能引用该仓库文件。

对于已提交的包文件和配置文件，使用稳定的仓库相对路径。实际自动化中绝不引用插件源目录或插件缓存路径。

## 3. 填写必需选择 <a id="3-fill-the-required-choices"></a>

询问或确认：

- 来源 Slack 频道 ID
- 可选的运维或状态频道 ID
- 仓库 URL 和默认分支
- 分诊身份或 Slack 用户 ID
- issue 跟踪器类型、团队、项目、标签及受理状态
- 跟踪器适配技能或 MCP 操作
- 可选的路由表路径
- 必需的控制技能名称
- 必需的用户视角功能地图路径
- 状态 emoji 字符串
- Pull request URL 格式
- 轮询及投入预算
- 分诊、复现、代码工作及媒体审阅所用的模型 slug

只使用用户的 Cursor 模型选择器或受支持模型列表中显示为可用的模型 slug。不要猜测 slug，也不要沿用私有默认值。

来源频道、分诊身份、仓库、跟踪器适配器、控制技能和功能地图必须明确。任何必填值仍有歧义时，使设置失败。

保存之前，对最终的自动化名称、描述及薄层提示词应用 pstack 的 `unslop` 技能。

## 4. 检查集成能力 <a id="4-check-integration-capabilities"></a>

分诊自动化需要：

- 对配置的来源 Slack 频道及其讨论串的读取权限
- 在该频道中回复讨论串的权限
- 报告包含媒体时，访问附件元数据及下载文件的权限
- 通过配置的 issue 跟踪器适配器进行搜索、读取、创建和更新的权限

复现自动化需要：

- 来源讨论串的读取权限
- 在来源频道中回复讨论串的权限
- 可选的、在配置的运维频道中发布和编辑消息的权限
- 仓库及历史的读取权限
- 可创建 Draft pull request 的操作
- 配置的控制适配技能

读取和发布优先使用已配置的 Cursor Slack 操作。可选的 `BENNY_SLACK_BOT_TOKEN` 可以补足狭窄缺口，例如编辑一条运维状态消息或下载附件。值应保存在密钥管理器或环境中，不放在 YAML 里。

不要使用未公开文档的集成端点。

## 5. 准备路由表 <a id="5-prepare-the-routing-map"></a>

如果用户希望重新路由或提醒负责人：

1. 将 `../triage-issue-reports/references/routing.example.md` 复制到 `.cursor/automations/benny/` 之外。
2. 将每个占位符替换为公开值或组织内部值。
3. 默认关闭负责人提醒。
4. 只允许提醒已配置的功能负责人，或经确认可能引入回归的作者。

未配置路由表时，分诊可以给报告分类，但不得猜测目标位置或负责人。

## 6. 验证控制适配器 <a id="6-verify-the-control-adapter"></a>

读取 `../reproduce-and-fix-issues/references/control-adapter.md` 及用户完成的功能地图。

确认指定技能能够：

- 启动目标应用
- 通过真实 UI 导航到每项映射功能
- 通过声明的适配器操作覆盖映射状态
- 检查状态，而不强行制造结果
- 截图
- 开始和停止录制
- 清理自己的进程和临时数据

缺少任何能力时，保持复现自动化禁用。它必须在条件不满足时停止，不能声称完成了未实际执行的复现。

## 7. 准备实际自动化 <a id="7-prepare-the-live-automations"></a>

询问这是首次创建，还是配置已有自动化。

两条路径都应从复制的包中读取 `../../FOR_AGENTS.md`，将它作为用户意图的首要来源。用它理解两个触发器、工具、指令、结果和共享规则。

### 首次创建 <a id="first-time-creation"></a>

一次创建一个自动化。

对每个自动化：

1. 读取对应的已复制提示词模板，作为次要内部来源材料。
2. 将 `FOR_AGENTS.md`、完成的 Benny 配置和模板意图转成完整的自然语言请求。
3. 在实际提示词中，要求读取并遵循 `.cursor/automations/benny/` 下对应的、已提交的确切操作文件。
4. 使用稳定的仓库相对路径，不使用插件源路径或缓存路径。不要将操作文件内容复制进实际提示词。
5. 读取并遵循内置 `automate` 技能。
6. 让 `automate` 发现 Slack 频道、仓库及已连接集成。
7. 让 `automate` 确认复制的包及引用的所有配置文件，都已提交到自动化将运行的同一仓库。
8. 让 `automate` 展示草稿表、取得批准、询问是否准备好，并打开 Automations 编辑器。
9. 完成本自动化的编辑器交接后，再开始下一个。

将以下完整分诊意图交给 `automate`，并根据配置填入具体值：

- 名称为 `benny-triage`。
- 每次运行都读取并遵循 `.cursor/automations/benny/skills/triage-issue-reports/SKILL.md`。
- 配置的来源 Slack 频道中，每条新的顶层报告都触发运行。
- 读取触发它的讨论串，只在该讨论串内回复。
- 使用配置的 issue 跟踪器集成。
- 分类、检查证据、追踪原因、去重，只为明确的新 bug 创建 issue。
- 只在讨论串内发布一条结论，结尾附配置的 `[benny:bug]`、`[benny:performance]` 或 `[benny:other]` 标记，以及可选的跟踪器 URL。
- 绝不在来源频道发布根消息。

分诊编辑器交接完成后，将以下完整复现与修复意图交给 `automate`：

- 名称为 `benny-reproduce`。
- 每次运行都读取并遵循 `.cursor/automations/benny/skills/reproduce-and-fix-issues/SKILL.md`。
- 由配置的来源 Slack 频道中相同的新顶层报告触发。
- 使用配置的仓库和默认分支。
- 读取来源讨论串，只在其中回复。
- 包括创建 pull request，以及配置的跟踪器、控制适配器和功能地图要求。将映射的用户路径和状态用自己的话写出，除非 `automate` 确认同一仓库中有符合条件的已提交文件。
- 行动前等待可信的分诊标记。
- 通过映射的真实 UI，将确切症状复现两次并采集证据。
- 验证已有修复，不在其上另写修复。
- 只有确认复现后，才尝试可选的、有边界的修复；证据和检查通过后，创建 Draft pull request。
- 绝不在来源频道发布根消息。

不要重复 `automate` 在 Slack、仓库、集成、完整性、身份验证、草稿审核、批准、就绪确认或编辑器交接方面的工作。

### 已有自动化 <a id="existing-automations"></a>

内置 `automate` 技能只用于创建。不要用它搜索、检查或更新已有自动化。

完成配置、路由、控制适配器及功能地图验证。然后向用户提供以下简短编辑器检查清单。

对于已有分诊自动化，更新：

- 名称和描述
- 直接要求读取 `.cursor/automations/benny/skills/triage-issue-reports/SKILL.md` 的指令
- 新顶层 Slack 报告触发器及来源频道
- Slack 讨论串读取和回复能力
- issue 跟踪器集成
- 用自己的话表述的分诊指令、仅在讨论串内回复的规则，以及 Benny 结论标记

对于已有复现自动化，更新：

- 名称和描述
- 直接要求读取 `.cursor/automations/benny/skills/reproduce-and-fix-issues/SKILL.md` 的指令
- 匹配的 Slack 触发器及来源频道
- 仓库和默认分支
- Slack 讨论串读取和回复能力
- Pull request 操作
- 跟踪器、控制适配器及功能地图要求
- 用自己的话表述的等待标记、证据、验证及有边界修复指令

请用户直接在各自的 Automations 编辑器中更新已有自动化。不要创建替代品或重复项。

### 创建边界 <a id="creation-boundary"></a>

绝不直接调用自动化后端服务或后端自动化工具。绝不使用携带草稿字段的浏览器 URL。绝不构造或打开 Cursor 协议深链接。对于新自动化，唯一的完成路径是内置 `automate` 技能经过审核的 Automations 编辑器交接。

编辑器保存后，在讨论串安全测试通过之前，不要启用任何一个自动化。

## 8. 测试讨论串安全 <a id="8-test-thread-safety"></a>

使用测试频道或无害的测试报告。

测试前，确认目标仓库的 `.cursor/settings.json`、`.cursor/automations/benny/` 及引用的每份不含密钥的配置文件，都已提交到自动化 checkout 使用的分支。确认两个实际提示词都指向各自确切的、已提交的操作文件。任何检查失败时，停止。告诉用户，自动化尚不能启用。

验证：

1. 分诊保存根消息的 `thread_ts`，并且只发布一条作为回复的结论。
2. 结论包含一个已配置标记。
3. 复现仅接受来自配置的分诊身份的标记。
4. 复现始终保留相同、不可变的来源坐标。
5. 来源频道中不出现根消息。
6. 被委派的 worker 无法使用任何 Slack 写操作。
7. 缺少坐标、父消息已删除或预检查失败时，不发布消息，也不创建跟踪器 issue。

全部七项检查通过后，才启用正常流量。
