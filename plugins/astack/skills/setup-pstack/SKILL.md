---
name: setup-pstack
description: 检查 pstack 角色模型与预算。在 Codex 中核对当前角色和可用能力；在 Cursor 中检测模型并配置规则。用于 /setup-pstack 或用户要求检查、配置 pstack 模型时。
disable-model-invocation: true
---

# Setup pstack

在 Codex 中，执行[Codex 宿主说明的设置步骤](../../docs/harness/codex.md#入口与设置)，报告结果后结束。以下步骤用于 Cursor。

写入 `~/.cursor/rules/pstack-models.mdc`，这是一条始终应用的规则，用于设置 pstack 各角色的模型。

## 步骤

### 1. 检测可用模型

枚举本次会话中可传给 `Task` 子 Agent 的模型 slug。这是可靠的信息来源。如果 Cursor 还提供可列出用户有权使用的模型的 models API 或 CLI，则优先使用它，以获得完整列表。如果无法检测到任何模型，请用户粘贴他们有权使用的 slug。绝不写入未经确认可用的真实 slug。别名 `inherit-parent` 和 `auto` 始终有效，即使它们不是检测到的 slug。

### 2. 加载当前状态

默认的角色与模型映射就是下方步骤 5 展示的规则格式。如果 `~/.cursor/rules/pstack-models.mdc` 已存在，读取它，并将其中的 `# budget` 行和角色值视为当前选择。否则，从这些默认值开始。如果某行的角色不在步骤 5 中，例如 `how critics`，则它属于已退役的角色。删除该行。

### 3. 选择预算、建立映射并确认

**(a) 询问预算。** 优先使用 AskQuestion，而不是自由文本。提供以下四个选项，标签必须完全一致；如果规则中记录了当前预算，也要说明。没有规则时，说明 `large` 与技能默认值一致。

- `unlimited — max reasoning`
- `large — xhigh reasoning`
- `medium — high reasoning`
- `small — medium reasoning`

**(b) 应用预算。** 从技能默认值建立工作表；再次运行时，保留之前通过模型家族、列表或别名（`inherit-parent`、`auto`）修改过的角色。`unlimited`、`large`、`medium` 和 `small` 会将每个真实 slug 的 effort 部分（包括面板列表项）分别设为 `max`、`xhigh`、`high` 或 `medium`。effort 是最后一个组成部分；如果末尾是 `fast`，则是它前面的部分，其档位为 `max` > `xhigh` > `high` > `medium` > `low`。如果结果不是检测到的 slug，则从同一家族已检测到的 slug 中，选择不高于目标档位的最高 effort；如果没有，则标记该角色需要选择。`inherit-parent` 和 `auto` 不变。因此，`unlimited` 会把 `claude-opus-5-5-xhigh` 改为 `claude-opus-5-5-max`。Grok slug 的最高档位是 `xhigh`，所以在 `unlimited` 下，回退选择会将 Grok 设为 `xhigh`，并保持 `grok-4.7-xhigh-fast` 不变。`large` 保留这两个默认值。`small` 会将它们改为 `claude-opus-5-5-medium` 和 `grok-4.7-medium-fast`。

**(c) 展示角色并确认。** 展示每个角色及其模型，将不在检测集合中的真实 slug 标记为需要选择。同时列出步骤 2 删除的每一行。询问是原样接受，还是修改特定角色；提供检测到的模型以及 `inherit-parent` 和 `auto` 作为选项（这两个别名都表示：该角色使用父聊天的模型运行，使用 Auto 的用户可借此继续使用 Auto）。优先使用 AskQuestion，而不是自由文本。对于面板角色（arena runners、architect runners、interrogate reviewers），值是一个列表，每个列表项运行一个子 Agent，包括别名项，因此列表长度决定数量。`arena cross-judge pool` 也是列表，但 Arena 只运行一个评判者。它按列表顺序，仅尝试与父模型不同家族的值，所以应按偏好排序。值为 `inherit-parent` 或 `auto` 时，永远不会担任评判者。`swarm workers` 是所有 worker 的默认模型，除非竞赛或对比为每个分支指定了其他模型。

### 4. 验证

写入的每个真实 slug 都必须在检测集合中。`inherit-parent` 和 `auto` 始终通过。如果所选真实 slug 不可用，停止并再次询问。

### 5. 写入规则

写入 `~/.cursor/rules/pstack-models.mdc`，设置 `alwaysApply: true`，用一条 `# budget` 行记录所选标签及目标 effort，并为每个角色写一行，使用与 poteto-mode 相同的标签。覆盖整个文件，使重复运行保持幂等。格式如下：

```
---
description: pstack 各角色的模型选择（覆盖技能默认值）
alwaysApply: true
---
# pstack 模型配置。每个角色一行。删除某行即可回到该技能的默认值。
# 值为 `inherit-parent` 或 `auto`：该角色使用父聊天模型运行（省略 Task `model`）。面板列表中的别名项仍计入其并行数量。
# budget: large (xhigh)
feature, refactoring: grok-4.7-xhigh-fast
bug-fix: grok-4.7-xhigh-fast
perf-issue: grok-4.7-xhigh-fast
hillclimb: grok-4.7-xhigh-fast
judgment and prose: claude-opus-5-5-xhigh
hardest tasks: claude-opus-5-5-xhigh
how explorer: grok-4.7-xhigh-fast
how explainer: claude-opus-5-5-xhigh
why investigators: grok-4.7-xhigh-fast
why synthesizer: claude-opus-5-5-xhigh
reflect tooling: grok-4.7-xhigh-fast
reflect judgment, divergent, synthesizer: claude-opus-5-5-xhigh
arena runners: claude-opus-5-5-xhigh, grok-4.7-xhigh-fast
arena cross-judge pool: claude-opus-5-5-xhigh, grok-4.7-xhigh-fast
swarm workers: grok-4.7-xhigh-fast
architect runners: claude-opus-5-5-xhigh, grok-4.7-xhigh-fast
interrogate reviewers: claude-opus-5-5-xhigh, grok-4.7-xhigh-fast
```

### 6. 确认

告诉用户规则已经写入，将应用于新会话。再次运行此技能可更新规则。

### 7. 提议创建验证技能（可选）

检查项目是否已有驱动真实应用以获取证据的方式（`verify-*` 技能，或现有测试工具）。如果没有，提议一次：“需要一个项目本地的验证技能吗？这样 Agent 就能像用户一样操作应用，并证明改动有效。我可以用 /create-verification-skill 生成一个。”用户同意时，调用 `/create-verification-skill`（无论 pstack 安装在工作区、用户目录还是插件中，都应解析到它）。用户拒绝时，继续，不再劝说。

### 8. 提议创建形式化验证技能（可选）

检查项目是否已有形式化验证技能（针对代码运行模型检查器、证明或其他验证器的项目技能）。如果没有，提议一次：“需要一个形式化验证技能吗？这样 Agent 就能证明代码的某个关键性质在范围内的所有情况中都成立，而不仅是测试覆盖到的情况。我可以用 /create-formal-verification-skill 生成一个。”用户同意时，调用 `/create-formal-verification-skill`（无论 pstack 安装在工作区、用户目录还是插件中，都应解析到它）。用户拒绝时，继续，不再劝说。
