# 实现改动并整理 diff <a id="build-the-change-and-clean-the-diff"></a>

实现类 playbook 共享一条规范：说清你观察到什么，再让 playbook 要求证据。本页介绍常见实现任务的提示词应包含什么，再说明保持 diff 易于审核的整理习惯。

## 用已知信息引导各实现类 playbook <a id="prompt-each-build-playbook-with-what-you-know"></a>

bug 提示词说明症状，并要求先复现：

```text
/poteto-mode 重试后，这个命令会输出两条记录。先复现，再修复和验证。
```

功能提示词说明行为及哪些内容必须保持不变：

```text
/poteto-mode 添加 --json 标志。文本输出必须保持逐字节一致。两种形式都要验证。
```

重构提示词在移动结构前先固定行为：

```text
/poteto-mode 将解析移到一个模块中，行为完全不变。先记录当前输出，再证明改动后没有变化。
```

性能提示词给出测量值，而不是印象：

```text
/poteto-mode 在这个 fixture 上启动耗时 1.8s。追踪它，修复测量确认的原因，展示前后对比。
```

每条都会路由到对应 playbook（[Bug fix](../../skills/poteto-mode/playbooks/bug-fix.md)、[Feature](../../skills/poteto-mode/playbooks/feature.md)、[Refactoring](../../skills/poteto-mode/playbooks/refactoring.md)、[Perf issue](../../skills/poteto-mode/playbooks/perf-issue.md)），playbook 会补上你没写出的步骤：修复前复现、实现前明确数据结构、重组前固定行为、优化前做性能分析。

要持续改进一个数字，可以使用 [Hillclimb playbook](../../skills/poteto-mode/playbooks/hillclimb.md)。给出指标、目标和最低尝试次数，它就会在固定的测量工具下，一次一个假设地循环。保留有效改进，回退其他一切。

两个性能 playbook 都会用 [`/benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md) 检查数字。Perf issue 审查基线及之后的每个数字；Hillclimb 在固定测量工具之前审查它。[验证与交付](./06-verify-and-ship.md#vet-a-measured-number-with-benchmark-checklist) 介绍了何时需要自行调用。

有时你想在任何修复前先知道原因。对于泄漏、空闲时 CPU 空转或视觉异常等实时症状，[Runtime forensics playbook](../../skills/poteto-mode/playbooks/runtime-forensics.md) 会为运行中的进程添加观测。对于已经捕获的 profile，[Trace forensics playbook](../../skills/poteto-mode/playbooks/trace-forensics.md) 会读取产物，并将热点帧映射到源码。两者都返回诊断，而非修复：

```text
/poteto-mode 这是启动缓慢时的 cpuprofile。告诉我时间花在哪里，以及对应哪些源码行。暂时不要修复。
```

## 用 `/tdd` 先写失败测试 <a id="write-the-failing-test-first-with-tdd"></a>

bug 有低成本本地测试路径时，整条提示词可以只有两个词：

```text
/tdd 实现
```

有上下文时，这就足够了。[`/tdd`](../../skills/tdd/SKILL.md) 会先写一个因预期原因而失败的最小测试，再写修复，然后重跑测试。如果测试需要大范围搭建工具或脆弱的 mock，技能会说明，并改用最接近的可执行检查。真实命令能提供更强证据时，不要强行写测试。

## 按名称加载 TypeScript 规则 <a id="load-the-typescript-rules-by-name"></a>

[`typescript-best-practices`](../../skills/typescript-best-practices/SKILL.md) 将类型系统原则转成具体规则：可辨识联合、边界处的 `unknown`、穷尽变体、从 schema 派生类型。它不会自行加载，因此要输入 `/typescript-best-practices` 来加载，适用于涉及 `.ts` 或 `.tsx` 文件的任务。

## 提交前整理 <a id="clean-before-you-commit"></a>

[Opening a PR playbook](../../skills/poteto-mode/playbooks/opening-a-pr.md) 每次 commit 前都对 diff 运行 `/deslop`，并对 PR 描述和 commit 正文应用 [`/unslop`](../../skills/unslop/SKILL.md)。`/deslop` 随 `cursor-team-kit` 插件提供，不属于 pstack。如果没有它，用平实语言要求相同结果：删除复述代码的注释、缺乏依据的保护、无用兼容路径及无关编辑。

对于文字，给 `/unslop` 指定目标及额外规则：

```text
/unslop 整理 readme 改动，不要使用 em dash
```

你会形成自己的简写。像 `unslop 这段，让它更紧凑` 这样简短的提示词，技能也能读懂意图。

## 用 `/no-comments` 清理注释 <a id="strip-the-comments-with-no-comments"></a>

实现者按 [no-comments](../../skills/no-comments/SKILL.md) 检查本次手写源码改动。保留有依据且难以从实现看出的说明，清理过时和重复文字。也可以显式要求 `/no-comments 处理这个 diff`。只有需要独立意见时才使用 [Comment Sicko](../../agents/comment-sicko.md)。

**陷阱：**整理不是可选润色。带有复述性注释和防御性冗余的 diff，在审核者看来仍未完成；多余代码也正是下一个 bug 藏身之处。如果 diff 显得注水，提交前就说 `deslop 它`，不要等审核指出后再处理。

下一页：[验证与交付](./06-verify-and-ship.md)。
