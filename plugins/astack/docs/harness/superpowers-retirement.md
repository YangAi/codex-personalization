# Superpowers 退休：覆盖清单、切换与回退

> 状态：PR #2 的源码与部署意向；**尚未在任何目标机器完成切换或卸载验收**。本文不代表 astack 新增能力，也不代表 Superpowers 已从机器移除。

## 1. 范围与边界

- **唯一目标：** 退出 `superpowers@superpowers-dev` 的默认研发流程，并使用 PR #1 已存在的 `astack@codex-personalization` 作为研发技能来源；不再同时执行两套编排。
- **保持原样：** astack 0.1.13 的 **57 个技能、12 个按需入口 / 45 个显式入口**，包括现有 `poteto-mode`；本 PR 不改 `SKILL.md`、调用策略、角色模型或插件版本。
- **保持原样：** 13 个个人技能，特别是 `business-code-comments`；注释策略、技能合并、日常电脑操作、下载/系统管理能力及 astack 内部重构均另议，不计入退休验收。
- **权威归属：** 授权与方案确认由 `global/AGENTS.md` 维护；模型、权限、Handoff 与子 Agent 由 Codex 宿主配置维护；Git/PR/CI/发布 Gate 由目标项目维护；日常技能由 astack 按任务选用。
- **明确区分：** `plugins.json` 只是仓库目标声明；实际 `config.toml` 中生效字段、插件来源、已安装状态及旧会话缓存须在目标机器核对。PR 合并不是机器停用动作。

## 2. 来源与已知缺口

- 可读取的 Superpowers fork 为 `YangAi/superpowers` 的 `d615bf633f383585db0580d97e0cc259bb998447`（`6.2.0-yangai.4`），用于整理下方 14 个原技能入口。
- 历史部署记录为提交 `b92c887c0c872317c6d4e1abbb9d598adca6dfba`（`6.2.0-yangai.7`）。目前 GitHub 读取该提交返回 404；无法确认 `.7` 是否在 `.4` 之后修改技能正文、调用路由或安装形态。**停用并卸载前必须以目标机器实际安装包补核差异**。
- 下表的「承接」表示准备使用哪一条现有能力路径，不表示两者功能严格等价，更不表示已跑过迁移验收。

## 3. Superpowers 14 个技能的退休对照

| 原技能 | 停用后的现有入口 / 负责人 | 承接判断与验收重点 |
| --- | --- | --- |
| `brainstorming` | 日常由当前 Agent + 全局方案确认；高风险方案可选 astack `architect` | **有条件**：不恢复每次自动头脑风暴；核对关键方案仍在授权前对齐 |
| `dispatching-parallel-agents` | Codex 原生子 Agent + `docs/harness/codex.md` | **有条件**：确认真实隔离、权限和共享状态 owner；不因旧插件停用而自动并行 |
| `executing-plans` | 当前 Agent 按已确认计划执行；项目验证机制收尾 | **部分承接**：复杂分阶段计划的续跑、断点与复核需实测，不新增万能执行技能 |
| `finishing-a-development-branch` | 项目 Git/PR Gate、宿主 Git 能力；明确调用时可使用 astack 的 Shipping 流程 | **部分承接**：普通 PR 关闭与合并前检查不应依赖显式 `poteto-mode`；须验证 PR 状态、CI、review 与授权 |
| `receiving-code-review` | GitHub 原生评论处理、当前 Agent；必要时 astack `blast-radius` | **部分承接**：逐条辨别意见、修复和回验，不把评论等同必修或自动推送 |
| `requesting-code-review` | Codex 原生 `correctness-reviewer` / `scope-reviewer`（实际可用时）和项目 Gate | **有条件**：真实审查者的只读权限、基线/head 与结果可验证；无角色时不得声称独立审查 |
| `subagent-driven-development` | Codex 原生命名角色、Handoff、全局单 owner 约束 | **有条件**：共享契约只交一个实现 owner，角色模型/权限以实际配置为准 |
| `systematic-debugging` | astack `principle-fix-root-causes`，按需配 `tdd` | **基本覆盖**：观察根因、复现与回归；不强制每个问题都走重流程 |
| `test-driven-development` | astack `tdd` 与项目测试工具 | **部分承接**：现有 `tdd` 侧重可复现缺陷；新功能的广义 TDD 仍需按项目/明确任务验证 |
| `using-git-worktrees` | Codex 原生 Handoff、项目工作区规则 | **覆盖原生工作区要求**：禁止将 shell worktree 冒充当前聊天 Handoff；不自动删除现场 |
| `using-superpowers` | 退役其品牌路由；改由全局规则 + astack 原有技能描述选择 | **无需一对一技能**：新会话不得再要求先加载旧插件或每轮进入旧入口 |
| `verification-before-completion` | `global/AGENTS.md` 证据约束 + astack `principle-prove-it-works` | **基本覆盖**：关键结果要有真实证据；模型未自动选择技能不代表已运行检查 |
| `writing-plans` | 全局方案确认、当前 Agent 的普通计划；确需自定义严谨流程时显式 `figure-it-out` | **部分承接**：`figure-it-out` 不是普通计划的强制替代；复杂计划实测验收 |
| `writing-skills` | 当前宿主原生 `skill-creator`（实际可用时） | **有条件**：创建路径与持久化归属依宿主确认，不复制第二套技能作者框架 |

**风险优先级：** 普通计划/分阶段续跑、普通 Review/处理反馈、PR 交付是最值得验证的缺口；它们不自动成为修改 57 个 astack 技能或增加新技能的授权。若实测存在阻断性缺口，另开聚焦 PR 处理，不能以文档映射冒充能力完成。

## 4. 目标机器切换步骤

1. **记录现状。** 在每台目标机器只读核对 `codex --version`、`codex plugin --help`、`codex plugin list --json`、marketplace 来源、安装的 Superpowers 实际路径/版本/技能清单及项目级覆盖配置。保存当前 `config.toml` 两个插件键的实际值、已链接规则的源码 commit 与可回退来源。
2. **补核 `.7`。** 对实际 `6.2.0-yangai.7` 的技能及 hooks/配置与本表逐项对照；如果多出规则或与 `.4` 行为不一致，更新缺口，不应当作已覆盖。
3. **先准备 astack。** 在不改变当前已链接 `~/.codex/AGENTS.md` 来源的前提下，从批准且固定的仓库位置安装/核对 PR #1 的 astack 0.1.13；确认现有 57 个技能可加载，12/45 选择策略未改变。
4. **切换实际配置。** 通过该机受支持的插件配置接口，仅将 `[plugins."astack@codex-personalization"].enabled = true`、`[plugins."superpowers@superpowers-dev"].enabled = false`；保留其他字段，检查 repo-local 配置覆盖，并回读最终生效结果。`plugins.json` 和 `scripts/link.py` 均不会自动执行这步。
5. **最后更新已链接规则来源。** 现有 `~/.codex/AGENTS.md` 可能直接链接到本仓库；直接 `git pull` 也会改变可见规则，因此必须先完成第 3、4 步，再更新日常 checkout，且不得覆盖未知本地修改。
6. **开新会话验收。** 分别做只读解释、局部 bug 修复、跨模块已批准计划、普通 PR Review/反馈、独立审查、真实验证和 Handoff 的针对性样例；核对没有 Superpowers 的自动选择、没有重复流程，保留每题的真实工具/产物证据。专项角色与模型权限、CI Gate 不通过则标未验证。
7. **停用与卸载分离。** 只有上述检查及 `.7` 补核通过后，才考虑使用该机 Codex CLI 支持的 `plugin remove` 卸载旧插件；卸载前按该机帮助核对命令。**本 PR 不卸载任何设备上的插件，不触发部署。**

## 5. 验收门槛与回退

- [ ] PR 差异只涉及 Superpowers 启停意向、全局默认入口归属、README 与本退休清单；astack 57 技能及个人技能的源码、版本和触发策略均未改变。
- [ ] 与已合并 PR #1 的 `main` 比对，PR #2 不再夹带 0.1.14 升版、`poteto-mode` 轻量路径、`no-comments` 触发策略或 84→19 技能收敛方案。
- [ ] 每台目标机器核对实际 `.7` 包和插件生效配置；按代表性任务提供新会话的可复核结果。
- [ ] 计划/Review/PR 交付等部分承接项经验证可接受，或者形成明确的单独后续任务；涉及项目强制 Gate 的缺口不得直接视为通过。
- [ ] 机器切换后确认 Superpowers 既不被自动选中，也没有被旧全局规则或项目引用；明确使用 astack 的专项技能仍能按原策略启动。

如果出现行为回归：保留现场和任务产物，**同时恢复有记录的旧 Superpowers 开关、astack 开关和对应全局规则版本**，新开会话验证。不要只回退一个开关；不使用 `reset --hard`、覆盖整份配置或直接删除未知工作区。尚未验证时可以只在仓库保留停用意向，不要宣称某台机器已完成退休。

## 6. 本 PR 证明什么

源码级可静态核对：目标插件键、全局入口归属、14 条来源到现有 owner 的映射，以及 PR 差异没有修改 astack/个人技能。尚未证明：Codex 原生安装、模型自动路由、角色模型/权限、三台机器生效、`.7` 的完整差异、成本及成功率变化。
