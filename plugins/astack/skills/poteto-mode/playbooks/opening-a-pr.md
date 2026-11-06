### Opening a PR

其他流程需要交付 PR 时调用；先核对[仓库规则与授权](../SKILL.md#repo-git)。

**Worktree。** 按[目标仓库规则](../SKILL.md#repo-git)选择 checkout、基线和分支，核对未提交改动的归属。复用合适的现场；仓库要求隔离时使用其规定的机制。保留归属不明的工作，重置或改写历史须有覆盖具体操作的授权。

**Commit。** 频繁提交。创建 PR 前，Rebase 为小而有序的 Commit。按完整、便于审阅的改动组织 Commit，回归用例与对应修复一起提交。拆成独立 PR 的改动必须能在其目标分支上独立验收。修复属于刚创建的 Commit 时使用 Amend；可分离时创建新 Commit。Commit 正文不重复标题。

**PR。** Commit 前，对 Diff 运行 `/deslop`，来自 `cursor-team-kit`；Review 前按 `no-comments` 补查尚未检查的手写源码改动。使用 `/technical-writing` 编写每个 PR 标题、描述和 Commit 正文，应用除 Diátaxis 外的所有层次，并遵循 STE 词汇规则：每个动作使用同一个词、保留冠词、能用普通动词时不用 `-ing` 形式；然后应用 `/unslop`。

**标题。** 使用 Conventional Commits 格式 `type(scope): subject`，末尾不加句号。Type 例如 `feat`、`fix`、`docs`、`refactor`、`test`、`chore` 或 `perf`。Scope 是领域，例如 `pstack` 或 `poteto-mode`。Subject 简短、使用祈使语气；当真实符号承载了改动含义时，写出它，例如 `fix(pstack): retarget opening-a-pr babysit trigger`。

**描述。** PR 正文是给已经能看到 Diff 的审阅者读的一分钟简报，不是实验记录本。它说明为什么有这个改动、未包含什么、可能破坏什么，以及如何证明有效。使用简短、简单的句子，少放标识，不堆长篇文字。正文会成为 Squash Commit 正文，因此将该 Commit 控制在约 40 行以内。使用 `##` 标题，不用加粗引导句，按以下顺序排列，没有内容的章节省略：

- `## Why`：问题与方法，1–3 个短句。不放 SHA、Rebase 来龙去脉或“基于 main”的开场白。
- `## What changed`：1–3 个简短条目。只有真实符号或路径确实承载改动含义时才写出。重命名或变更目标时写明两端。
- `## Scope`：始终保留。用 1–3 个简短条目说明覆盖什么、明确未包含什么，例如后续事项或已知缺口。不放符号、路径或逐文件长篇说明。
- `## Tradeoffs`：只写如果不说明，审阅者会追问的被否决方案。没有真实选择时跳过。
- `## Blast Radius`：用 1–2 句话说明影响谁或什么，以及为何安全或有风险。如果 main 检查为红，说明继续保持失败的代价。
- `## Verification`：1–3 个条目，每个都包含实际运行路径及结果。性能改动给出一个带单位的主要数字，格式为 `before → after`，其余内容链接到 arena 或 swarm 目录。不放样本量方法论、swarm 过程复述或指标表。

章节之后，如果视频或截图能证明某项判断，就附上。完整 SHA、swarm 或 arena 各路径的过程复述、关于修正工具的长篇说明、逐文件检查清单，以及“CLEAN”判定，放入链接的产物，不放在正文。

**代码托管平台。** 第一次 PR 操作前确定平台，并在创建、编辑、查看、监听和合并时保持一致。默认使用 GitHub CLI（`gh`）。如果 `command -v origin` 成功，并且 Origin 能解析仓库，优先使用 `origin pr ...`。如果 Origin 不存在或无法解析仓库，继续用 `gh` 并记录回退。不要求 Graphite（`gt`）。

**内置 PR 工具。** 运行环境提供内置 PR 工具时，通过它创建、编辑、修改目标和标记 Ready，绝不用托管平台 CLI。通过 CLI 创建的 PR 会缺少该工具跟踪的信息。工具未覆盖的操作使用已选定的托管平台；没有这类工具时，所有 PR 操作都使用该平台。

**规模与堆叠。** 宁可五个范围小的 PR，也不要一个大 PR。PR 栈是一条 Base 分支链。根 PR 指向仓库指定的目标分支。每个子分支 Rebase 到父分支的确切 Tip，PR 指向父分支。父 PR 合并后，按 `playbooks/shipping.md` 第 4 步，将子 PR 移到主干。没有内置 PR 工具时，根据选定平台和下述就绪状态创建子 PR，用 `origin pr edit <pr> --base <parent-branch>` 或 `gh pr edit <pr> --base <parent-branch>` 修改目标。只有独立工作才从主干创建分支。对栈进行实质工作前，先 Rebase 到主干。

**就绪状态。** 按仓库工作流、任务授权及专用流程的限制确定 Draft 或 Ready，创建时传入对应状态。只有满足仓库规定的转换条件且有授权时才转 Ready。创建或转换后回读 base、head 和状态；Benny 的仅 Draft 限制继续有效。

**Babysit。** 打开 PR 不会启动 Babysit。贴出 URL 并继续构建。先完成阶段或整个栈。只有整个栈存在后，用户要求时才单独运行一轮 Babysit。每新建一个 PR 就 Babysit，会拖住构建，并把检查耗在后续推送还会重新触发检查的 Commit 上。如果反馈偏离原意，提出异议。

创建 PR 的 Subagent 运行 `/deslop`，按上述规则补查增量，并贴出 URL。随后返回父 Agent，不执行 Babysit，除非它是 Autopilot-full 或 Autopilot-stack 负责人。该负责人的任务说明已经分配了 Babysit 循环，这就是 `playbooks/babysit.md` 等待的请求。负责人在报告代码就绪之后启动循环，报告可合并状态，并且不受本文件和 `playbooks/babysit.md` 中“等整个栈构建完再 Babysit”的规则限制。
