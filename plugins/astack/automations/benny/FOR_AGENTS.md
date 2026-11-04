# benny 自动化意图 <a id="benny-automation-intent"></a>

## 我想自动化什么 <a id="what-i-want-to-automate"></a>

我希望两个 Cursor 自动化在同一个 Slack 问题频道中协作。

### 自动化 1：分诊问题报告 <a id="automation-1-triage-issue-reports"></a>

- 触发：配置的来源 Slack 频道中有人发布新的顶层报告时，我希望自动化从该报告启动，并保留它原始的讨论串坐标。
- 行为：我希望它阅读讨论串及附件，将报告分为 bug 或性能问题、功能请求、问题或反馈，或需要重新路由的报告；路由前先追踪可能负责的层次。
- 跟踪器：我希望它在配置的跟踪器中搜索重复项，更新明确重复的 issue，仅为明确且确实新增的 bug 创建工单。
- 工具：我需要 Slack 讨论串读取与回复权限、配置的跟踪器集成，以及可选的路由表。
- 结果：我希望来源讨论串中恰好有一条回复，包含简短结论及 `[benny:bug]`、`[benny:performance]` 或 `[benny:other]`。bug 或 performance 标记可以包含跟踪器 URL。
- 边界：我绝不希望这个自动化在来源频道发布根消息。

### 自动化 2：复现并修复已确认的 bug <a id="automation-2-reproduce-and-fix-confirmed-bugs"></a>

- 触发：我希望这个自动化从相同的新顶层报告启动，或使用设置时选定的另一种受支持触发器，然后在原始讨论串中等待可信分诊标记。
- 关口：有人明确负责修复时，我希望它停止。如果已有 pull request 或已合并 commit 可能修复该报告，我希望执行验证，而不是另做竞争性改动。
- 行为：我希望它使用配置的控制适配器和功能地图，通过真实 UI 将确切症状复现两次，并采集截图、视频和只读状态交叉检查。
- 修复：我希望它验证已有 pull request，不在其上另写修复。确认复现后，可以尝试一次有边界的根因修复；测试成本低时使用 tdd，对影响范围做冒烟检查，且只有前后证据通过时才创建 Draft pull request。
- 工具：我需要 Slack 讨论串读取与回复权限、仓库与历史访问权限、创建 Draft pull request 的能力、配置的跟踪器和控制适配器。
- 结果：我希望来源讨论串或可选的运维讨论串中有证据和已验证结果，以及可选的 Draft pull request。更新应简洁。
- 边界：我绝不希望这个自动化在来源频道发布根消息。

### 共享规则 <a id="shared-rules"></a>

- 我希望整个运行期间，来源频道和根讨论串坐标保持不可变。
- 我将工具型和调试 bot 视为证据来源，不视为委派对象或修复负责人。
- 我允许子 Agent 协助，但它们不能向 Slack 发消息，也不能接收 Slack 凭据。
- 我希望整个包提交到目标仓库的 `.cursor/automations/benny/`。其中的 `SKILL.md` 文件是直接读取的自动化指令，不是注册的插件技能。
- 我希望通过目标仓库已提交的 `.cursor/settings.json` 启用 pstack，仅用于 `how`、`why`、`tdd`、`unslop` 及所需原则技能等共享依赖。
- 我希望每个实际自动化提示词直接读取其已提交操作文件。不要使用插件缓存路径、复制摘录或 slash 技能发现。
- 我将用户拥有的配置、功能地图、路由表和密钥保存在 `.cursor/automations/benny/` 之外，避免包刷新覆盖它们。
- 频道坐标、跟踪器访问、控制适配器或功能地图缺失或不确定时，我希望两个自动化都停止，而不是继续。
- 我只要 Draft pull request。不要合并或部署。

### 我的配置 <a id="my-configuration"></a>

- 来源 Slack 频道：`<channel>`
- 可选运维频道：`<channel or none>`
- 仓库和默认分支：`<repo>`、`<branch>`
- 跟踪器：`<type, team, project, labels, intake status>`
- 路由表：`<path or none>`
- 分诊身份：`<slack identity>`
- 控制技能：`<configured skill or adapter>`
- 功能地图：`<committed same-repo path outside the copied pack, or behavior to paraphrase>`
- 模型：`<triage, reproduce, code, media review>`
- 状态 emoji 字符串：`<seen, reproducing, reproduced, blocked, fixing, failed, pull request opened>`
- 预算：`<polling, verdict wait, follow-up, repro, rejection, fix>`
- 可选 bot token 能力：`<none, file download, or editable operations status>`

从 [`configuration.example.yaml`](./templates/configuration.example.yaml) 和 [`feature-map.example.md`](./skills/reproduce-and-fix-issues/references/feature-map.example.md) 开始。在本包之外复制并填写它们，例如放在 `.cursor/benny/` 下。密钥值保存在密钥管理器或环境中。

## 给 Agent 的要求 <a id="for-the-agent"></a>

用户通过让 Cursor 读取本文件进入设置。不要寻找或调用发现的 benny slash 技能。

1. 询问将在哪个仓库运行自动化。
2. 将包含本 `FOR_AGENTS.md` 的目录视为源包。
3. 将整个源包合并到 `<target-repository>/.cursor/automations/benny/`。
4. 保留所有目标独有文件。绝不删除无关文件，也不覆盖用户拥有的配置、功能地图或路由表。
5. 源托管路径上的已有目标文件存在差异时，审核 diff，并在不丢弃本地修改的前提下合并。归属不明确时，停止，并在替换前询问。
6. 确认复制后的 `FOR_AGENTS.md` 和 `skills/setup-benny/SKILL.md` 存在于目标仓库。
7. 直接从目标仓库读取并遵循 `.cursor/automations/benny/skills/setup-benny/SKILL.md`。

我希望你将以下条目合并到目标仓库的 `.cursor/settings.json`：

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

保留所有无关设置和插件。已有文件使用 JSONC 时，保留注释和有效 JSONC 语法。

我希望由一个以目标仓库为根目录的新 Agent 验证。确认 pstack 的 `how`、`why`、`tdd`、`unslop` 和 benny 使用的原则技能能在项目范围解析。不要将当前会话或用户级安装加载的技能计入。

如果项目级插件不可用，或任一共享依赖无法解析，停止并说明什么失败。不要将 `.cursor/automations/benny/skills/` 加入插件清单，也不要期待其中的文件出现在 slash 技能列表里。

告诉我，在启用任一自动化前，必须提交 `.cursor/settings.json`、`.cursor/automations/benny/` 及引用的所有不含密钥的配置。在我明确要求前，不要创建或更新自动化。

首次创建时，对分诊使用一次内置 `/automate`，对复现与修复再使用一次。先完成第一个自动化的草稿审核、批准、就绪检查和 Automations 编辑器交接，再开始第二个。

将这里的意图和完成的配置用自己的话写入各自草稿。分诊提示词必须读取并遵循 `.cursor/automations/benny/skills/triage-issue-reports/SKILL.md`。复现提示词必须读取并遵循 `.cursor/automations/benny/skills/reproduce-and-fix-issues/SKILL.md`。只有 `/automate` 确认这些文件已提交到自动化运行的仓库后，才使用这些仓库相对路径。

对于已有自动化，不要用 `/automate` 检查或更新它们。验证配置，然后使用复制后的设置文件中的简短字段清单，让我直接在各自编辑器中修改。不要创建重复项。
