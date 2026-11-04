# astack

以中文组织工程任务入口，沿用 pstack 的 23 条流程分类，并保留独立的 `figure-it-out` 技能，处理需要专门设计执行流程的任务。

## 当前交付范围

这是入口源码草稿，尚未安装或启用，也不是已完成的可安装插件。当前包含：

- [主入口](skills/astack/SKILL.md)：识别意图、承接上下文、选择流程和返回原任务。
- [23 条路由说明](skills/astack/references/routes.md)：触发条件、进入信息、切换与结束条件；13 保留原版四种模式。
- [专用流程设计](skills/figure-it-out/SKILL.md)：在现成流程不足时，先设计可验证的执行方案，再在已确认范围内推进。

后续再补各流程的具体执行步骤、现有技能映射、插件清单和安装验证。PR 监听、station 交互、自动化以及 setup 尚未接入。当前文件不提供这些能力，也不授权启动这些操作。

## 与 pstack 的关系

来源核对日期：2026-11-03。参考的是当日读取的上游 `main`，尚未固定到提交，不宣称持续与上游同步。

- [poteto-mode 主入口与分类](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md)
- [Babysit 原版流程](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/babysit.md)
- [figure-it-out 原版技能](https://github.com/cursor/plugins/blob/main/pstack/skills/figure-it-out/SKILL.md)

23 个英文标识与原版对应；中文名称用于阅读和交互。这不是原版所有行为的等价翻译：保留既有授权、方案确认和项目约束，不搬入 Cursor 专用运行机制、模型配置或强制多 Agent 调用。未搬入的执行链路不能被视为已具备。

13 当前采用原版“推进到可合并”的职责及 `check`、`threads-only`、`background`、`drive` 四种模式；暂不替换为定制审核链路。`figure-it-out` 是独立技能，不是第 24 条流程。`setup` 属于以后单独实现的初始化入口。

上游代码及文档采用 MIT 许可证，相关版权与许可文本保留在 [LICENSE.pstack](LICENSE.pstack)。
