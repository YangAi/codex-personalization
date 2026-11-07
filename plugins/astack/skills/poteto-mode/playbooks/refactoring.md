### Refactoring

**你负责契约。结构改变，行为不变。** 它不同于新增行为的 Feature，也不同于纠正行为的 Bug fix。

如果清理暴露了缺失的功能或真实 Bug，将其拆出去，先针对固定的契约交付结构改动。允许重新设计，但必须明确命名，并路由到 Feature。大型或跨模块的结构工作属于 **figure-it-out** 技能。本流程处理聚焦到中等规模的改动。

1. 先固定行为契约。对受影响子系统使用 **how** 技能，理解契约，然后在任何结构调整之前，编写刻画现有行为的测试、Snapshot 或等价验证框架。如果该区域没有覆盖，在触碰结构前先建立固定行为的检查。类型检查和 Lint 不算这样的检查。
2. 根据 **principle-model-the-domain** 指出代码缺少的结构。如果形态已经清楚且局限在本地，就保留平实的代码。重塑结构必须减少分支或非法状态，而不是增加间接层。
3. 明确目标形态。说明如果今天从头构建，模块布局、类型和调用图应当是什么样，见 **principle-foundational-thinking**、**principle-redesign-from-first-principles**。目标涉及高风险关键设计时，按 **architect** 的[触发范围](../../architect/SKILL.md#risk-trigger)在调整前进行并行设计探索。简单重命名、提取或沿用既定结构的改动，不因跨函数而触发。
4. 先减后加。在引入新形态前，删除死代码，合并只有一个调用者的封装，按 [Boundary Discipline](../../principle-boundary-discipline/SKILL.md) 核实同一约束已有保证且到使用处仍成立后，去掉重复校验，移除孤立引用，见 **principle-subtract-before-you-add**。只交付能够达到目标形态的最小改动，见 **principle-laziness-protocol**。“可能有帮助”的推测性清理要回退。
5. 以保持行为的小步骤推进，每一步都让固定行为的检查持续通过。已查清内部 API 的调用者并验证可随本次改动一起切换时，直接迁移调用者并删除旧 API。对外接口或涉及门店多版本兼容时，先说明受影响的调用者和版本、可能失效的行为、迁移顺序及删除条件，由用户确认后再实施。调用范围尚未查清时，保留旧接口并继续调查。见 [Migrate Callers Then Delete Legacy APIs](../../principle-migrate-callers-then-delete-legacy-apis/SKILL.md)。对每次重命名都对照实际文件抽查。重命名会悄悄漏掉字符串、文字说明和反向引用中的用法。将机械修改委派给 Subagent，使用为 refactoring 配置的模型，默认 `grok-4.7-xhigh-fast`，并给出具体范围，包括文件路径、被移动的名称、必须保持的行为。按 Subagent 一节，为每个 Subagent 选择适合任务的推理档位以及快速或标准速度。
6. 在真实产物上证明行为未变，而不是只说“能编译”，见 **principle-prove-it-works**。较大的结构重塑需要等价检查：用脚本比较新旧输出，将记录的基线在新代码上回放，或通过相关控制技能在匹配的界面或运行载体上进行冒烟运行。
7. 确认改动值得保留。成功标准是降低阅读负担，见 **principle-minimize-reader-load**。如果 Diff 没有在任何地方降低阅读负担，就回退。
8. Rebase 为小而有序的 Commit。先一个删减 Commit，再进行结构重塑，然后才是后续清理。按 **sequence-verifiable-units** 原则技能组织它们，让每个保持行为的片段持续通过检查，再进入下一个。运行 **Opening a PR**。

**回复：** 改变了什么结构、依据什么检查固定行为、等价性证据、阅读负担的变化、交付了什么以及回退了什么。不新增行为。
