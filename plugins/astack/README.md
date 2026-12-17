# astack 0.1.15

astack 沿用中文入口和 Codex 的授权规则，研发方法、流程、脚本和参考资料直接读取 [pstack 0.15.51 原版](upstream/pstack/README.md)。[来源锁](source-lock.json) 固定了仓库、提交和完整 Git 子树。643 个文件包含 60 个主技能、22 条流程、许可证、测试和资源。

## 按需调用

Codex 提供 59 个入口。下列 12 项可按任务选用，其余 47 项须显式调用。完整 `astack:poteto-mode` 只在用户明确要求时启用。`make-bot-ui` 和 Benny 自动化仅保留原文。

| 任务 | 技能 |
| --- | --- |
| 解释运行方式、追溯设计理由 | `how`、`why` |
| 高风险设计或明确要求的架构探索 | `architect` |
| 排障与回归 | `principle-fix-root-causes`、`tdd` |
| 测试行为、影响范围、实际验收 | `principle-test-behavior-not-implementation`、`blast-radius`、`principle-prove-it-works` |
| 性能测量、简化设计 | `benchmark-checklist`、`principle-laziness-protocol` |
| TypeScript、技术文档 | `typescript-best-practices`、`technical-writing` |

`architect` 先比较两个设计草图，只实现选定方案。需要审查指令、梳理术语、复盘或检查模型时，分别选择 `astack:no-prose`、`astack:reframe`、`astack:reflect` 或 `astack:statechart`。[Eval](upstream/pstack/skills/poteto-mode/playbooks/eval.md) 属于流程，引用它不会自动启动实验。

[Codex 宿主约定](docs/harness/codex.md) 统一处理角色、工具、交接、权限、Git 和验收。技能入口只保留触发描述、调用策略和必要例外。`setup-pstack` 仅读取角色配置。`no-comments` 由实现者检查一次，[原兼容入口](../../skills/business-code-comments/SKILL.md) 继续使用同一份规则。历史决定见 [DISCUSSION.md](DISCUSSION.md)。

## 核验与同步

在仓库根目录运行离线检查。脚本用临时 Git 索引计算工作副本完整子树，包含文件内容、名称和执行位。原版目录内的额外文件也会导致检查失败。安装依赖或跑工具请使用隔离副本。

```sh
python3 scripts/sync_pstack.py
python3 -B -m unittest discover -s tests
```

升级时先在临时仓库拉取当前和目标提交。下面两条 SHA 可重放本次升级。下次替换成新的一对。核对版本与树后更新 `plugins/astack/source-lock.json`，再同步。脚本只更新原版目录，拒绝覆盖与 HEAD 不同的本地工作内容。重复执行同一版本不产生改动。

```sh
src=$(mktemp -d)
old=180939f9e59cc9512e9330649175763e81fad16f
new=21fd23b108e61ccfbc99f48a07a3168dbec8e052
git init -q --bare "$src"
git -C "$src" fetch --depth=1 https://github.com/cursor/plugins.git "$old" "$new"
git -C "$src" show "$new:pstack/plugin.json"
git -C "$src" rev-parse "$new:pstack"
python3 scripts/sync_pstack.py --sync "$src"
```

先单独提交快照和锁，核对 `git rev-parse HEAD:plugins/astack/upstream/pstack` 与来源树相等。再核对新增或删除的入口、权限冲突与脚本路径，更新两个 astack 清单并跑离线检查。完成后回收本次临时仓库。

## 隔离试装与回退

在仓库根目录使用空的临时目录，保留日常配置和缓存。

```sh
trial=$(mktemp -d)
(
  export HOME="$trial" CODEX_HOME="$trial/.codex"
  codex plugin marketplace add "$PWD" &&
  codex plugin add astack@codex-personalization --json &&
  codex plugin list --json
)
```

在相同的临时环境用新 `codex app-server` 的 `skills/list` 核对 59 个入口、零解析错误。抽查普通调查不启动完整模式，显式架构设计先出两稿，只读复盘不改文件，未授权不派发或提交 PR。检查后回收试装目录。

本次回退基线为 `4c8daff26147ef28296ad78b30f8093f0e33c619`（astack 0.1.14）。仅试装时退出临时环境即可。需要回退源码时在干净分支依次对适配提交、原版提交执行 `git revert`，按项目门禁复验。已安装的机器还需另行授权重装旧版并开新会话核对，禁止直接改缓存。
