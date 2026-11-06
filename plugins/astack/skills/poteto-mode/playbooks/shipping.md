### Shipping

涉及分支、推送、PR 状态和合并时，先按[仓库规则与授权](../SKILL.md#repo-git)确定实际可执行的步骤。

在 Codex 中，以下 `/loop` 步骤按[Codex 的循环规则](../../../docs/harness/codex.md#loop)执行。

**你对合并落地的内容负责。逐个独立验证 PR，只合并从根部开始连续通过验证的那一段，然后不再干预该栈。**

1. **确定代码托管平台，然后在合并前独立验证每个 PR。** 默认使用 GitHub CLI（`gh`）。如果 `command -v origin` 成功，并且 Origin 能解析仓库，所有 PR 操作都使用 `origin pr`。否则继续用 `gh`，并记录回退。绝不要求使用 Graphite（`gt`）。每个 PR 配一位验证者，每位都是 Cursor Cloud Agent，使用匹配的控制技能，例如 `control-ui` 或 `control-cli`，来自 `cursor-team-kit`，像用户一样运行改动，对比 Parent 与 Head，并在该 PR 上发布 `PASS`、`PASS+NOTES` 或 `FAIL`。只有未编写该代码的 Agent 给出的判定才有效，因为作者会检查自己原本想构建的东西。绿色 CI 和批准的 Bot Review 都不算判定，因为它们都没有像用户一样运行该改动。
2. **只合并从最底部开始连续通过验证的那一段。** 从最底层未合并 PR 向上检查，遇到第一个没有 `PASS` 或 `PASS+NOTES` 的 PR 就停止。它下面的 PR 构成此次合并段，其中最高的那个是上界。位于未验证 PR 上方的已验证 PR 必须等待，因为没有下面的代码，它无法合并。如果某个分支既不包含也不需要那些代码，可以移到主干并独立合并。但必须先取得新的判定，因为旧判定是在它下方存在那些代码时运行的，而主干没有那些代码。
3. **重新检查判定是否仍然对应当前代码。** 判定覆盖一个 Patch，而链式 Rebase 会让其上每个 PR 的 SHA 改变，却不使任何检查失败。信任旧判定之前，比较判定时 SHA 与当前 Head 的 `git patch-id`。如果 Patch 只在测试、文档或 Lint 配置上不同，只要某条验证路径运行的内容在两个 SHA 上构建结果相同，除噪声外，该结果仍有效。噪声是对判定时 SHA 构建两次也会出现的差异，或嵌入的 Commit SHA。逐类报告噪声及其文件，让读者能够检查这一判断。改动本身仍要接受新的检查和 Review，因为旧判定未见过它。没有构建产物的验证路径，例如开发服务，无法证明这一点，因此要重跑，并重新验证其他发生漂移的内容。
4. **从底向上，每次合并一个 PR。** 始终合并当前段中最底层未合并 PR，使用仓库规定的合并方式；例如允许 squash 的 GitHub 仓库可用 `gh pr merge <pr> --squash`。在 Origin 上，普通命令也会合并指定 PR 之下的所有 PR；在 GitHub 上，如果 PR 的 Base 仍是父分支，就会合并到该分支，而不是主干。读回 PR 确认结果，使用 `origin pr view <pr>` 或 `gh pr view <pr> --json state,mergedAt,baseRefName`，因为合并命令可能在合并队列仅仅把 PR 入队时就报告成功，而请求自动合并不等于已经合并。已落地的 PR 应显示已合并，且 Base 是主干，不是父分支。只有判定覆盖当前 Head 的 PR，才能启用 `--auto`，即 Origin 的就绪后合并或 GitHub Auto-merge，因为它会合并届时就绪的任何 Head。一次合并真正落地后，将 Base 原为已合并分支的 PR 改为主干，使用 `origin pr edit <pr> --base <trunk>` 或 `gh pr edit <pr> --base <trunk>`，把它的 Patch 移到合并结果上，再用 `--force-with-lease` 推送。判定覆盖 Patch，而非 Commit，因此由第 3 步的 patch-id 规则决定判定是否保留。检查通过且判定仍有效后，再合并它。
5. **合并进行时不要干预该栈。** 第 4 步对下一个 PR 的移动，是唯一允许的分支或 Base 变更，因为合并会采用该时刻分支与 Base 中实际存在的内容，不管是否有判定。在 GitHub 上，使用 `playbooks/babysit.md` 的队列 watcher，即 `scripts/watch-pr/watch-pr --queued-stack --stack-prs <bottom-to-top>`，在 `/loop` 下监听当前段，直到它在上界报告 `COMPLETE`。在 Origin 上，用 `origin pr view <pr> --checks` 重读当前 PR，每次 `origin pr checks <pr> --watch` 返回时都如此，直到上界显示已合并。父 PR 合并后，Base 移到主干是预期行为，不是需要修复的损坏。如果合并停滞，先查清原因，再修改任何东西。
6. **到上界就停止。** 扩展合并段需要新的判定，因此必须重新从第 1 步走一遍。

**回复：** 已验证的合并段及其上界、每个 PR 的判定及判定者、实际合并了什么以及如何确认、下一处缺口还需要什么。
