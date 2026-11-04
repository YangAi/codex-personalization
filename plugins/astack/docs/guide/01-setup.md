# 设置 pstack <a id="set-up-pstack"></a>

本页将带你安装插件、选择 pstack 使用的模型，并运行第一个任务。设置只需一个命令和一段简短对话。

## 安装插件 <a id="install-the-plugin"></a>

在 Cursor 聊天中运行：

```text
/add-plugin pstack
```

Cursor 会确认插件已安装。

在 Claude Code 中，运行 `/plugin marketplace add cursor/plugins`，然后运行 `/plugin install pstack@cursor-plugins`。Claude Code 会为插件命令加前缀，因此本指南中的每个命令在那里都要加上 `pstack:`，例如 `/pstack:setup-pstack`；它将模型规则写入 `~/.claude/rules/pstack-models.md`。[Claude Code 适配器](../harness/claude-code.md) 介绍其他差异。

## 选择模型 <a id="pick-your-models"></a>

运行：

```text
/setup-pstack
```

[`/setup-pstack`](../../skills/setup-pstack/SKILL.md) 会检测你有权使用的模型，询问推理预算，展示各角色（代码执行者、判断角色、审核面板），再询问你的选择。回答这些问题。它会写入 `~/.cursor/rules/pstack-models.mdc`，这是一条所有 pstack 技能都会读取的小规则。

默认使用 `xhigh` 推理，与 `large` 预算一致。`unlimited` 会将每个模型提高到其最高档位，最高为 `max`。Opus 提升到 `max`。Grok 最高为 `xhigh`，因此维持该档位。`medium` 和 `small` 会降低推理档位，减少 token 消耗。

只覆盖你关心的选择。规则中没有对应行的角色保留技能默认值。要恢复默认值，删除该角色的行。重新运行 `/setup-pstack` 时，会保留所有模型与默认值不同的角色。默认值发生变化后，变化前写入的规则仍会固定旧默认值；因此，删除这些角色行或整个文件，再次运行 `/setup-pstack`。

你可能想知道使用 Auto 时会怎样。将角色设为 `inherit-parent` 或 `auto`，pstack 就会省略子 Agent 的 `model` 字段，让它继承父聊天模型。这两个值含义相同，都不是模型 slug。面板角色的值是列表，每个列表项运行一个子 Agent，因此列表长度决定面板规模。设置还会配置 `swarm workers`，它是每个 `/swarm` worker 的默认模型，除非某次竞赛为每个分支单独指定模型。

## 接受验证技能提议，也可以拒绝 <a id="accept-the-verification-offers-or-dont"></a>

设置结束时，`/setup-pstack` 会检查项目中是否有证明应用行为的方法，可能是 `verify-*` 技能，也可能是已有测试工具。两者都没有时，它会提议一次，通过 [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md) 生成一个。

同意后，它会写入 `.cursor/skills/verify-<app>/`，这是一个项目本地技能，教 Agent 像用户一样操作应用。交付前，它会实际证明一次技能可用。拒绝则继续设置。你随时可以自行运行 `/create-verification-skill`。[验证与交付](./06-verify-and-ship.md#create-a-project-verification-skill) 有详细介绍。

如果你刚开始使用 pstack，建议接受。能检查自己工作的 Agent 会持续推进，直到检查通过。不能检查的 Agent 则会把每个结果交回给你，等你手工检查。本指南所有内容中，验证技能带来的收益最大。

随后，除非项目已有形式化验证技能，设置会提议一次通过 [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) 生成一个。测试检查的是有人想到编写的案例。形式化验证技能会在声明范围内的每种情况下，检查代码的一项关键性质，例如“一个任务绝不会同时运行两次”。代码涉及并发、重试、状态机或解析器，且 bug 代价高、测试很少触及出错情况时，接受提议。否则拒绝，以后情况变化时再运行。[验证与交付](./06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill) 有相关介绍。

设置完成后，新建聊天。模型规则应用于新会话。

## 控制成本 <a id="keep-the-cost-in-check"></a>

pstack 会在子 Agent 和审核面板上消耗额外 token。这是严谨处理的成本。要减少开销：

- 重新运行 `/setup-pstack`，选择较小推理预算或更便宜的模型。主聊天使用强模型，代码角色使用更便宜、更快的模型，是一种不错的分配。
- 将角色设为 `auto` 或 `inherit-parent`，使其使用聊天本身的模型运行。
- 缩短面板列表。每个列表项运行一个子 Agent。
- 将 `/poteto-mode` 留给需要严谨处理的工作。小而明显的编辑不需要它。

## 运行第一个任务 <a id="run-your-first-task"></a>

选择一个真实但较小的任务，像向同事描述那样说明它：

```text
/poteto-mode 为这个命令添加 --json 标志。文本输出必须保持逐字节一致。两者都要验证。
```

观察待办列表。最先出现的项目是所匹配 playbook 的步骤；对于这条提示词，是 Feature playbook。如果 `/poteto-mode` 跳过一步，该步骤仍会留在列表中，标为 `skip: <reason>`，让你看到它选择了不做什么。

之后可以输入普通的后续指令。要让 `/poteto-mode` 在整个聊天中持续启用，从 `/` 菜单选择它时使用 Option+Enter（Mac）或 Alt+Enter（Windows），而不是 Enter。这会将其设为 [Custom Mode](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode)，它会在每一轮留在上下文中，直到你退出。Custom Modes 可用于 Agents Window 和 CLI。普通 Enter 只将技能附加到一条消息，随着聊天继续，它的影响会逐渐减弱。

下一页：[通过 `/poteto-mode` 路由工作](./02-poteto-mode.md)。
