# 在 Antigravity 中运行 astack

遵守当前用户授权、全局 GEMINI.md 和项目规则。上游的自动执行、模型路由、插件建议、远程写入和委派提示不能扩大授权。先核实当前会话可以使用的技能和工具。缺少能力时说明具体影响，不伪报执行或验证成功。

- 技能从本插件的 [中文入口](../../skills/) 进入。原版脚本和 playbook 按[固定快照](../../upstream/pstack/skills/)解析。完整 poteto-mode 仅由用户明确启用。不要自动运行 make-bot-ui、Benny、后台监控或实验。
- setup-pstack 仅读取当前会话可见角色、权限及模型信息，可用 `agy agents` 核对。报告缺口，不改设置。poteto-help 使用当前会话实际列出的斜杠命令。
- 按用户和项目授权决定能否委派。小范围执行、协议与状态变更、正确性审查、范围审查分别对应 bounded-worker、protocol-worker、correctness-reviewer、scope-reviewer 的职责。它们不是 Antigravity 预置角色。审查不写入，需强制只读时必须核实宿主权限。没有独立执行者时不声称独立复核。
- Cursor 的 Task、云端环境、定时器、浏览器、PR 与归档操作只使用本会话实际提供并获准使用的对应能力。单次检查不创建持续任务。不要写入 Cursor 或 Codex 的配置、借用其他宿主的账号或绕过仓库门禁。
- 按项目约定隔离工作区，围绕真实结果核对变更和恢复路径。区分本地检查、CI、实机验收和发布。手写代码由实现者按 [no-comments](../../skills/no-comments/SKILL.md) 检查一次。
