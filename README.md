# Codex 静态个性化配置

这是以 2026-09-30 当前 Mac 的配置为初始基线建立的 Codex 个性化 Git 仓库，用于维护三台机器共同使用的静态规则、技能和偏好。私有远端为 https://github.com/YangAi/codex-personalization 。三台的运行工作副本统一放在 `~/.local/share/codex-personalization`。

## 目录和来源

- `global/AGENTS.md`：原样复制 `~/.codex/AGENTS.md`。
- `agents/`：原样复制 `~/.codex/agents/` 中的 4 个 `.toml` agent 定义。
- `skills/`：原样收录 13 个指定技能的源目录，保留模板、测试、资源、许可证和文件执行位。`manifest.json` 记录每个复制文件的来源、SHA256 和执行标记；`.agents/skills` 的 3 个技能也通过来源字段保留原映射。
- `config/common.toml`：从当前机器配置读取的白名单人工合并基线，不是完整 `config.toml`，不是可直接覆盖文件，也不是 Codex 原生 include 机制。它不包含 memories、代理、notify、MCP、project trust、approval、sandbox、hooks 或 marketplace 路径。
- `plugins.json`：当前 `config.toml` `[plugins]` 的 enabled 配置意向清单，不是“已安装锁文件”，不能证明插件代码已收录或环境可还原。
- `manifest.json`：仅覆盖源文件副本；不覆盖本 README、`.gitignore`、`config/common.toml`、`plugins.json` 或 manifest 自身等生成文件。

`scripts/link.py` 将全局规则、4 个 Agent 和 13 个个人技能接入原安装位置，共 18 个符号链接。默认只预检；加 `--apply` 才执行。现有相同文件会先备份；遇到内容差异、陌生链接或全局 override 会停止。station 首次安装通过已核对的旧 AGENTS 哈希明确替换并备份，后续不需要此例外。没有自动同步。修改链接文件就是修改本机的 Git 工作副本；发现独立修改时先合并，不能直接覆盖。项目内 `AGENTS.md` 仍由各项目仓库负责。保留现有安装路径 `.codex/skills` 的个人技能兼容约定；机器 hooks、rules 的历史批准、登录、notify 和 MCP 继续保留在机器本地。

`manifest.json` 是首次导入的来源凭证。后续正常编辑由 Git 历史记录，不需要把已经修改的文件伪装成与首次来源相同；重新导入外部来源时，才核对并更新相应来源记录。技能脚本原样导入，本次没有重写代码或注释。

历史基线曾启用 `superpowers@superpowers-dev`，源为 `YangAi/superpowers`。当时将提交 `b92c887c0c872317c6d4e1abbb9d598adca6dfba` 通过 Git bundle 传到远端的 `~/.local/share/superpowers-git`，使用原生 `codex plugin marketplace add` / `codex plugin add` 安装版本 `6.2.0-yangai.7`。未复制插件安装缓存。当前目标已改为停用 Superpowers、启用 astack；`plugins.json` 仍只是意向清单，实际切换按 [0.1.14 迁移步骤](plugins/astack/docs/harness/migration-0.1.14.md)执行并验证。

## 排除和可移植性边界

复制时排除了 `.git`、`node_modules`、`__pycache__`、`*.pyc`、`.DS_Store`、缓存、日志、备份和临时运行结果。没有无差别忽略所有 `.jsonl`，技能示例中的合法 `.jsonl` 仍可纳入。`.gitignore` 进一步明确排除 memories/原始记忆、`auth.json`、SQLite 数据库及 WAL/SHM、sessions、logs、cache、plugins/cache、worktrees、`.env` 凭据、机器本地配置、构建依赖和备份。

已知仍绑定当前机器或外部工具的内容包括：

- `skills/kds-release-notes/SKILL.md` 中命中 `/Users/yangai`、`/opt/homebrew` 或 `/Applications` 的本机路径。
- `skills/tools-start-add-service/SKILL.md` 与 `skills/tools-start-add-service/references/service-config.md` 中的本机路径/工具依赖。
- `skills/archify/test/webm-artifact.smoke.mjs` 与 `skills/archify/bin/visual-check.mjs` 中的本机路径或外部工具依赖。
- 模板 `artifact-template.json` 使用相对资源 `assets/reference.pptx` 和 `preview.png`；相关资源已随源目录保留。

这些内容按原样保留，尚未跨机器验证，不能宣称可在 Linux 上直接完整运行。第三方许可证说明随各技能源目录保留；本仓库没有新增全仓自有许可证。

## 验证边界

首次导入核对了源文件 SHA256、执行位、13 个 `SKILL.md`、4 个 Agent TOML、全局 AGENTS 和排除项。接入脚本的 9 个测试在 Mac Python 3.14、station Python 3.9.6、aliyun Python 3.6.8 均通过；三台重复 apply 均为 18 项 managed。公共配置通过官方 app-server `config/batchWrite` 逐字段合并，写后全量比较，证明其余用户配置未被改变。通过新 app-server 的 `skills/list` 核对技能发现；这不代表每个技能的外部工具都已运行验证。


## 日常修改与更新

每台的 `~/.codex/AGENTS.md`、4 个 Agent 定义和 13 个个人技能源文件都指向本机工作副本。修改共享文件后，在对应仓库检查 `git diff`，确认没有凭据，再提交；由具备写权限的 Mac 推送，其他机器显式拉取。aliyun 的 deploy key 只有读取权限，不能推送。不要用 `reset --hard` 或强制覆盖解决差异。

```sh
cd ~/.local/share/codex-personalization
git status --short
git pull --ff-only
python3 scripts/link.py --apply
```

连接 GitHub 需要该主机可用的网络和仓库读取权限。aliyun 已配置本仓库专用只读 deploy key，私钥仅在 `/root/.ssh/codex-personalization_ed25519`，权限 600；GitHub 主机公钥通过 HTTPS API 取得并保存在专用 known_hosts 中，严格校验保持开启。该身份通过仓库级 `core.sshCommand` 绑定，不影响其他仓库。

aliyun 当前仍无法直接解析 `ssh.github.com`。从 Mac 执行以下命令，可在本次连接中借用 Mac 网络拉取；连接结束后通道自动关闭，不常驻：

```sh
ssh -o ExitOnForwardFailure=yes -R 127.0.0.1:18444:ssh.github.com:443 aliyun 'git -C "$HOME/.local/share/codex-personalization" fetch ssh://git@127.0.0.1:18444/YangAi/codex-personalization.git refs/heads/main:refs/remotes/origin/main && git -C "$HOME/.local/share/codex-personalization" merge --ff-only origin/main'
```

首次安装的 Git bundle 方式仍可用于 station 等网络不通的情形：

```sh
# Mac 上执行；bundle 只包含已提交的 main。
git -C ~/.local/share/codex-personalization bundle create /tmp/codex-personalization.bundle main
scp /tmp/codex-personalization.bundle aliyun:/tmp/codex-personalization.bundle
ssh aliyun 'git -C "$HOME/.local/share/codex-personalization" fetch /tmp/codex-personalization.bundle main && git -C "$HOME/.local/share/codex-personalization" merge --ff-only FETCH_HEAD'
```

必要时将 `aliyun` 换成 `station`。目标有未提交冲突或分叉时停止处理，不自动覆盖。完成更新后新开 Codex 会话；已运行会话不作为新配置生效的证据。

`config/common.toml` 是人工维护的公共字段基线，**不通过链接覆盖整份 config.toml，也不会随 git pull 自动应用**。公共配置变化时，先备份该机器配置，再通过官方配置接口只合并这些字段并验证；`plugins.json` 的变化同样需要单独安装/授权。记忆、登录、代理、MCP、信任与机器权限继续各自维护。

## 备份与恢复

原项保存在各主机 `~/.codex/personalization-backups/`，目录权限 700。链接安装备份有 `mapping.json`：按记录顺序的索引对应 `originals/000` 等文件，`replace` 有原项，`create` 没有原项。恢复前检查目标仍是本仓库创建的链接，再移除该链接，把对应原项移回；有后续修改先保留，禁止直接覆盖。配置备份位于单独的 `config-*` 子目录，不进入 Git。脚本运行中发生异常会回滚本轮已完成的链接和移动；它不提供强制覆盖或后台更新。


## 2026-09-30 接入验收记录

| 项目 | 当前 Mac | station | aliyun |
| --- | --- | --- | --- |
| 18 项规则/Agent/技能链接 | 已接入 | 已接入 | 已接入 |
| 13 个个人技能被新 app-server 发现 | 通过，无解析错误 | 通过，无解析错误 | 通过，无解析错误 |
| 公共配置字段 | 一致 | 一致，已备份 | 一致，已备份 |
| Superpowers 6.2.0-yangai.7 | 已安装 | 已安装 | 已安装 |
| 文档/PDF/PPT/表格运行时插件 | 已有 | 已有 | 当前插件源未提供 |
| CLI 版本 | 0.159.2 | 0.159.2 | 0.159.2 |
| gpt-6-astra 临时只读会话 | 通过 | 通过，经临时代理 | 通过，经临时代理 |

三台 Superpowers 文件树 SHA256 都是 `b254f2a02bb16dc8d04e24534a744da6f5c059859edb90ab30f2cc015ba8b1fe`。station 另外通过原生插件命令补装了清单中的 Sentry；第三方账户授权不属于此接入的验收结论。桌面专用插件和操作系统工具能力未宣称三台一致。

三台 CLI 已从 0.144.5 升到验收时官方 npm 最新稳定版 0.159.2，保留 gpt-6-astra 默认模型。三台临时只读会话均以退出码 0 返回，并准确识别全局中文提交规则、四个 Agent profile 的名称/模型/effort，以及抽查的 archify、impeccable、shadcn、business-code-comments 技能。四个 profile 的实际委派执行未额外测试。新 app-server 再次读取公共配置均一致，技能解析错误均为空。

远端模型会话验收使用了临时 Mac HTTP 代理，没有修改机器原有代理设置；尚未证明远端默认网络下的全部 MCP、插件或模型调用。已有桌面连接/进程不会因 npm 升级自动重启，使用新会话或重新连接后才会启动新版 CLI。


## astack 插件

`plugins/astack/` 在固定 pstack 中文基线上维护 Codex 适配。0.1.14 由 astack 承接日常研发方法，13 个技能按需调用，完整 `poteto-mode` 仍需显式启用。

使用方式与验证范围见 [astack README](plugins/astack/README.md)，已确认决定见 [DISCUSSION.md](plugins/astack/DISCUSSION.md)。上游快照、运行脚本、测试、许可证和图片保留；`astack-baseline-2026-11-04` 可用于基线对照。

仓库的 `.agents/plugins/marketplace.json` 提供 astack 安装入口。全局 `AGENTS.md` 保留授权、协作及完成要求，具体方法与宿主操作由 astack 维护。旧 `business-code-comments` 保留显式入口，日常检查由 astack 的 `no-comments` 处理。

`plugins.json` 的目标是 astack 启用、Superpowers 停用；`scripts/link.py` 不写插件开关，个人角色和模型配置保持原值。源码改动不等于机器部署完成。已经建立符号链接的机器在更新源 checkout 时就会读取新的全局规则；先按[迁移步骤](plugins/astack/docs/harness/migration-0.1.14.md)准备并验证插件，再更新规则源。
