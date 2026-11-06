# 用原则名称引导 <a id="steer-with-principle-names"></a>

pstack 将 24 条原则作为独立技能提供。`/poteto-mode` 在每个多步骤任务开始时读取索引，应用任务触发的原则，并在回复中点名每项已应用原则及其改变的决定。

你不必调用原则，而是用名称引导。每个名称都指向 Agent 已经读过的一条完整规则，因此一个短语就能比一段指令更精确地调整工作方向。

## 实际引导 <a id="steering-in-practice"></a>

假设 Agent 正准备在已有三个适配器之外，再外挂一个：

```text
使用 subtract before you add。先删除过时适配器，再设计剩下的部分。
```

假设它仅因构建通过就声称成功：

```text
应用 prove it works。运行真实导入流程，给我看写入的记录。
```

假设两个并行尝试正准备写入同一分支：

```text
separate before serializing shared state。为每次尝试提供独立 worktree，不要用锁。
```

每句话之所以有效，是因为背后的规则具体。Agent 仍须在回复中说明规则改变了哪个决定。只引用原则却没有相应决定，意味着它只是点了名，没有应用。

## 24 条原则简述 <a id="the-24-briefly"></a>

核心原则决定构建多少，以及何时重新考虑设计：

- [Laziness Protocol](../../skills/principle-laziness-protocol/SKILL.md) 优先删除，并采用能解决问题的最小改动。
- [Foundational Thinking](../../skills/principle-foundational-thinking/SKILL.md) 在写逻辑前选择核心数据结构。
- [Redesign from First Principles](../../skills/principle-redesign-from-first-principles/SKILL.md) 融入新需求时，仿佛它从第一天就已存在。
- [Attack the Premise](../../skills/principle-attack-the-premise/SKILL.md) 写出两次或更多失败修复共有的前提，并在下一次修复前直接检验它。
- [Subtract Before You Add](../../skills/principle-subtract-before-you-add/SKILL.md) 在继续构建之前先移除冗余。
- [Minimize Reader Load](../../skills/principle-minimize-reader-load/SKILL.md) 减少读者必须记在脑中的层次和隐藏状态。
- [Outcome-Oriented Execution](../../skills/principle-outcome-oriented-execution/SKILL.md) 让重写收敛到目标设计，而不保留本应丢弃的兼容状态。
- [Experience First](../../skills/principle-experience-first/SKILL.md) 优先用户得到的结果，而不是实现便利。
- [Exhaust the Design Space](../../skills/principle-exhaust-the-design-space/SKILL.md) 没有先例时，制作两三个相互竞争的原型。
- [Build the Lever](../../skills/principle-build-the-lever/SKILL.md) 优先复用能完成工作或证明结果的工具，留下审核者可以复核的证据。Agent 不断手工做同一件事时，让它写出自己希望拥有的工具或技能。如果脚本每次都能以相同方式完成某一步，就用脚本，把 Agent 留给需要判断的地方。

架构原则决定状态、验证和兼容逻辑放在哪里：

- [Model the Domain](../../skills/principle-model-the-domain/SKILL.md) 将重复规则编码到一个结构中，而不是散落的条件判断。
- [Boundary Discipline](../../skills/principle-boundary-discipline/SKILL.md) 要求先明确每条约束由谁保证，到使用处仍有效时直接复用。
- [Type System Discipline](../../skills/principle-type-system-discipline/SKILL.md) 让非法状态无法表达。
- [Make Operations Idempotent](../../skills/principle-make-operations-idempotent/SKILL.md) 让重试收敛到相同最终状态。
- [Migrate Callers Then Delete Legacy APIs](../../skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) 在调用者可同批切换的内部重构中迁移并删除旧 API。对外接口或涉及门店多版本兼容时，先评估影响并由用户确认。
- [Separate Before Serializing Shared State](../../skills/principle-separate-before-serializing-shared-state/SKILL.md) 在增加协调之前先消除共享。

验证原则定义什么才算证据：

- [Prove It Works](../../skills/principle-prove-it-works/SKILL.md) 验证真实产物，而不是替代指标。
- [Fix Root Causes](../../skills/principle-fix-root-causes/SKILL.md) 修改代码前先复现并追踪到原因。
- [Sequence Work into Verifiable Units](../../skills/principle-sequence-verifiable-units/SKILL.md) 每个小单元都以检查结束，再开始下一个。
- [Test Behavior, Not Implementation](../../skills/principle-test-behavior-not-implementation/SKILL.md) 断言代码使用者能观察到的行为，使测试在行为损坏时失败，在内部实现改变后仍然有效。
- [Explain the Number](../../skills/principle-explain-the-number/SKILL.md) 在任何人信任或报告测量数字之前，指出限制它的因素，并排除实际测到其他东西的可能。[`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md) 将其转成七个需要根据真实运行回答的问题。

委派原则让并行工作保持合理：

- [Guard the Context Window](../../skills/principle-guard-the-context-window/SKILL.md) 将批量阅读交给子 Agent，将发现留在主聊天。
- [Never Block on the Human](../../skills/principle-never-block-on-the-human/SKILL.md) 推进可逆工作，再展示结果。

还有一条元原则：

- [Encode Lessons in Structure](../../skills/principle-encode-lessons-in-structure/SKILL.md) 将你重复两次的建议转成 lint、检查或脚本。[`/correct`](../../skills/correct/SKILL.md) 将其应用到整个仓库，见[使其适合自己](./09-make-it-yours.md#fix-the-environment-with-correct)。

不必背下清单。现在浏览一遍，等发现 Agent 做了某件事、而这里某个名称本可阻止它时，再回来查。这样，这套词汇就会留下来。

下一页：[使其适合自己](./09-make-it-yours.md)。
