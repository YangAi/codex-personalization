# Codex 个性化本地快照

这是以 2026-09-30 当前 Mac 的配置为初始基线建立的 Codex 个性化 Git 仓库，用于维护三台机器共同使用的静态规则、技能和偏好。仓库仅在本地初始化和提交，尚未配置远端、推送或部署到任何实际 `.codex` 目录及远程机器。

## 目录和来源

- `global/AGENTS.md`：原样复制 `~/.codex/AGENTS.md`。
- `agents/`：原样复制 `~/.codex/agents/` 中的 4 个 `.toml` agent 定义。
- `skills/`：原样收录 13 个指定技能的源目录，保留模板、测试、资源、许可证和文件执行位。`manifest.json` 记录每个复制文件的来源、SHA256 和执行标记；`.agents/skills` 的 3 个技能也通过来源字段保留原映射。
- `config/common.toml`：从当前机器配置读取的白名单人工合并基线，不是完整 `config.toml`，不是可直接覆盖文件，也不是 Codex 原生 include 机制。它不包含 memories、代理、notify、MCP、project trust、approval、sandbox、hooks 或 marketplace 路径。
- `plugins.json`：当前 `config.toml` `[plugins]` 的 enabled 配置意向清单，不是“已安装锁文件”，不能证明插件代码已收录或环境可还原。
- `manifest.json`：仅覆盖源文件副本；不覆盖本 README、`.gitignore`、`config/common.toml`、`plugins.json` 或 manifest 自身等生成文件。

源目录和运行副本目前尚未接管。本仓库尚无安装器或自动同步功能。后续应先在本仓库修改并提交，再比较目标差异、备份并显式应用；发现目标有独立修改时先合并，不能直接覆盖。项目内 `AGENTS.md` 仍由各项目仓库负责。保留现有安装路径 `.codex/skills` 的个人技能兼容约定；机器 hooks、rules 的历史批准、登录、notify 和 MCP 继续保留在机器本地。

`manifest.json` 是首次导入的来源凭证。后续正常编辑由 Git 历史记录，不需要把已经修改的文件伪装成与首次来源相同；重新导入外部来源时，才核对并更新相应来源记录。技能脚本原样导入，本次没有重写代码或注释。

`superpowers@superpowers-dev` 的本机自维护源是 `/Users/yangai/FutureSpace/workspaces/superpowers`。本快照没有复制插件缓存或插件源，也没有猜测安装命令；使用它前需独立准备对应插件源，因此不能据此宣称已收录插件代码或可还原全部环境。

## 排除和可移植性边界

复制时排除了 `.git`、`node_modules`、`__pycache__`、`*.pyc`、`.DS_Store`、缓存、日志、备份和临时运行结果。没有无差别忽略所有 `.jsonl`，技能示例中的合法 `.jsonl` 仍可纳入。`.gitignore` 进一步明确排除 memories/原始记忆、`auth.json`、SQLite 数据库及 WAL/SHM、sessions、logs、cache、plugins/cache、worktrees、`.env` 凭据、机器本地配置、构建依赖和备份。

已知仍绑定当前机器或外部工具的内容包括：

- `skills/kds-release-notes/SKILL.md` 中命中 `/Users/yangai`、`/opt/homebrew` 或 `/Applications` 的本机路径。
- `skills/tools-start-add-service/SKILL.md` 与 `skills/tools-start-add-service/references/service-config.md` 中的本机路径/工具依赖。
- `skills/archify/test/webm-artifact.smoke.mjs` 与 `skills/archify/bin/visual-check.mjs` 中的本机路径或外部工具依赖。
- 模板 `artifact-template.json` 使用相对资源 `assets/reference.pptx` 和 `preview.png`；相关资源已随源目录保留。

这些内容按原样保留，尚未跨机器验证，不能宣称可在 Linux 上直接完整运行。第三方许可证说明随各技能源目录保留；本仓库没有新增全仓自有许可证。

## 验证边界

本轮验证源文件副本的 SHA256、执行位、13 个 `SKILL.md`、4 个 agent TOML、全局 `AGENTS.md` 哈希、符号链接和排除项，并解析 JSON/TOML。验证是静态快照一致性检查，不涵盖技能运行、插件安装、跨机器行为或生产环境效果。
