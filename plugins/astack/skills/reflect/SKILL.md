---
name: reflect
description: 针对当前对话记录派发三个并行审阅 Subagent，提取经验，并将每项映射到已有技能的具体修改。用户说 reflect 时使用。
disable-model-invocation: true
---

# Reflect

在 Codex 中，执行前先读取[Codex 宿主说明](../../docs/harness/codex.md)，按其中的工具、模型、权限和路径映射执行本技能。

从当前对话挖掘持久经验，再将其转为技能修改。

用户说‘reflect’或‘/reflect’时调用。对话无关紧要、偏题，或已经被父 Agent 正确遵循的现有技能覆盖时，跳过。一次性情况不是经验。

## 1. 定位当前对话记录

并行派发前，在系统提示词指定的 `agent-transcripts/` 目录中找到本次对话。不要跨 `~/.cursor/projects/*/` 搜索，那会跨越工作区边界并读取无关项目的私密聊天。

```bash
ls -t <agent-transcripts>/*.jsonl <agent-transcripts>/*/*.jsonl <agent-transcripts>/*/subagents/*.jsonl 2>/dev/null | head -10
```

这覆盖旧版平铺（`<id>.jsonl`）、当前嵌套（`<id>/<id>.jsonl`）和 Subagent（`<parent>/subagents/<child>.jsonl`）布局。读取每个候选的第一行 JSONL，选择 `message.content[0].text` 包含本对话开头用户提示词的文件。如果都不匹配，改传精简会话摘要。

## 2. 并行派发三个审阅者

同一消息，三个 `Task` 调用，`subagent_type: generalPurpose`，使用 Agent 模式（`readonly: false`）。审阅者需要 MCP 访问权限，查找记录引用的工单、聊天讨论串和可观测性 trace；只读模式会移除 MCP。

每个审阅者和综合者都指定 `pstack-models.mdc` 规则中的角色行及默认值。将 `model` 设为该行的值；规则或行不存在时用默认值。不设置 `model` 的情况是值为 `auto` 或 `inherit-parent`。Task 工具拒绝标识时，使用默认值并说明；默认值也被拒绝时，从错误信息中选择同系列最接近的有效标识。按照 **poteto-mode** 技能的 Subagents 一节，为每个 Subagent 选择适合任务的推理等级以及快速或标准速度。

| 视角 | 角色行 | 默认 `model` | 提示词模板 |
|---|---|---|---|
| 判断 | `reflect judgment, divergent, synthesizer` | `claude-opus-5-5-xhigh` | `references/judgment-reviewer.md` |
| 工具 | `reflect tooling` | `grok-4.7-xhigh-fast` | `references/tooling-reviewer.md` |
| 发散 | `reflect judgment, divergent, synthesizer` | `claude-opus-5-5-xhigh` | `references/divergent-reviewer.md` |

原样传递每份模板，只在标记处替换对话路径或摘要。审阅者在 `Task` 响应正文中返回发现。

## 3. 综合

一个 `Task` 调用，`subagent_type: generalPurpose`，`model` 取自 `reflect judgment, divergent, synthesizer` 行（默认 `claude-opus-5-5-xhigh`），使用 Agent 模式（`readonly: false`）。它通过 MCP 抽查引用，而只读模式会移除 MCP。原样传入 `references/synthesizer.md`，在标记处内联各审阅者完整输出。它返回 Accepted / Rejected / Backlog 列表。

## 4. 检查结构化执行机制

如果 lint 规则、脚本、元数据标志或运行时检查能更可靠地执行某个 Accepted 项，将其移到 Backlog。参见 **encode-lessons-in-structure** 原则技能。

## 5. 应用

展示综合者完整的 Accepted / Rejected / Backlog 输出，等待明确批准后才能应用任何 Accepted 修改。用户选择子集，并可调整归属。技能修改影响组织未来每个 Agent，不要自动应用。

无需等待，将每个 Backlog 项提交到团队 devex 或待办跟踪器。只有 Accepted 列表等待批准。

绝不编辑 `plugins/cache/` 中的技能。批准前展示目标位置：`.cursor/skills/<skill>/` 或 `~/.cursor/skills/<skill>/`。批准后，将技能文件夹复制到那里并编辑副本。绝不打开 PR 或推送。

严格遵循每个已批准条目的 Routing：

- 简单的已有技能修改（一行列表、收紧一句话、修正过时事实）：父 Agent 直接处理。
- 实质性的已有技能修改（新章节、新模式表、超过约 10 行）：交给 Cursor 内置 `create-skill`，运行其起草 / 测试 / 迭代循环。
- `tune description: <skill path>`（技能存在，却没有在应触发时触发）：交给 `create-skill`，运行其 description 优化循环。
- `new skill via create-skill: <kebab-name>`：交给 `create-skill` 创建，不临时自创结构。

环境提供 SKILL.md 验证器时，在宣布完成前对每个改过的技能运行。

## 6. 向用户总结

简短列表，不加开场白：

- 已应用修改：`<skill path>`。每项一行说明变化。
- 已创建新技能：`<skill path>`。每项一行，应该少见。
- 已提交到 devex 跟踪器的 Backlog：`<issue title>`（`<tags>`）。每项一行。
- 已舍弃：每个拒绝发现一行，加上综合者给出的理由。
