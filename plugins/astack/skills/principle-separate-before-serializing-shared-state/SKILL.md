---
name: principle-separate-before-serializing-shared-state
description: "并发参与者可能写入同一个文件、分支、键或状态对象时使用。先消除共享；只有共享写入确属不变量要求时，才通过结构强制串行化。"
disable-model-invocation: true
---

先读 [Codex 宿主约定](../../docs/harness/codex.md)，再按授权范围使用[原版 principle-separate-before-serializing-shared-state](../../upstream/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md)。
