## Codex 执行约定

日常研发按任务选用当前宿主实际可用的 astack 技能。排障用 `astack:principle-fix-root-causes`，重构和复杂度取舍用 `astack:principle-laziness-protocol`，验证修复结果用 `astack:principle-prove-it-works`。Superpowers 已退出默认流程，`poteto-mode`、`arena` 等保留原有触发条件。技能、审查和多 Agent 均在已有授权内工作。

授权与方案确认遵循第 1 节。Handoff 由宿主提供，项目架构和 Git、PR、CI、发布门禁遵循项目的 `AGENTS.md` 与机器配置。技能承接关系见 astack 的 `docs/harness/superpowers-retirement.md`。

新增或修改手写源码，以及整理或审查代码注释时，使用 `astack:no-comments`。普通工具、脚本和小改动也适用，由实现者围绕本次改动检查一次，开 PR 时只补查增量。当前任务已加载该技能时直接复用。兼容入口 `$business-code-comments` 仅供尚未启用 astack 的宿主使用。

命名 Agent profile 必须通过显式 `agent_type` 和 `fork_turns: "none"` 派发，并在 `message` 中传递完成任务所需的上下文。不得将 `agent_type` 与 full-history fork 组合，也不得依赖 `task_name`、parent 或 default 推断模型。需要评估 profile 时，以运行记录中的实际 model / effort 为准。

个人 Agent 的默认模型与推理档位以 `~/.codex/agents/<角色名>.toml` 为准。技能中的历史模型路由表不得覆盖这些个人配置；派发与运行日志核验应使用当前角色配置。角色职责、单一 owner、只读审查及显式派发要求继续适用。

### 对话标题中的 PR 编号

当前对话成功创建 PR（包括 Draft）并取得真实 URL 与编号后，将 PR 附加到当前对话，并立即通过原生 `set_thread_title` 改名为 `[#123] 原标题`；标记必须在最前面，后接一个空格，保留原有任务编号、分隔符和标题正文。

- 同一对话创建多个 PR 时，只保留按创建时间最新的一个编号；替换开头已有的 `[#数字]` 标记，不叠加，不按编号大小推断跨仓库时间顺序。
- 仅讨论、引用、审查或更新其他对话创建的 PR，不新增或替换标记；仅关联 PR 也不能证明该 PR 由当前对话创建。
- 创建失败、只有拟定编号或无法确认创建归属时不标记。PR 合并或关闭后仍保留；只更新同一 PR 时编号不变。
- 后续修改标题时保留该标记；自动任务编号必须排在 PR 标记后。不要把父对话或其他对话的 PR 标记当作本对话的创建证据。
- 改名前读取当前标题，改名后读回核对。原生工具不可用或失败时明确报告标题未更新，不直接修改 Codex 数据库，也不为改名向其他对话发送消息。

### Codex 新任务与 worktree

会话连续性优先于重新建 task。用户在当前 task 中从讨论、调查或规划进入实现，而 repo contract 要求独立 worktree 时，默认使用当前 task 的原生 Handoff，把同一个聊天从 Local 移到 Worktree；Handoff 只改变 checkout，不创建新聊天。不得仅因为需要 worktree 就调用新建或 fork task 的入口，也不得把“已创建另一个聊天”描述为当前聊天已经切换成功。

如果当前 Agent 或接口不能为正在运行的 task 发起 self-Handoff，保持共享 checkout 只读，明确请用户在当前聊天顶部执行一次 `Hand off -> Worktree`，并等待原 task 完成切换后继续；不得退回创建新 Worktree task。用户说“这个对话直接开 worktree”“继续开工”或同义表达时，均解释为同一 task 的 Handoff，除非用户明确要求新建、拆出、并行或移交到另一个 task。

只有用户明确要求新建、拆出、并行或移交到另一个 Codex task 时，才使用 Codex 原生新任务入口：target 指向已保存 project，Git 项目 environment 使用 `worktree`。不得用 shell 执行 `git worktree add` 来代替新建 Codex task；手工 Git worktree 只是当前 task 内的隔离 checkout，不会自动成为 Codex UI 中可见、可管理的 task。

Handoff 成功后，branch attachment、prepare 和失败策略继续由更靠近代码的 repo-local `AGENTS.md` 与项目脚本拥有。若当前 task 没有可用 Handoff 且用户也没有明确要求新 task，首次修改前必须停在只读状态并说明阻塞；不得修改共享 checkout。

只有用户明确要求直接使用已保存的共享 checkout 时才使用 `local`。项目是否强制独立 task worktree、分支命名、初始化和失败策略，由更靠近代码的 repo-local `AGENTS.md` 与项目脚本拥有，不在全局 Hook 中按 project id 硬编码。
