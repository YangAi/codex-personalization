# pstack 指南 <a id="the-pstack-guide"></a>

当你不再细管 Agent 的每一步时，pstack 效果最好。你描述想要什么，以及怎样判断完成。`/poteto-mode` 选择 playbook，按步骤需要运行其他技能，并向你展示证据。本指南用贴近实际的提示词教你形成这种习惯。

你将学到：

1. [设置 pstack](./01-setup.md)。安装插件并选择模型。
2. [通过 `/poteto-mode` 路由工作](./02-poteto-mode.md)。给出目标，看它选择 playbook。
3. [理解代码](./03-understand.md)。先做只读调查，再在改动任何内容前使用 `/how`、`/why`、`/teach` 和 `/recall`。
4. [设计改动](./04-design.md)。在代码将结构固定下来之前，使用 `/architect`、`/arena`、`/swarm`、`/interrogate`、原型和计划。
5. [实现并整理改动](./05-build-and-clean.md)。实现类 playbook、`/tdd`、`/unslop` 和 `/no-comments`。
6. [验证与交付](./06-verify-and-ship.md)。在真实应用上证明行为，对测试很少触及的情况做形式化验证，用 `/benchmark-checklist` 审查数字，再创建范围集中的 PR 并推进到合并。
7. [在你睡觉时运行工作](./07-overnight.md)。先建立信任，再使用循环；约定通宵工作条件，留下可审计的决策日志，并用 Projects 和自动化扩展到单个 Agent 之外。
8. [用原则名称引导](./08-principles.md)。在任务中途调整 Agent 方向的 24 个名称。
9. [使其适合自己](./09-make-it-yours.md)。个人模式、处理重复错误的 `/correct`，以及如何测试技能改动。
10. [实用做法与陷阱](./10-recipes-and-pitfalls.md)。可复用的提示词和应避开的错误。

第一次按顺序阅读。之后，每一页都可以独立使用。

遇到困难或不确定哪个技能适合时，输入 [`/poteto-help`](../../skills/poteto-help/SKILL.md) 并附上问题：

```text
/poteto-help 我应该用哪个技能审核这个分支？
```

它会回答问题，给你一条可发送的提示词，并链接到答案来源的技能或指南页面。它不会开始工作，因为运行 pstack 会实际消耗 token；准备好之后，再由你发送提示词。只有你输入它时，它才会运行。

## 如果只记住一件事 <a id="if-you-only-remember-one-thing"></a>

用自己的话，给 Agent 一个目标和一种检查方式：

```text
/poteto-mode 导出执行到一半发生重试时，会写入重复行。先复现，再修复和验证。
```

不需要指定 playbook 或罗列技能。“先复现”和一个可检查的结果，就是 `/poteto-mode` 所需的全部路由信号。它会匹配 Bug fix playbook，将步骤复制到待办列表，并在每一步开始时调用适合的技能。

下一页：[设置 pstack](./01-setup.md)。
