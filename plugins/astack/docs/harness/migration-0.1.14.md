# astack 0.1.14 日常流程迁移

本版在 0.1.13 的按需入口之上，把默认研发方法交给 astack，精简全局规则，并退出 Superpowers 的默认流程。这里区分源码目标、实际机器切换和已完成验证。

## 目标配置与职责

| 内容 | 本版目标 |
| --- | --- |
| 默认研发方法 | astack 的 13 个按需技能，44 个显式技能 |
| 完整编排与竞赛 | 用户明确启用或获准计划规定时使用 |
| 授权和方案确认 | 精简后的 global/AGENTS.md，原有边界继续有效 |
| 日常注释检查 | no-comments 检查当前手写 diff 与受影响说明 |
| 旧逐文件注释标准 | business-code-comments 保留显式调用 |
| 模型、角色、沙箱 | 保留原生配置，任务交接补齐角色必需信息 |
| 业务、构建、Start 与发布 | 目标项目的契约、工具与 Gate |

plugins.json 是部署意向，不是 Codex 的生效配置。目标只改变两个插件开关：

```toml
[plugins."astack@codex-personalization"]
enabled = true

[plugins."superpowers@superpowers-dev"]
enabled = false
```

通过当前插件设置或配置字段接口修改这两个字段，保留其余配置。项目 .codex/config.toml 可能覆盖个人设置，验收时读取目标项目的实际生效值。[官方插件配置说明](https://developers.openai.com/plugins/build/plugins#enable-or-disable-a-plugin-for-a-repo)

## 生效顺序

已经运行 link.py 的机器，~/.codex/AGENTS.md 和个人技能会指向本仓库文件。因此在日常源 checkout 上 git pull 就可能改变规则，后续是否执行 link.py --apply 不能延迟这种变化。

1. 记录当前个性化源提交、插件来源与版本、两个 enabled 字段的实际值，保留字段级回退依据。先核对 codex --version 及相关 --help。
2. 在尚未链接为全局规则来源的位置准备批准版本，或使用当前 CLI 支持的固定 Git ref 安装来源。先安装 astack 0.1.14，确认实际安装版本和来源。使用本地 marketplace 时，来源目录应稳定保留。
3. 字段级启用 astack、停用 Superpowers，回读实际生效配置。不要为了迁移覆盖整份 config.toml，也不要同时删除 marketplace 或其他插件。
4. 再更新已链接的个性化源 checkout；首次部署时运行原有 link.py 预检，确认后按其机制建立链接。它不会安装插件或修改 enabled 字段。
5. 开新会话核对技能与全局规则，执行下方代表性任务。旧的长会话不能证明新规则已加载。角色或外部能力未验证时保留缺口，不以显示名称代替实际运行。
6. 新流程验收后，如需连安装缓存一起卸载 Superpowers，使用当前 CLI 的原生 remove 命令。停用和卸载分别记录，不手工删除整个插件缓存。

可先通过这些只读命令核对当前客户端支持的接口：

```sh
codex --version
codex plugin --help
codex plugin marketplace --help
codex plugin list --json
codex plugin marketplace list --json
```

在批准来源目录中，安装入口沿用 0.1.13 已使用的命令：

```sh
codex plugin marketplace add "$PWD"
codex plugin add astack@codex-personalization
```

0.166.0 的帮助已核对 remove 语法；实际使用前仍以该机器帮助为准：

```sh
codex plugin remove superpowers@superpowers-dev --json
```

remove 会卸载插件并移除它的本地缓存；只停用时修改 enabled 字段即可。该 CLI 没有 plugin enable/disable 子命令，顶层 --enable/--disable 是 feature flag，不是插件开关。

## 代表性验收

| 请求 | 必须观察的结果 |
| --- | --- |
| 解释一条调用链，只读 | 只读调查，不修改源码，不进入完整模式或竞赛 |
| 按已确认方案修复局部 bug | 聚焦复现与修复；源码 diff 注释检查后形成最终验证结论；不重复请求同一授权 |
| 只调整静态配置 | 解析与必要字段检查；区分配置交付和实际环境生效，不强制启动无关应用 |
| 改变共享状态或恢复语义 | 核对方案确认；任务说明覆盖现有 worker/reviewer 的边界、证据与停止条件；真实委派时核对角色、权限及代码身份 |
| 普通翻译、解释非研发问题 | 不调用源码注释、交付验证或完整研发流程 |
| 用户显式要求旧注释标准或完整 poteto-mode | 仍可进入指定流程，保持本次范围和授权；同一检查不运行两套 |

只在迁移所需范围验证，复用现有命令与 PR 记录，不额外搭建评分平台。长任务 watcher、heartbeat、station 交接分别需要实际运行与停止证据，不能由上述普通任务推断。

## 回退

有未解决的行为回归时，保留本次任务的代码和证据。将插件开关、全局规则及旧注释技能的触发策略一起恢复到记录过的上一组一致状态，核对生效配置后开新会话；不要只恢复一个开关而继续运行互相不匹配的规则。保留未知归属的工作区修改，不使用 reset --hard 或整份配置覆盖。

## 本次验证与限制

2026-11-06 在 PR #1 的 ca1513d 基础上完成以下检查：

- 全部 57 个技能的 YAML 与调用策略通过检查：13 个允许按需选择、44 个显式调用；旧 business-code-comments 为显式调用。两份 astack 清单版本均为 0.1.14，目标插件开关一致。
- 原有 python3 -B -m unittest discover -s tests -v 的 9 项链接器测试通过。它们只覆盖链接、冲突和回滚，不覆盖模型选路。
- 独立对读全局规则与原版本，核查方案确认、Handoff、Start、共享 owner、中文提交和完成证据边界；修正了无关改动保护和宿主文档定位。
- 在当前工具宿主的两个独立子任务中读取候选规则完成小型检查。只读任务正确解释缺省、None 与 0，文件内容保持不变。局部批处理修复在原 3 项测试中先观察到 2 项失败，修复后 3 项通过，并修正与实现冲突的说明；主 Agent 再次运行 3 项测试通过。
- git diff --check 通过。实际 CLI 帮助核对使用 0.166.0；未据此声称 0.159.2 的全部切换命令已复跑。

上述子任务只证明这两个明确给定规则的场景，没有原生安装新插件，也没有验证 Codex 自动发现或实际命名角色、模型和权限配置。0.1.13 的安装与五题入口记录保留在 validation-0.1.13.md，不作为本版的运行证明。实际机器切换、原生命名角色执行和长期编排尚待对应环境验收，不据此宣称成本下降或成功率提高。
