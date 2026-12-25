# 个人 Agent 工作规范

通用行为、工程原则和验收标准只维护在 [rules/common.md](rules/common.md)。[Codex](adapters/codex.md) 和 [Antigravity](adapters/agy.md) 各自补充会话和工具操作。新增规则先判断是用户偏好、工具操作还是某台设备的要求。项目自己的规则仍随项目维护。

| 环境 | 参数 | 附加要求 |
| --- | --- | --- |
| M2021 | `mac` | [本机入口、1Password 和共享算力](profiles/mac.md) |
| Station | `home` | [家庭、公司站及 Unity Player 测试](profiles/home.md) |
| Max 个人账号 | `personal` | [个人仓库与个人云](profiles/personal.md) |
| Max 工作虚拟机 | `work` | [公司 ATP、飞书 Bot 和云效](profiles/work.md) |

### 安装和恢复

在目标用户下运行。示例使用 Work。预检不写文件。应用前核对环境及待处理项。新会话读取生成的普通文件 `~/.codex/AGENTS.md` 和 `~/.gemini/GEMINI.md`。不要直接修改生成文件，手工改动会阻止后续更新。

```sh
python3 -B scripts/rules.py plan --profile work
python3 -B scripts/rules.py apply --profile work
python3 -B scripts/rules.py verify --profile work
python3 -B scripts/rules.py restore --backup "$backup"
```

最后一行仅在需要回退时单独执行，`backup` 取该次 apply 输出的绝对路径。备份存放在当前用户的 `~/.local/share/personalization-backups/`。恢复会先核对整批目标和备份，任何差异都会停止。成功恢复后原件移回，不能重复使用同一份备份。首次接入只接受空位置、已核对的旧文件或指定旧链接。后续更新按环境、工具和文件内容摘要识别。verify 只核对文件，不证明模型行为。

Mac 的 `codex-delegation.md` 和 Station 的 `gemini-plan-codex-build.md` 仅在内容与已核对版本相同时随本次迁移移入备份。原有会话命名、编号、角色、账号、MCP、技能、项目和权限配置均保留。默认由当前会话承担实现。按环境分发已提交版本的最小文件集。以下命令在源仓库运行，例子使用 Work。先核对目标主机、用户和目录，在目标机的空目录解包，再从该目录执行上面的预检、应用和验证。没有后台同步。

```sh
profile=work
bundle=$(mktemp)
git archive HEAD scripts/rules.py scripts/capabilities.py config/capabilities.json rules/common.md rules/orca.md adapters/codex.md adapters/agy.md "profiles/$profile.md" > "$bundle"
```

### 两端技能

规则、插件和服务分别验证。Codex 用仓库的本地市场安装 astack，检查 `codex plugin list --marketplace codex-personalization`，用新 app-server 的 `skills/list` 核对启用的 59 个入口和 6 个个人技能。全局角色、模型和授权仍由各宿主管理。

在干净的已提交副本中执行以下命令。向其他机器分发时，在上面的归档中加上 `scripts/agy_plugins.py plugins/astack skills/business-code-comments skills/closeout-and-archive-task skills/codebase-statistics`。保留既有的三个共享技能链接。

```sh
python3 -B scripts/agy_plugins.py verify
python3 -B scripts/agy_plugins.py install
python3 -B scripts/agy_plugins.py verify
```

安装复用同一份快照，生成带 [Antigravity 宿主约定](plugins/astack/docs/harness/agy.md) 的 astack 和补充 3 个个人技能的 personal-skills。archify、impeccable、shadcn 从 `~/.agents/skills` 发现。安装只补缺失项，遇到停用、来源不一致或已修改的插件先保留并报告。中断后先 verify，确认部分安装状态后可重试。回退只对本次新装项运行 `agy plugin uninstall <名称>`，规则按前文单独恢复。更新已有插件前先保留旧包，核对差异后再卸载重装。

verify 比对 agy 的登记、启用、技能名称和包内源文件。登录后再用新会话的斜杠菜单或 ACP 的 available_commands_update 核对 poteto-mode、no-comments 和 6 个个人技能。宿主支持的归档、委派与只读隔离按实际能力判断。

### 设备能力

[能力清单](config/capabilities.json) 按环境维护米家、MoviePilot、Home Assistant、Unity 和云效代码管理的目标。只列服务名和适用环境，不含地址或凭据。进入安装目录执行 `python3 -B scripts/capabilities.py --profile home`，按上表替换环境参数。

检查仅查看用户主目录下 Codex 的启用列表和 agy 的 MCP 配置。每项的 `hosts` 列出已登记且未停用的工具。设备范围内的服务须由 Codex 和 agy 两端同时登记才为 `present`，单边缺失时看 `hosts` 定位。`missing` 表示缺少目标，`unexpected` 表示在范围外登记，`absent` 表示按预期未登记。退出码 0 表示符合清单，1 表示发现差异，2 表示检查失败。命令不改配置，不检查授权、服务连通性、编辑器或真实调用。

### 本机接入

- Mac 和 Station 使用家庭服务。Station 的 [启动脚本](scripts/home_mcp.py) 由其独立环境的 Python 3.14 以 `-I` 运行。当前环境使用 ha-mcp 9.5.0、FastMCP 3.4.17。Station 的 agy 复用这套启动脚本的 home-assistant、moviepilot 和 mijiaflow 入口。Mac 的 agy 使用单独的 FastMCP 3.4.17 环境，以 `python -I home_mcp.py home-assistant-direct` 读取本机 Codex 的直连地址，避免把地址复制到新配置。其他两项沿用本机 Codex 的 SSH 命令。按设备独立安装，更新前核对本地依赖和服务地址。米家与 MoviePilot 复用 Station 原有 Codex 配置。Home Assistant 从 Station 的 HomeTwin 本地配置读取登录信息。Mac 通过已有 Station SSH 入口调用米家和 MoviePilot，不转发 SSH Agent，不新开端口。
- Mac、Station 和 Personal 使用 `unity mcp`。无编辑器连接时仅能查询状态。
- Mac 和 Work 的 Codex、agy 均通过本机 `~/.local/bin/atp-yunxiao-mcp` 启动官方 `alibabacloud-devops-mcp-server`。固定 `DEVOPS_TOOLSETS=code-management`，由本机的凭据助手在启动时注入令牌。工具范围不会改变云效的授权。CLI 入口为 `~/.local/bin/atp-yunxiao`。不分发含凭据或保险库引用的启动配置。
- 上面的归档只更新规则和检查清单。登录、MCP 接入和授权单独处理。在 Station 的非交互 SSH 环境运行检查时，将 `/opt/homebrew/bin` 和 `~/.local/bin` 加入 PATH。

### Orca 对话

两种工具的公共规则只含来源判断。需要 Orca 能力时，当前命令环境须同时满足 `ORCA_STRUCTURED_SESSION=1` 且 `ORCA_AGENT_SESSION_ID` 非空，才读取 [索引](rules/orca.md)（部署到 `~/.local/share/personalization/orca.md`）。按需用本机 CLI 的 `skills get` 读取 orca-cli、orchestration 或 orca-computer-use。运行 `verify` 和 `restore` 时索引与两份规则一起处理。

这是会话使用约定。它不提供权限隔离，也不自动注册斜杠命令。仅在 Orca 终端、同一项目或只装有 Orca 时跳过。若运行时未传入标识则不会加载。不要在共享或项目目录安装 Orca 技能，否则运行时会自行发现。升级后可用 `codex debug prompt-input` 和 `skills installed --json` 复查全局入口。

### 迁移边界

基线为 `f8baad8`。两端 Max 使用静态快照。Station 的 README、四个角色、接入脚本及其测试有单独修改，保留普通角色文件和原有权限约定。其他机器保持角色链接与审查权限。合并这些差异需要另行验证实际角色加载和权限。不要用整仓同步覆盖旧副本。

`global/AGENTS.md` 冻结为旧安装及回退基线。旧版 `scripts/link.py` 管理整套旧链接，遇到新版生成文件会报告冲突，禁止用替换参数覆盖新规则。规则更新只运行 `scripts/rules.py`。Codex 的安装方式保持原状，agy 安装见上文。下文为旧版记录。

## 当前全局技能范围（2026-12-23）

安装清单保留 6 项。`archify`、`impeccable`、`shadcn` 的入口在 `~/.agents/skills`，其余 3 项由 `~/.codex/skills` 管理。Codex 官方技能留在 Codex。KDS 发布说明退出全局，后续由项目维护。下文的 13 项技能及 18 项安装记录是首次导入时的历史数据。

## 原有静态配置与历史基线

- `global/AGENTS.md`：原样复制 `~/.codex/AGENTS.md`。
- `agents/`：原样复制 `~/.codex/agents/` 中的 4 个 `.toml` agent 定义。
- `skills/`：初次导入 13 个技能，现保留 6 个技能的源目录，保留模板、测试、资源、许可证和文件执行位。`manifest.json` 记录每个复制文件的来源、SHA256 和执行标记；`.agents/skills` 的 3 个技能也通过来源字段保留原映射。
- `config/common.toml`：从当前机器配置读取的白名单人工合并基线，不是完整 `config.toml`，不是可直接覆盖文件，也不是 Codex 原生 include 机制。它不包含 memories、代理、notify、MCP、project trust、approval、sandbox、hooks 或 marketplace 路径。
- `plugins.json`：当前 `config.toml` `[plugins]` 的 enabled 配置意向清单，不是“已安装锁文件”，不能证明插件代码已收录或环境可还原。
- `manifest.json`：仅覆盖源文件副本；不覆盖本 README、`.gitignore`、`config/common.toml`、`plugins.json` 或 manifest 自身等生成文件。

`scripts/link.py` 将全局规则、4 个 Agent 和 6 个个人技能接入原安装位置，共 11 个符号链接。默认只预检；加 `--apply` 才执行。现有相同文件会先备份；遇到内容差异、陌生链接或全局 override 会停止。station 首次安装通过已核对的旧 AGENTS 哈希明确替换并备份，后续不需要此例外。没有自动同步。修改链接文件就是修改本机的 Git 工作副本；发现独立修改时先合并，不能直接覆盖。项目内 `AGENTS.md` 仍由各项目仓库负责。保留现有安装路径 `.codex/skills` 的个人技能兼容约定；机器 hooks、rules 的历史批准、登录、notify 和 MCP 继续保留在机器本地。

`manifest.json` 是首次导入的来源凭证。后续正常编辑由 Git 历史记录，不需要把已经修改的文件伪装成与首次来源相同；重新导入外部来源时，才核对并更新相应来源记录。技能脚本原样导入，本次没有重写代码或注释。

`superpowers@superpowers-dev` 为历史独立插件，来源 `YangAi/superpowers`。此前曾将提交 `b92c887c0c872317c6d4e1abbb9d598adca6dfba` 通过 Git bundle 传到远端的 `~/.local/share/superpowers-git`，安装版本 `6.2.0-yangai.7`；未复制安装缓存。PR #2 将仓库的 `plugins.json` 目标调整为停用 Superpowers、启用现有 astack，不改变 astack 版本或技能。**该清单不是生效配置**，不代表机器已切换或旧插件已卸载。逐项承接、部署前检查与回退参见 [Superpowers 退休计划](plugins/astack/docs/harness/superpowers-retirement.md)。

## 排除和可移植性边界

复制时排除了 `.git`、`node_modules`、`__pycache__`、`*.pyc`、`.DS_Store`、缓存、日志、备份和临时运行结果。没有无差别忽略所有 `.jsonl`，技能示例中的合法 `.jsonl` 仍可纳入。`.gitignore` 进一步明确排除 memories/原始记忆、`auth.json`、SQLite 数据库及 WAL/SHM、sessions、logs、cache、plugins/cache、worktrees、`.env` 凭据、机器本地配置、构建依赖和备份。

已知仍绑定当前机器或外部工具的内容包括：

- `skills/archify/test/webm-artifact.smoke.mjs` 与 `skills/archify/bin/visual-check.mjs` 中的本机路径或外部工具依赖。

这些内容按原样保留，尚未跨机器验证，不能宣称可在 Linux 上直接完整运行。第三方许可证说明随各技能源目录保留；本仓库没有新增全仓自有许可证。

## 验证边界

首次导入核对了源文件 SHA256、执行位、13 个 `SKILL.md`、4 个 Agent TOML、全局 AGENTS 和排除项。接入脚本的 9 个测试在 Mac Python 3.14、station Python 3.9.6、aliyun Python 3.6.8 均通过；三台重复 apply 均为 18 项 managed。公共配置通过官方 app-server `config/batchWrite` 逐字段合并，写后全量比较，证明其余用户配置未被改变。通过新 app-server 的 `skills/list` 核对技能发现；这不代表每个技能的外部工具都已运行验证。


## 旧版静态副本的维护记录

本机的 6 个个人技能源目录通过链接指向本机工作副本。修改共享文件后，在对应仓库检查 `git diff`，确认没有凭据，再提交；由具备写权限的 Mac 推送，其他机器显式拉取。aliyun 的 deploy key 只有读取权限，不能推送。不要用 `reset --hard` 或强制覆盖解决差异。

```sh
cd ~/.local/share/codex-personalization
git status --short
git pull --ff-only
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

更新到 astack 0.1.14 后，日常注释检查使用 `astack:no-comments`。更新已启用 astack 的机器时，先从已更新的工作副本重新安装插件，再开新会话验证。旧项目显式引用 `business-code-comments` 时，它会转到同一份规则。尚未启用 astack 的宿主可通过个人技能链接读取工作副本中的规则。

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

`plugins/astack/` 保留完整的 pstack 固定快照和轻量 Codex 入口。日常按任务选用 12 个技能，完整 `poteto-mode` 需显式启用。

使用方式与验证范围见 [astack README](plugins/astack/README.md)，历史决定见 [DISCUSSION.md](plugins/astack/DISCUSSION.md)。上游快照、运行脚本、测试、许可证和图片保留；`astack-baseline-2026-11-04` 可用于基线对照。

仓库的 `.agents/plugins/marketplace.json` 提供 astack 安装入口。更新仓库不会替换已经安装的插件。实际切换须在目标机器验收。
