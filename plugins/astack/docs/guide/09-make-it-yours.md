# 使其适合自己 <a id="make-it-yours"></a>

poteto-mode 是一个人的工作风格。其底层的 playbook、路由和模型角色，同样可以配合你的风格。本页介绍生成个人模式、捕捉会话经验、改造仓库以防 Agent 重复错误、编写聚焦的技能，以及在信任技能改动前测试它。

起步比想象中更小一些。第一天不需要很多技能，甚至不需要整个插件。平实地提要求，观察 Agent 在哪里失败，同样的失败出现两次后，再添加技能或检查。

## 用 `/automate-me` 生成个人模式 <a id="generate-your-own-mode-with-automate-me"></a>

```text
/automate-me
```

不需要描述自己的风格，因为 [`/automate-me`](../../skills/automate-me/SKILL.md) 会从历史中读出来。它挖掘当前工作区的近期对话记录，寻找你在回复、委派、验证、代码、文字和流程上的重复偏好，再问哪些模式确实代表你。它起草 `.cursor/skills/<your-name>-mode/SKILL.md`，使用 Cursor 内置 `create-skill` 流程，用 [`/unslop`](../../skills/unslop/SKILL.md) 整理草稿，再从 worktree 创建 PR，让你像审核任何其他改动一样审核它。

习惯变化时，再运行一次：

```text
/automate-me 用上次编辑以来的全部新信息，更新我的 mode 技能
```

更新模式只挖掘技能上次改动以来的历史。保留你没有否定的规则，根据新证据修订已有规则，只为新模式添加章节。

## 用 `/reflect` 捕捉会话经验 <a id="capture-a-sessions-lessons-with-reflect"></a>

刚完成一个让你有所收获的任务后，运行：

```text
/reflect 这次花的时间太长了。记录我们学到的内容，避免下次重蹈覆辙。
```

[`/reflect`](../../skills/reflect/SKILL.md) 将对话记录交给三个并行审核者，再由综合者将建议分为 `Accepted`、`Rejected` 和 `Backlog`，等待你批准后才修改技能。只有会改变未来决策的建议，才批准。一次特殊会话只是个例，不是规则。

## 用 `/correct` 修正环境 <a id="fix-the-environment-with-correct"></a>

你一再纠正 Agent 的同类错误时，修复应该落在仓库里，而不是下一条提示词中。按约束的可靠程度排序：

1. 通过架构或更好的数据结构，让错误不可能发生。
2. 用类型阻止错误，或使用错误消息会指出修复方式的 lint、CI 检查。
3. 用测试捕获它。
4. 将其写成文档或 Agent 规则。Agent 跳过规则时不会有任何检查失败，因此排在最后。

人工审核不在清单中。审核者必须在每个 PR 中捕捉同样错误，正是这里要解决的问题。[`/correct`](../../skills/correct/SKILL.md) 会执行这项工作：

```text
/correct Agent 不断直接调用数据库客户端，而不是通过 repository 层
```

它阅读近期 commit、回退、审核评论，以及解释变通做法的注释，再将错误归类。同类错误发生两次才算一个类别。它在最高可行层次修复最常见类别，每类一个 commit，并证明每项新检查都会在真实历史错误上失败。它还在 Agent 指令文件中维护规则与执行机制的对应表，让没有机制执行的规则显现为重复问题。回复列出每类错误及证据、选择的层次，以及更高层次为何不可行。

不带参数运行时，它会自行从历史中寻找类别。`/reflect` 和 `/correct` 各有分工：`/reflect` 从一次会话改进技能，`/correct` 改变仓库，使某类错误无法再现。修复涉及新边界时，配合 `/architect`。[并行运行多个项目](./07-overnight.md#run-many-projects-in-parallel) 提供了一条将两者用于整个仓库的提示词。

## 编写聚焦的技能 <a id="author-a-focused-skill"></a>

已经知道要记录哪条工作流时：

```text
/poteto-mode 为这个仓库编写一个验证数据库迁移的技能
```

编写技能会匹配 [Authoring or modifying a skill playbook](../../skills/poteto-mode/playbooks/authoring-a-skill.md)，它路由到 Cursor 内置 `create-skill`，验证 frontmatter 和链接，再通过 Opening a PR playbook 交付。面向 Agent 的文字要求比面向人的更高，因为一句没有帮助的话会变成未来某个 Agent 遵循的指令。让 playbook 负责维持这个标准，不要徒手写 `SKILL.md`。

两种特殊情况有专用生成器。需要驱动应用并证明行为的是验证技能，应使用 [`/create-verification-skill`](../../skills/create-verification-skill/SKILL.md) 和 [`/maintain-verification-skill`](../../skills/maintain-verification-skill/SKILL.md)。用模型检查器、证明或其他验证器检查代码性质的是形式化验证技能，应使用 [`/create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) 和 [`/maintain-formal-verification-skill`](../../skills/maintain-formal-verification-skill/SKILL.md)。[验证与交付](./06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill) 介绍了这两类。

## 用 `/technical-writing` 按标准写文档 <a id="write-docs-to-a-standard-with-technical-writing"></a>

你交付的文字不只有技能。对于文档、RFC、README、PR 描述和 commit 消息：

```text
/technical-writing 审核 readme 改动
```

[`/technical-writing`](../../skills/technical-writing/SKILL.md) 应用分层标准，目标是让疲惫的工程师第一次阅读就能理解。先选择文档模式（教程、操作指南、参考资料或解释），再逐句处理：谁做什么，每句一个想法，不留下两种解释。用它审核你或 Agent 刚写的内容，或在要求文档时提前点名。

## 对技能改动做盲测 <a id="test-a-skill-change-blind"></a>

技能编辑会影响所有未来会话，因此应把它当实验测试。采用别人的技能也是如此。保留之前，先检查它是否让 Agent 在你的工作上表现更好。

```text
/poteto-mode 对这个技能改动运行 eval playbook。两个变体使用相同任务，候选者保持不知情。
```

技能反复未达到预期，而你知道它应该做什么时，在同一个任务中修改并测试：

```text
/poteto-mode 更新审核技能，让它能指出缺失的 migration，并评估这次改动。
```

提前要求 eval，可以让修改保持诚实。只根据一次糟糕会话写出的修复，容易过拟合该会话；经过多次修改，技能会逐渐偏离。eval 在交付前捕获这种漂移。

[Eval playbook](../../skills/poteto-mode/playbooks/eval.md) 围绕一种失败模式构建：观察者效应。知道自己正在被评估的 Agent，行为会不同。因此，候选 Agent 在清理过的目录里收到看起来正常的任务，不会看到“eval”或“candidate”，也不知道彼此存在。一个评判者按中性标签为所有输出评分；是否遵循调用链，根据各候选实际读取了哪些文件判断，而不是根据它们自己的声称。

接受判定前，自己阅读每份输出。如果你不同意评判者，先怀疑评分标准，再怀疑自己的判断。

## 用 `/make-bot-ui` 构建 Bot UI <a id="build-a-bot-ui-with-make-bot-ui"></a>

有一个面向 Grok Bot 用户的场景技能。[`/make-bot-ui`](../../skills/make-bot-ui/SKILL.md) 构建小页面，按钮通过 webhook routine 唤醒 bot。例如，你可以滑动浏览审核队列，每次滑动都让 bot 处理对应项目。本机服务器持有 webhook 的 sender key，因此密钥不会进入浏览器或聊天。该技能也涵盖通过 Tailscale 开放页面。

**陷阱：**不要因为技能表现不对，就在任务中途修改它。在独立 PR 中修复技能，同时继续推进任务。与功能工作纠缠在一起交付的技能修改，审核时难以看清，也无法评估。

下一页：[实用做法与陷阱](./10-recipes-and-pitfalls.md)。
