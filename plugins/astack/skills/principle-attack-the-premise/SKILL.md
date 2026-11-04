---
name: principle-attack-the-premise
description: "两个或更多基于同一前提的修复都未通过同一关卡时使用。在编写另一个依赖该前提的修复之前，先写下前提并直接检验。"
disable-model-invocation: true
---

# Attack the Premise

两个或更多基于同一前提的修复都未通过同一关卡时，应怀疑前提，而不是那些修复。

**原因：** 每次修复失败，都是反驳其所依赖判断的证据。第三次仍基于同一前提修复，就是继续在证据已经表明并非原因所在的地方耗费精力。

**做法：**
- **写下前提。** 前提就是每个失败修复都默认成立的那一句话。
- **下一次修复前先检验前提。** 找出一项观察：如果前提为假，观察结果就会不同，然后实际观察。不只看失败有多严重，还要看失败如何分布。按 [Build the Lever](../principle-build-the-lever/SKILL.md)，使检查可以重新运行。
- **跟随证据。** 如果证据与前提矛盾，原因就在别处。寻找这些失败共有、却不在前提预期中的特征。如果证据证实前提，按 [Fix Root Causes](../principle-fix-root-causes/SKILL.md) 继续问下一个“为什么”。之前的修复可能处理的是结果，而非原因。
- 按 [Laziness Protocol](../principle-laziness-protocol/SKILL.md)，**移除导致问题的条件，而不是补偿它**。如果证据显示某一部分总处于不利位置，就改变把它置于该位置的因素。事后清理机制会让原因继续存在，并在每次运行时增加工作。

**停止条件：** 前提尚未写下并检验之前，不得开始下一次修复。

本原则不同于围绕新需求重建方案的 [Redesign from First Principles](../principle-redesign-from-first-principles/SKILL.md)。它质疑的是现有设计假定成立的一个事实。
