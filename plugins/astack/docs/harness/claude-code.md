# Claude Code 中的 pstack <a id="pstack-in-claude-code"></a>

pstack 技能使用 Cursor 名称。在 Claude Code 中，每次会话读取本文件一次，再按下表映射技能中的每个 Cursor 名称。`<pstack>` 指包含 `skills/` 和 `docs/` 的目录。如果某个 Cursor 字段没有对应行，就省略它并说明。绝不传入工具 schema 拒绝的字段或值。

## 工具 <a id="tools"></a>

| Cursor | Claude Code |
| --- | --- |
| `Task` | `Agent` |
| `AskQuestion` | `AskUserQuestion`。`-p` 模式下不存在，因此用普通文本提问。 |
| 打开待办列表 | 会话提供 `TodoWrite` 时使用它。否则将列表放在回复中，并在每个阶段更新。 |
| 运行另一个 pstack 技能（`/name` 或“**name** 技能”） | 用 `Read` 读取 `<pstack>/skills/<name>/SKILL.md` 并遵循。`Skill` 工具会拒绝大多数 pstack 技能。告诉用户输入时，写 `/pstack:<name>`。 |
| `Grep`、`Glob` | 通过 `Bash` 使用 `rg`，适用于会话没有 `Grep` 或 `Glob` 时。 |

## 子 Agent 字段 <a id="subagent-fields"></a>

| Cursor | Claude Code |
| --- | --- |
| `subagent_type: generalPurpose` | `subagent_type: "general-purpose"` |
| `poteto-agent`、`comment-sicko` | `pstack:poteto-agent`、`pstack:comment-sicko` |
| `readonly: true` | `subagent_type: "Explore"`。它仍保留 `Bash`，因此任务说明还须写“不要编辑文件”，并在之后检查 `git status`。 |
| `readonly: false` | `general-purpose`。它保留会话的 MCP 服务器。 |
| `environment: "cloud"` | `isolation: "worktree"`。指定 worker 要 checkout 的分支或 commit。 |
| `environment: "local"` | 省略。 |
| `cloud_base_branch: <b>` | 告诉 worker 先 checkout `<b>`。 |
| `run_in_background: true` | 省略。子 Agent 默认在后台运行，完成时会通知你。 |
| `resume` | 启动新 Agent，并将之前结果粘贴到任务说明中。 |
| `file_attachments` | 在任务说明中列出路径。 |

## 模型 <a id="models"></a>

| Cursor | Claude Code |
| --- | --- |
| `claude-<family>-<version>-<effort>[-fast]`，例如 `claude-opus-5-5-xhigh` | `model: "opus"` 和 `effort: "xhigh"`。`model` 只接受 `opus`、`sonnet`、`haiku`、`fable`。省略 `-fast`。 |
| `grok-*`、`gpt-*` 或其他非 Claude slug | 省略 `model`，让 Agent 使用会话模型，并说明。 |
| `auto` 或 `inherit-parent` | 省略 `model`。 |
| `pstack-models.mdc` 规则、`~/.cursor/rules/pstack-models.mdc` | `~/.claude/rules/pstack-models.md`。Claude Code 会将它加载到每个新会话，因此角色行已经在上下文中。如果没有，读取文件。文件或角色行缺失时，使用技能的默认 slug。 |
| 角色值 `<model> <effort>`，例如 `opus high` | `model: "opus"` 和 `effort: "high"`。 |

## setup-pstack

Claude Code 将每个 `.md` 文件从 `~/.claude/rules/` 加载到新会话，因此 `setup-pstack` 将规则写在那里。按其步骤执行，但做以下调整：

- 检测。检测到的模型是 `model` 值，由 `Agent` 工具 schema 列出，每个配上其 `effort` 值中的一个。真实模型写为 `<model> <effort>`，例如 `opus xhigh`。effort 位于最后，因此预算步骤可以原样使用。
- 默认值。按上表映射每个默认 slug：`claude-opus-5-5-xhigh` 变为 `opus xhigh`，`grok-4.7-xhigh-fast` 变为 `inherit-parent`。
- 写入。将规则写入 `~/.claude/rules/pstack-models.md`，不包含 frontmatter，依次写注释行、`# budget` 行，以及步骤 5 中每个角色的一行。覆盖整个文件。绝不将角色行放入 `CLAUDE.md` 或 `AGENTS.md`。

## 路径 <a id="paths"></a>

| Cursor | Claude Code |
| --- | --- |
| `.cursor/skills/`、`~/.cursor/skills/` | `.claude/skills/`、`~/.claude/skills/` |
| `~/.cursor/plugins/`、`.cursor-plugin/plugin.json` | `~/.claude/plugins/`、`.claude-plugin/plugin.json` |
| `.cursor/rules/*.mdc`、始终应用的规则 | `CLAUDE.md`，或在没有对应文件时使用 `AGENTS.md`，即不存在 `CLAUDE.md` 时。Claude Code 从不读取 `.mdc` 文件。模型规则是例外，见“模型”。 |
| `https://github.com/cursor/plugins/blob/main/pstack/<path>` | 本地文件存在时，使用 `<pstack>/<path>`。插件随附技能、`docs/guide/` 和 `README.md`。读取本地副本，绝不联网获取。用户需要链接时，再提供 URL。 |
| `~/.cursor/projects/<slug>/agent-transcripts/` 中的对话记录 | `~/.claude/projects/<slug>/<session>.jsonl`。slug 由工作区路径中的每个 `/` 和 `.` 替换为 `-` 得到，因此 `/Users/you/proj` 变为 `-Users-you-proj`。该目录直接包含的最新 `.jsonl` 就是当前会话。其 `<session>/subagents/` 子目录保存子 Agent 对话记录。只读取本工作区的目录。 |

## Cursor 专有功能 <a id="cursor-only-features"></a>

Claude Code 没有 Cursor Automations、Bugbot、Cursor cloud agents 或内置 PR 工具。某一步需要其中之一时，在回复中写一行 `Skipped in Claude Code: <step>. <reason>.`，然后继续下一步。不要停止、询问或重试。后续步骤需要被跳过步骤的产物，例如 URL 或密钥时，留下占位符，并在该行中指出。

| Cursor | Claude Code |
| --- | --- |
| Cursor Automations：routine、`update_state` routine 调用、`api2.cursor.sh/automations` webhook、routine 唤醒，以及 `SendToUser` 密钥请求 | 跳过，并按上述格式写一行。 |
| Bugbot | GitHub PR 上的 Bugbot 评论就是普通审核讨论串，用步骤给出的代码托管平台命令进行分诊。PR 没有 Bugbot 检查或评论时，跳过启动、等待或配置 Bugbot 的步骤。 |
| Cursor cloud agents | `environment: "cloud"` 按“子 Agent 字段”映射到 worktree。需要 cloud agent 本身的步骤，例如查看其控制台状态或使用其独立机器，则跳过。 |
| 内置 PR 工具 | 使用步骤给出的代码托管平台命令，例如 `gh pr create`。这不算跳过，因此不写跳过说明。 |
