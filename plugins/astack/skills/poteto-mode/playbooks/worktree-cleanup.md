### Worktree and simulator cleanup

1. 保存快照并审计。记录 `df -h /`，然后运行 `scripts/worktree-audit.sh [-b <pr-base-ref>] [repo-path]`，见 principle-build-the-lever。不传 `-b` 时，它检查 `MERGED`，基准为 `origin/HEAD`，因此 PR 指向其他分支时要传 `-b origin/<branch>`。它从 `git worktree list` 读取路径，绝不手输，因为手输的 `myrepo-worktrees/x` 会漏掉实际位于 `.cursor/worktrees/myrepo/x` 的目录，见 principle-encode-lessons-in-structure。它按大小、年龄、合并状态、未提交工作、PR 状态和最近使用它的聊天，为每个 Worktree 分类，再建议放入哪个类别。会话记录扫描较慢，应放到后台运行。
2. 分类只是建议，不是许可。置顶和活跃聊天才是真实依据，见 principle-prove-it-works。从用户或侧栏取得该集合，逐个交叉核对候选项。审计工具曾把用户置顶聊天的 Worktree 标成 `safe`，因此以置顶集合为准。
3. 删除前验证使用情况。对于每个 `verify-recent-chat` 条目，或任何存在疑问的项目，并行派发 Subagent 读取会话记录，报告聊天是否置顶或仍在进行，以及它使用哪些 Worktree，见 principle-guard-the-context-window，会话记录属于大块内容。置顶聊天会通过后台 Subagent，在相邻 Worktree 中创建 arena 和复现环境；即使它们的名称从未出现在侧栏，也仍在使用。按 Subagent 一节，为每个 Subagent 选择适合任务的推理档位以及快速或标准速度。
4. 遇到不可逆损失时暂停。`wip:N` 表示 N 项已跟踪但未提交的修改。先展示 Diff 并取得决定，因为删除干净的 Worktree 可以通过其分支恢复，而未提交工作会丢失。`scratch:N` 表示未跟踪的可丢弃内容，可以安全删除，但要说明文件名。按“自主性”一节，干净、已合并且未使用的内容继续处理；`wip` 和使用中的内容暂停。
5. 清理已确认的集合。逐个路径执行 `git worktree remove --force <path>`。如果目录因被忽略的构建产物而残留，用 `rm -rf` 删除，再执行 `git worktree prune`。分支 Ref 保留，因此不会丢失 Commit。用 `df -h /` 确认，并重新列出 Worktree。
6. Simulator 和其他可回收内容。Simulator 通常是下一个最值得清理的目标。运行 `xcrun simctl --set testing delete all` 清理 XCTestDevices 克隆，运行 `xcrun simctl delete unavailable`，并通过 `xcrun simctl runtime list` 后接 `runtime delete <id>` 删除旧 Runtime。必要时还有：Xcode 的 `DerivedData` 和 `iOS DeviceSupport`，`~/Library/Application Support/Cursor` 中的 `state.vscdb.backup` 和 `snapshots/roots/<root>`，其中以曾作为工作区打开的文件夹命名的 `<root>` 可能膨胀，以及包缓存，例如 pnpm、uv、brew、yarn。只清理用户未要求保留的缓存。

这是唯一一个会删除用户状态、却没有 Code Review 帮忙发现失误的流程，因此上面的关卡就是 Review。

**回复：** 清理前后的 `df -h /` 和回收空间、删除的 Worktree，以及每个保留项的一行原因，例如哪个聊天仍在使用，或存在未提交工作。
