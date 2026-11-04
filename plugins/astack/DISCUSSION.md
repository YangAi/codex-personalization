# astack 待讨论事项

本文件记录忠实中文复刻之后需要逐项决定的问题，不修改原版要求，也不代表已经批准本机适配。所有条目的状态均为**待讨论**；“推荐”均为工程建议，未经决定不实施。

原文基线为 `cursor/plugins` 的固定 Commit `180939f9e59cc9512e9330649175763e81fad16f`。已完整对读 `poteto-mode/SKILL.md`、`figure-it-out/SKILL.md` 和 23 份 Playbook 的原文与中文译文。下方“原文”链接指向随包保留的固定快照，不指向会变化的主干。另行增补的原则与 Agent 定义在对应条目注明核实范围。

本机规则依据本次只读核对的 [AGENTS.md](/Users/yangai/.codex/AGENTS.md)。已知决定是保留原版 `13 Babysit`，station 机制留待后续讨论，superpowers 已退休。这里不建议恢复对 superpowers 的依赖。

## D01 可逆性是否足以授权开工和外部操作

- **状态：待讨论。** 类型为本机适配边界，兼有上游措辞张力。
- **本轮补充：** [reflect 第 47–51 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/reflect/SKILL.md#L47-L51)对 Accepted 技能修改要求逐项批准，却规定 Backlog 自动写入团队工单系统、无需等待。需明确“请求复盘”是否同时授权创建远程工单；不能仅因事项被归入 Backlog 就跨过现有外部写入边界。
- **原版要求与来源：** [poteto-mode 原文第 19、21 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/SKILL.md:19)要求首条说明后不等待确认；完全自主授权下，连“只有操作者能决定”的事项也先采用默认值。[自主性第 84–88 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/SKILL.md:84)允许可逆工作、团队聊天、工单更新、评估直接进行，但不可逆操作暂停。[Multi-phase 第 7 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md:11)又明确要求操作者的开工指令。[Never Block on the Human 第 13 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/principle-never-block-on-the-human/SKILL.md:13)把 `send external messages` 列为必须确认的不可逆动作，与主技能对团队聊天的默认口径存在差异。
- **补充原版要求与来源：** 同一固定提交的 [architect / Phase C: Agree (opt-in)](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/architect/SKILL.md#L41-L45)明确规定默认使用综合设计直接进入实现，不设人工确认点；只有调用者明确说 `/architect with checkpoint`、`stop and show me before implementing` 或类似要求时，才展示设计并等待确认。本次已从对应本地原文核实第 41–45 行。
- **上游内部引用差异：** [architect 的 rationale-template 第 35 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/architect/references/rationale-template.md#L35)把可选检查点称为 `Phase D sign-off`，而正文把 Agree/sign-off 放在 Phase C，Phase D 已是 Implement。这里记录原文差异，尚未改译文；后续同步时需确认该模板是否应指 Phase C，避免把确认点误解为实现之后。
- **关系与风险：** 本机[方案确认规则](/Users/yangai/.codex/AGENTS.md:31)区分目标授权和设计授权；可撤销不等于已获准，团队消息也有外部影响。不同流程可能对同一句“继续”作出不同解释。architect 的确认机制是主动选择加入，而本机对尚未确认的关键方案要求先同步并取得确认，两者存在明确默认差异。D06 中的自动 architect 触发不能因此自动变成实施授权。
- **需要决定：** astack 是只在已确认范围内提高自主性，还是引入新的默认授权？产品偏好未定时能否直接落地默认值？后续本机适配是否明确要求 architect 在关键设计尚未确认时先交付方案，只有既有授权已覆盖该设计时才直接实施，而不要求用户额外记住 `with checkpoint`？
- **可选方向与推荐：** 可保留原文作为专门的全自主模式，另列严格授权前提；也可统一改为“已确认范围内自主推进”。**建议后者**，保留只读调查和低风险实验的主动性，新增设计或外部影响按已有授权判断，不按“可逆”一项判断。

## D02 自主运行发现的相邻问题由谁决定是否修复

- **状态：待讨论。** 类型为范围边界。
- **本轮补充：** [correct 第 26–30 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/correct/SKILL.md#L26-L30)要求立即修复最频繁的错误类别，并在每次操作者纠正后增加规则、优先通过架构/类型/检查落实。需区分一次纠正当前行为与授权仓库治理；永久机制应先证明重复问题、可信触发路径和收益。相对地，[no-comments 第 22 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/no-comments/SKILL.md#L22)明确根因与重新设计原则都不授权扩大范围，这一限制不应在转入 correct 后丢失。
- **原版要求与来源：** [Autonomous run 第 4 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/autonomous-run.md:9)要求自行修复相关 Bug、损坏技能、验证器、工具问题及无人接手的后续工作，并为旁支修复开独立 PR；[主技能第 36 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/SKILL.md:36)要求坏技能另开 PR 修复。[Orchestrate 监督](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/orchestrate.md:20)则只保留阻塞项目的修复，其余暂存。[Fix Root Causes 第 19–20 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/principle-fix-root-causes/SKILL.md:19)要求找到所有同类故障并全部修复，并把需要长段注释解释的变通直接判为错误代码。
- **关系与风险：** 本机[不扩大范围规则](/Users/yangai/.codex/AGENTS.md:53)不允许“有助于目标”自动变成授权。另开 PR 只隔离交付，不能证明新增任务已获授权。
- **需要决定：** 哪些发现属于完成原任务必要的修复，哪些必须记为后续事项？技能本身损坏能否在业务任务里修改？同类故障分布在其他模块时如何界定修复范围？外部平台限制或应急止损能否保留有明确退出条件的变通，而不由注释长度决定代码对错？
- **可选方向与推荐：** 可采用宽泛项目授权，也可只自动修复阻塞已确认目标的局部问题。**建议后者**，明确记录必要性及影响；独立产品问题、技能治理和新增长期责任单独讨论。

## D03 Worktree、重置、推送与 PR 就绪状态的默认值

- **状态：待讨论。** 类型为本机工具与 Git 授权适配。
- **Benny 的专用限制：** [reproduce-and-fix-issues 第 284–299 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/automations/benny/skills/reproduce-and-fix-issues/SKILL.md#L284-L299)明确只开 Draft、不得合并或部署；[FOR_AGENTS 第 79–87 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/automations/benny/FOR_AGENTS.md#L79-L87)指定共享技能和已提交的专用执行文件，创建/更新自动化仍需用户明确要求。这是专门工作流的限制，不应误判为所有上游 PR 都强制 Ready；后续路由需确定专用流程优先级，避免为复用通用 Opening a PR 步骤而把 Benny 的 Draft 自动升级。
- **原版要求与来源：** [Opening a PR](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/opening-a-pr.md:5)允许在委派间 `git reset --hard`、导出无关改动后重建 Worktree、混乱时从 main 重置；[第 28 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/opening-a-pr.md:28)要求所有 PR Ready、禁止 Draft。[Autopilot-full 第 2 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/autopilot-full.md:8)要求尽早推送及每单元推送，允许自己的分支使用固定 SHA 的 `--force-with-lease`。
- **关系与风险：** 本机[Git 约束](/Users/yangai/.codex/AGENTS.md:129)与[同一聊天 Handoff 规则](/Users/yangai/.codex/AGENTS.md:141)不允许流程自行授权破坏性操作或用手工 Worktree 代替原生管理。分支属于自己也不能证明没有其他写入者。Ready 会启动评审流程，不能仅视为本地整理。
- **需要决定：** 哪些 Git 动作必须由 repo-local 规则或用户授权？Draft/Ready、base branch 和创建方式应由谁拥有？
- **可选方向与推荐：** 可把上游默认值设为固定约束，或交给仓库约定与原生能力。**建议后者**；保留小步提交和精确 lease 的方法，但不以技能覆盖现有授权、未知修改与原生 Handoff。

## D04 清理中的未跟踪文件、缓存和真实使用状态

- **状态：待讨论。** 类型为数据删除边界。
- **原版要求与来源：** [Worktree cleanup 第 4–6 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md:6)把 `scratch:N` 解释为可丢弃未跟踪内容；允许确认后的强制移除和 `rm -rf`，列出 Simulator、工具缓存与 Cursor 状态副本，并以“用户没有要求保留”作为缓存清理条件。
- **关系与风险：** 未跟踪和被忽略是 Git 状态，不足以证明内容可再生。原文已经要求核对置顶及活跃聊天，这一点与本机一致；但本机[清理规则](/Users/yangai/.codex/AGENTS.md:166)默认保留可复用依赖、工具链和环境配置，并要求确认本任务归属及退出状态。
- **需要决定：** 未跟踪内容如何分类？清理任务是否可以扩展至全机缓存、Simulator 和聊天状态？
- **可选方向与推荐：** 可沿用审计脚本分类，或加上逐项归属、再生能力和复用价值判断。**建议后者**，先限定用户要求的清理范围，删除前确认内容价值；本任务测试资源的正常回收不新增逐项审批。

## D05 注释政策与 comment-sicko 的读写职责

- **状态：待讨论。** 类型为本机规则冲突，兼有 Agent 读写措辞歧义。
- **本轮补充的实际执行规则：** [no-comments 第 19–23 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/no-comments/SKILL.md#L19-L23)要求审阅 Comment Sicko 的报告和 Diff、恢复有精确例外证明的删除，说明该工作流预期可有实际注释修改；它还要求对约束编码等待批准，但写明未批准时仍删除注释并把约束记为 open。后一点需单独决定：未批准建立机制不能自动视为批准移除现有约束说明。**建议**在既有约束尚无替代保障时保留有效说明，任何删除仍由注释 owner 根据业务与工具语义验证；本轮只记录原文，不修译文。
- **原版要求与来源：** [poteto-mode 注释规则](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/SKILL.md:118)只保留代码无法表达的、不显然的 why，并要求 Review 前使用 `no-comments`。[Opening a PR](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/opening-a-pr.md:9)重复要求该检查。[comment-sicko 第 28–32 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/agents/comment-sicko.md:28)同时写有 `I touch comments`、`Name touched files, deletion count` 与 `Report only`、`I do not touch the code`；[第 22–26 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/agents/comment-sicko.md:22)要求不确定例外适用时删除，并对部分 lint/ts suppression 标记 `MUST KILL`。正文已核实；`Report only` 可能指只交报告而不修改应用逻辑，也可能被读成全程只读，不能直接断言作者选择了后者。
- **关系与风险：** 本机[业务代码注释规则](/Users/yangai/.codex/AGENTS.md:106)由 `business-code-comments` 统一管理，按职责、调用约定与实际需要补改删。类型检查抑制、lint 指令也可能具有工具语义，不能仅按自然语言注释处理。Agent 是只读报告还是实际删除，影响写入权限和评审职责。
- **需要决定：** 是否保留该极端审查角色？报告中的“删除数量”是建议数量还是已执行数量？哪些注释必须按正式工具语义验证？
- **可选方向与推荐：** 可将其作为独立删除执行者，或作为只读、提供具体反证的审查者。**建议后者**，由实现 owner 按 `business-code-comments` 决定修改并验证；保留上游译文，不把建议写成已删除。

## D06 多 Agent 触发、模型配置和审查成本

- **状态：待讨论。** 类型为执行模式适配。
- **原版要求与来源：** [主技能第 23、94–102 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/SKILL.md:23)把跨函数边界设为 architect 触发点，默认 `poteto-agent`、Cursor `Task` 参数、指定模型及新 Agent；[Feature 第 4 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/feature.md:11)规定有多种有效形态就必须 arena，不能以简单性跳过；[Orchestrate](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/orchestrate.md:9)要求 Cloud VM、不同模型系列的验证者及每协调者约十个并行执行者。
- **关系与风险：** 本机[多 Agent 与个人角色规则](/Users/yangai/.codex/AGENTS.md:123)按独立边界拆分，模型与推理档位由个人角色配置拥有。跨函数并不能单独证明有需要多模型竞争的实质设计分歧；固定模型字符串与当前宿主不一定兼容。
- **需要决定：** 哪些任务强制独立审查，哪些值得竞争实现？个人角色配置、技能角色和宿主能力如何对应？
- **补充原版要求与来源：** [arena Phase A 第 17 行及 Phase B 第 24 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/arena/SKILL.md#L17-L24)允许配置只有一个 runner、模型降级后补同模型候选，并在候选无输出时按 N-1 继续；[Phase C 第 28 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/arena/SKILL.md#L28)排除与父 Agent 同家族的 judge，但未排除与候选同家族；其他家族不可用时允许跳过 judge，父模型未知时允许跳过家族检查。[architect 第 33 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/architect/SKILL.md#L33)则要求综合前至少有两个结构不同的候选。降级行为不必然满足调用方的最低设计覆盖要求。
- **补充待决问题与建议：** 需明确家族差异用于减少哪一方的偏差，模型身份未知、只剩单候选或无独立 judge 时还能声称哪一等级的审查。**建议**记录实际模型与候选结构、区分独立作者和模型多样性；调用方要求两种结构时不能用单候选降级替代。arena [第 32、40 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/arena/SKILL.md#L32-L40)把分歧归因为偏差/评分标准含糊、把大幅分歧归因为任务未明确，这些宜作为待检验解释，不应排除多个合理方案确有取舍的可能。此处没有实测不同家族或重复同模型的收益。
- **可选方向与推荐：** 可完整复现上游执行拓扑，或保留设计/实现/验证职责分离，按风险与真实独立边界派发。**建议后者**，不替换个人模型配置，不把多个模型意见一致当成独立运行证据。

## D07 替换停滞 Agent 时如何避免两个 owner 同时写入

- **状态：待讨论。** 类型为上游内部并发张力。
- **原版要求与来源：** [Autopilot-full 第 6 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/autopilot-full.md:21)要求立即替换卡住 Agent，不等待停止落地；[Orchestrate 拓扑](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/orchestrate.md:9)又规定一位 owner 是分支唯一写入者。主技能默认每轮新 Agent，依赖昂贵本地状态时才复用。
- **关系与风险：** 停止请求不等于旧进程已停止。旧 Agent 可能仍有工具调用、推送或本地进程运行；直接接替可能违反单 owner。仅凭没有推送也不能证明调查或测试停滞。
- **需要决定：** 移交前要确认哪些事实？宿主无法确认终止时，新执行者可以做哪些只读或隔离工作？
- **可选方向与推荐：** 可立即全面接替，或先撤销旧写入能力/确认退出，再交接写入权。**建议后者**，未确认期间只做独立只读调查或隔离准备，并从工具活动与产物综合判断停滞。

## D08 Cursor 专属依赖、Babysit 与 station 的适配边界

- **状态：待讨论。** 类型为宿主能力与依赖范围。`13 Babysit` 保留已确定，station 机制尚未决定。
- **新增宿主映射依据：** [Claude Code adapter 第 21–27 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/docs/harness/claude-code.md#L21-L27)把 cloud 映射为本机 worktree，把只读映射为仍有 Bash 的 Explore 加提示词与事后 Git 检查；[第 60–67 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/docs/harness/claude-code.md#L60-L67)要求缺少 Cursor 专属能力时声明跳过并继续，后续依赖缺失产物时留占位符。Worktree 只隔离文件树，不等同独立机器的端口、进程和运行环境；Git 检查也不能证明没有外部写入。需要决定哪些映射保留原职责、哪些必须标为能力降级，以及必需的唤醒、凭据或验证产物缺失时是否阻塞依赖步骤。**建议**按能力与验收要求判断，不把所有缺失步骤一律跳过，也不把此 Claude Code 专用映射直接当成本机 Codex 适配方案；模型降级同时参见 D06。
- **验证技能的宿主前提：** [create-verification-skill 第 9、25–27 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/create-verification-skill/SKILL.md#L9-L27)把生成位置固定为 `.cursor/skills/verify-<app>/`，并为短生命周期 CLI/TUI 描述 PTY 或 tmux 启动方式。后续本机适配需先核对宿主技能注册路径及仓库已有启动机制；存在 `.start/project.json` 的项目仍由本机 Start 生命周期拥有启动与回收，不因技能示例另建长期服务。原文已要求优先采用仓库现有运行命令和验证工具，不应误报为一律绕过已有机制。
- **原版要求与来源：** [Babysit](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/babysit.md:7)依赖 `scripts/watch-pr/watch-pr`、Cursor `/loop` 和 GitHub/Origin 状态语义；[Orchestrate](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/orchestrate.md:5)依赖 Project Tracker、Project Store、事件订阅且禁止脚本轮询；[Multi-phase](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md:36)又规定 `/loop 1h` 并从 `origin/main:pstack/...` 读流程。[Authoring a skill](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md:5)调用 Cursor 内置 `create-skill`。
- **关系与风险：** 这些是具体运行环境假设，不是仅翻译文字就已接通的能力。定期重新读主干还会让一次运行中途改变所遵循的流程。当前文本审阅不足以证明 watcher、station、所有跨技能引用和宿主能力的完整性。
- **需要决定：** astack 是参考译本还是本机可执行技能包？station 要承担哪些状态、唤醒和恢复职责？运行协议固定到哪个版本？
- **可选方向与推荐：** 可完整移植运行时，也可先用宿主原生能力逐项映射并显式报告缺口。**建议后者**，保留 Babysit 的模式和合并边界，不提前设计新平台，不恢复 superpowers；station 单独调查和讨论。

## D09 固定十条 Live 路径、Perf 和人工视频门槛

- **状态：待讨论。** 类型为验证投入与验收合同。
- **原版要求与来源：** [Multi-phase 验证规则](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md:13)要求每 PR 的 Unit、Live、Perf 全部完成，十条 Live 路径、各自 Cloud VM，交互改动必须由操作者看截图和视频后合并。[figure-it-out](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/figure-it-out/SKILL.md:18)则按风险调整严谨度。
- **关系与风险：** 本机[验证规则](/Users/yangai/.codex/AGENTS.md:174)按风险选择正交证据，区分已实现、已验证、全链路已证明、可发布。固定数量可能提高成本却没有增加覆盖；纯文档或无性能影响的 PR 也会被模板要求 Perf。原文并未证明十条是本机项目的合适数量。
- **需要决定：** 哪些是所有 PR 的底线，哪些由风险和已确认验收决定？交互改动是否总要新增人工合并检查点？
- **可选方向与推荐：** 可保留严格模板作高风险专用流程，或把它设为所有多阶段项目默认。**建议前者**，一般任务按关键行为、失败路径与影响面列证据，不能用 n/a 逃避真实必要验证，也不为流程自动添加审批。

## D10 patch-id 相同是否足以延续验证结论

- **状态：待讨论。** 类型为证据适用范围。
- **原版要求与来源：** [Shipping 第 3 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/shipping.md:7)按 `git patch-id` 和构建产物比较保留旧路径结果；[Autopilot-stack 第 2 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/autopilot-stack.md:6)简写为重新堆叠后 patch-id 未变就保留判定；[Autopilot-full 第 5 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/autopilot-full.md:16)另要求评估主干调用者、依赖与合并结果。
- **关系与风险：** 相同 Patch 可以应用到不同上下文；依赖、调用者、构建配置或数据库条件变化可能改变行为，而不改变 Patch 本身。不同流程的简写可能丢失完整前提。
- **需要决定：** 判定绑定哪些输入，什么变化需要重跑哪条证据？堆叠路径是否完整继承合并结果检查？
- **可选方向与推荐：** 可按 patch-id 一刀切复用，或让其只作为复用必要条件之一。**建议后者**，明确记录 Head/Base、依赖和验证环境；检查上下文变化后才复用与其无关的证据。

## D11 CI 失败分类中的两个过强推断

- **状态：待讨论。** 类型为上游工程判断，不是翻译遗漏。
- **原版要求与来源：** [Babysit 第 7 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/babysit.md:19)规定相同第二次失败就说明从来不是 flake；Diff 未触及的代码失败就意味着 stale base，并要求用 `git merge-base --is-ancestor` 检查。译文忠实保留了这两个因果判断。
- **关系与风险：** 相同症状可以重复来自基础设施故障；改动也可能经调用关系使未改行失败。祖先关系可检验基线落后，但不能单独证明失败根因。机械分类可能误报需要 Rebase，或遗漏真实回归。
- **需要决定：** 重试上限与失败归因是否分开？哪些证据允许判断 stale base、环境失败或改动引入回归？
- **可选方向与推荐：** 可保持硬规则，或保留一次重试预算但把结果视为进一步调查触发器。**建议后者**，核对日志、依赖关系与必要的基线对照，不用第二次同样失败替代根因证据。

## D12 删除优先与无兼容路径如何服从行为保持

- **状态：待讨论。** 类型为迁移边界。
- **原版要求与来源：** [Refactoring 第 1、4–6 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/refactoring.md:7)要求先固定行为再删减，同一波迁移所有调用者并删除旧 API，不允许兼容垫片或并行新旧路径；[主技能原则摘要](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/SKILL.md:47)鼓励如同需求从第一天存在一样重新设计。独立的 [Migrate Callers Then Delete Legacy APIs 第 11–14 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md:11)实际限定了三个前提：没有外部用户依赖向后兼容，项目能够接受协调的破坏性变化，且属于简化或重构。原则本身不是无条件删除。
- **关系与风险：** 行为保持与本机规则一致；风险在于“所有调用者”是否包含外部用户、已部署旧版本、存储数据与滚动升级。内部封闭迁移可以同批删除，跨版本部署未必可以，不能用结构简单替代兼容性验收。
- **需要决定：** Refactoring 中的强表述是否必须完整继承独立原则的适用条件？哪种 API 和数据迁移可采用同波删除？何时允许有退出条件的过渡路径？
- **可选方向与推荐：** 可无条件禁用兼容层，或限定到已证明调用者闭合、可原子切换的内部接口。**建议后者**；对外部或跨版本边界单独确认迁移策略，保留旧版能力、流程、界面与失败语义。

## D13 运行时取证中的“只读”与热修复

- **状态：待讨论。** 类型为上游描述冲突。
- **原版要求与来源：** [Runtime forensics 第 3、5 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/runtime-forensics.md:7)要求通过 CDP eval 插桩或热修改运行代码，同时把任务标记为 `read-only forensics`，交付诊断而非修复。
- **关系与风险：** 不改仓库文件不等于不改运行状态。热插桩可能影响测量、用户会话、数据写入和进程恢复，尤其不能从“诊断请求”推导出生产热修改授权。
- **需要决定：** “只读”指不改源码还是不产生运行副作用？哪些环境可插桩，如何记录并撤销？
- **可选方向与推荐：** 可把临时热修改视为默认诊断动作，或明确分离被动采集与有副作用的验证。**建议后者**，优先隔离复现环境；受影响的真实运行状态需已有授权及恢复办法。

## D14 恢复会话时继承结论与重新验证的分界

- **状态：待讨论。** 类型为上游内部张力。
- **会话身份的补充：** [Claude Code adapter 第 56 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/docs/harness/claude-code.md#L56)把同一 workspace 目录中最新的 `.jsonl` 认作当前 session。多个聊天同时使用同一 workspace 时，最新文件不必属于调用者；选错后续记录会连带影响 pickup、recall 和复盘归属。需要确定宿主如何提供真实 session ID，缺失时怎样区分候选记录。**建议**优先显式身份与对应元数据，时间只用于排序，不能单独证明当前聊天归属；本次未读取真实聊天来验证这种并发情形。
- **原版要求与来源：** [Session pickup 第 2–3 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/session-pickup.md:6)把旧记录作为权威输入，要求不重跑旧复现；第 5 步又要求在真实产物上验证继承的判断，不能把之前自报通过当证明。
- **关系与风险：** 既有决定应继承，证据能否复用则取决于代码、环境与外部状态是否漂移。完全从头复查浪费工作，完全不重查又可能把过去绿色 CI 当作当前可合并。
- **需要决定：** 哪些旧信息属于继续有效的授权或设计，哪些属于有时效的事实？
- **可选方向与推荐：** 可统一信任旧报告，也可按证据绑定对象判断有效期。**建议后者**，继承已确认决定与有出处的静态结论；只对变化了或从未有真实证据的部分补验证。

## D15 暂停触发与自动 wip Commit 的归属

- **状态：待讨论。** 类型为上游触发冲突及本机提交边界。
- **原版要求与来源：** [主技能 Pause safely 路由](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/SKILL.md:147)列出显式暂停、离线、重启和即将压缩；[Pause safely](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/pause-safely.md:3)却称只在明确要求时执行，并要求把未提交修改作为一个 `wip:` Commit 提交，压缩时写恢复文件。
- **关系与风险：** 压缩不是用户要求停止。整包提交未区分本任务与他人改动，也可能与仓库的提交策略冲突。恢复说明并不一定需要修改 Git 历史。
- **需要决定：** 压缩只留检查点还是暂停？自动 wip Commit 包含哪些文件、前提是什么？
- **可选方向与推荐：** 可把所有触发都视为暂停，或区分“持续工作时的检查点”与“用户要求的暂停”。**建议后者**；只提交归属清楚且允许提交的本任务修改，不能因暂停夹带未知修改或扩大推送授权。

## D16 原型证据能决定哪些问题，像素零差异如何落地

- **状态：待讨论。** 类型为实验外推与验收定义。
- **原版要求与来源：** [Prototype](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/prototype.md:5)要求丢弃式、无需规划、不用生产框架，观察代替断言，并可提出用户未要求的变体；[Visual parity](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/visual-parity.md:5)要求基线不可改、非零像素 Diff 即失败、循环直到为零。
- **关系与风险：** 原型能回答被实际观测的问题，但轻量技术栈不能自动代表真实框架性能、无障碍、状态与错误恢复。像素零差异需要环境和动态内容可控，图像相同也不能代替交互验收。
- **需要决定：** 原型用于验证哪个有限假设？像素比较是否有确定性环境与噪声控制？何时需要正式运行载体复验？
- **可选方向与推荐：** 可把原型结果直接作为产品决定，或显式记录适用范围与未证明项。**建议后者**；视觉迁移保持严格基线，但先证明比较方法稳定，另验关键操作，不以放宽阈值掩盖真实回归。

## D17 Eval 的全面词汇禁令与盲评有效性

- **状态：待讨论。** 类型为评估方法与本机能力。
- **原版要求与来源：** [Eval 盲化规则](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/eval.md:5)禁止候选可见的任何目录、文件、提示词出现 `test`、`eval`、`benchmark` 等词；第 2 步又要求提供自然任务会读取的项目骨架和技能，第 6 步依赖本工作区 transcript。
- **关系与风险：** 正常工程项目和技能可能合法包含这些词。全面清理会改变真实任务环境与被测指令；这不是“盲化一定无效”的事实，而是需要验证的污染风险。当前未运行对照实验，也未核验本机 transcript 可见能力。
- **需要决定：** 禁止的是泄露实验分组的元信息，还是包括正常测试代码？没有不同模型系列或完整日志时如何描述证据？
- **可选方向与推荐：** 可保持全文词汇禁令，或只清理实验身份与提示暗示。**建议后者**，保留真实工程材料，以匿名标签、相同任务和可核实记录实现盲评，并明确局限。

## D18 中文复刻中的英文机器标识与自然语言

- **状态：待讨论。** 类型为翻译边界，不是目前已确认的漏译。
- **原版要求与来源：** [中文 Multi-phase 模板](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/skills/poteto-mode/playbooks/multi-phase-plan.md:23)保留完整英文验证句及 `Save`、`Pass when`、`status message`、`screenshot`、`video`、`operator` 等词；[原版 check-plan.mjs 第 5–27 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/scripts/check-plan.mjs:5)、[第 151–184 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/scripts/check-plan.mjs:151)确实按这些字面量检查。主 Agent 在上一轮已用原版 `check-plan.mjs` 检查提取的中文模板，仅填入原版默认模型占位，结果为 `1 PR sections, 0 problems`。本次讨论清单审阅只读核对脚本，未重新运行。
- **关系与风险：** 这些看似自然语言的片段实际上参与上游机器合同。全部译成中文会破坏原脚本，保留则使“100% 中文”必须解释为中文语义复刻并保留机器标识，而非每个英文词都消失。
- **需要决定：** 后续适配是否继续保留原检查器及英文语法，还是为中文版另行修改检查合同？
- **可选方向与推荐：** 可保留英文机器标识并说明原因，或同步本地化模板和检查器。**建议当前保持前者**；后一种已属于适配，不应混入忠实翻译，也不能只改模板不改检查器。

## D19 内部信任、业务不变量和校验归属

- **状态：待讨论。** 类型为防御代码边界。
- **本轮具体类型示例：** [typescript-best-practices / patterns 第 84–88 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/typescript-best-practices/references/patterns.md#L84-L88)声称 `start` 加 `durationMs: number` 使负范围无法写出，并要求 duration 保持普通 number；但该类型声明没有表达非负约束，`durationMs: -1` 并未被这个形态排除。此处应讨论构造方式与边界校验的责任，不能因为改成 duration 就声称已由类型证明 `start <= end`。这是原文示例的具体约束缺口，本轮未运行 TypeScript 编译实验，也未改示例。
- **原版要求与来源：** [主技能 Boundary Discipline 摘要](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/SKILL.md:59)要求边界保护、信任内部类型、纯业务逻辑。独立原则[第 9、15 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/principle-boundary-discipline/SKILL.md:9)写 `Trust internal code unconditionally` 及内部不重新校验；[第 33 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/principle-boundary-discipline/SKILL.md:33)直接以是否跨系统边界判断校验是否冗余。
- **关系与风险：** 本机[防御代码规则](/Users/yangai/.codex/AGENTS.md:90)按真实调用者、信任边界和业务风险判断。内部类型保证不能自动证明数据库内容、跨进程状态、并发不变量或迁移后的历史数据始终有效；同时也不应据此在每层重复校验。
- **需要决定：** “内部”如何划分？数据完整性与并发约束由哪个模块保证？删除校验时需要哪类反证？
- **可选方向与推荐：** 可按内外代码位置机械分类，或按约束 owner 和真实可信输入分类。**建议后者**，优先消除不必要依赖与重复校验，但保留真实权限、完整性和恢复约束。

## D20 “被禁用的检查一律移除”究竟移除什么

- **状态：待讨论。** 类型为原文歧义及潜在翻译歧义。
- **原版要求与来源：** [Autopilot-full 第 6 步](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/playbooks/autopilot-full.md:19)先要求放松关卡需验证者证明和根 Agent 会签，随后写 `A disabled or soft-failed check always comes out, because it stops guarding every case.`；[译文同处](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/skills/poteto-mode/playbooks/autopilot-full.md:19)为“被禁用或被软化为不阻塞失败的检查，一律移除”。
- **关系与风险：** `comes out` 的对象不够明确：可能是把禁用/软失败的改动从 Diff 中移除并恢复检查，也可能被读成删除整个检查。后者会进一步减少保护，且与不得绕过 Gate 的要求相冲突。当前没有作者澄清，不能擅自选定解释改译文。
- **需要决定：** 这里原意是哪一种？本机是否明确规定禁止通过删检查、软失败或变更阈值制造绿色？
- **可选方向与推荐：** 可按字面“删检查”执行，或在适配中明确移除削弱检查的改动、恢复其约束。**建议后者**；任何确有必要的检查废弃或阈值变化，都依据实际合同和已有授权单独审查，不把根 Agent 会签当作托管平台批准。

## D21 非简单工作是否都必须产出一个新工具文件

- **状态：待讨论。** 类型为工具化投入与永久复杂度。
- **已有决定记录：** 当前 README 的[已确认的后续适配 / Build the Lever：复用验证，保留证据](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/README.md:217)记载了 2026-11-04 确认的方向：优先复用项目已有验证方式并保留可复核证据，只有不足时才补最小必要工具，不要求每次新增工具文件或报告。该段是现有记录，不是本次翻译新增；后续讨论或同步 D21 时，应先据此核对，避免把已有决定当作全新选择。本条暂保留待讨论状态及下方原评估，不推断该记录的对话来源。
- **原版要求与来源：** [Build the Lever 第 8–21 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/principle-build-the-lever/SKILL.md:8)要求非简单工作默认先造工具，仅简单直观改动可跳过；应用此原则必须产出文件，Diff 中没有 Codemod、脚本、生成器或委派技能，就不算应用。它也明确要求最小脚本、禁止框架，并优先用确定性工具替代重复人工委派。
- **关系与风险：** 可重复验证是实际收益，但“任务非简单”不必然证明新建工具比复用现有测试、命令或一次性调查更划算。以是否新增文件判断是否应用，可能诱导为流程交付工具，带来维护负担。原文已限制不要造框架，因此不能把它描述为要求建设平台。
- **需要决定：** 复用现有工具是否满足原则？什么情况下需要保存、提交或维护一次性脚本？
- **可选方向与推荐：** 可保留文件产出硬指标，或以能否重复执行和核验结果为目标。**建议后者**，先复用已有能力；有真实收益才新增最小脚本，并区分临时验证资产与仓库长期维护工具。

## D22 允许中间破坏与每个单元必须绿色如何同时成立

- **状态：待讨论。** 类型为上游验证边界张力。
- **TDD 的实际边界：** 本轮核实 [tdd 第 15–20 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/tdd/SKILL.md#L15-L20)要求先运行测试取得预期失败，再修改实现并运行通过，但没有要求把失败测试单独 Commit 或独立合并。把运行时的先红后绿与 Git 交付顺序绑定，是 Bug fix 和 Sequence Work into Verifiable Units 的额外要求，后续讨论应区分两者。tdd 同时允许在测试路径不实际时采用较近的可执行验证，不能把它描述成所有修复都强制新增单元测试。
- **原版要求与来源：** [Outcome-Oriented Execution 第 13–21 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/principle-outcome-oriented-execution/SKILL.md:13)允许计划内、范围明确、可逆的中间破坏，在明确阶段边界证明正确性；[Sequence Work into Verifiable Units 第 9–15 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/principle-sequence-verifiable-units/SKILL.md:9)要求每单元绿色后才能继续，先 Rebase 到干净主干，同时把失败测试先提交、修复后提交作为典型交付顺序。
- **关系与风险：** 这些要求可以通过明确“单元检查”“阶段全量验收”“可独立合并 Commit”的区别协调，但目前文字未统一说明。失败测试 Commit 与每 Commit 可独立落地也存在张力。若直接套用，可能为保持全局绿色引入临时兼容层，或反过来用阶段未完成掩盖真正失败。
- **需要决定：** 哪个边界允许何种临时失败？失败测试提交是保留历史证据还是独立可合并交付物？堆叠 PR 应以主干还是已确认父分支为基线？
- **可选方向与推荐：** 可要求所有中间状态全绿，或在批准计划中声明局部检查、阶段检查及允许失败的范围。**建议后者**，每个实际交付/合并单元必须满足其合同；局部实验的预期失败要有明确原因与退出边界，不能降低最终验收，也不能由技能自行改写仓库 Gate。

## D23 why 的调查规模、来源分工与只读权限

- **状态：待讨论。** 类型为调查范围、职责映射与宿主适配。
- **本轮调用方差异：** [teach 第 14 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/teach/SKILL.md#L14)明确要求默认把 why 缩到 Git 加一两个来源，仅在原因是重点时扩大；[recall 第 20 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/recall/SKILL.md#L20)则对命名的功能/文件/子系统默认扫共享记录。这进一步需要确定调用方限定范围是否是 why 七类默认调查的正式例外，而非让执行者在“保持窄范围”和“必须证明无关才跳过”之间自行选择。
- **原版要求与来源：** [why 第 31–75 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/why/SKILL.md#L31-L75)默认覆盖七类证据，对缺失来源记为 gap，只有明确证明无关才跳过；即使单个 PR 已有完整答案，也仅在确认所有可用类别搜索都属重复后才允许直接回答。同节要求每个 MCP 只归一个主要类别、每个有匹配 MCP 的类别一个 investigator，且每位只负责一个工具或 MCP。[第 13 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/why/SKILL.md#L13)为保留 Cursor MCP 能力要求 `readonly: false`，但明确调查者不得写入；[synthesizer-prompt 第 44 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/why/references/synthesizer-prompt.md#L44)同样禁止改文件、Commit 和外部状态。
- **关系与风险：** 七类覆盖可减少遗漏，原文也正确区分未搜索与搜索无结果；但对窄问题逐类穷举会增加调用成本和无关数据暴露面。一个类别有多个 MCP，或一个 MCP 同时提供文档、工单和聊天时，“每类别一人”与“每人单 MCP”没有说明如何覆盖；“源码历史始终可用”也依赖本地 Git 历史和托管平台访问。`readonly: false` 是 Cursor 能力限制下的工具参数，不是写授权，不能照抄为本机调查者拥有写权限的理由。
- **跨来源线索的缺口：** [investigator-prompt 第 38 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/why/references/investigator-prompt.md#L38)禁止追查跨来源引用，要求交给对应调查者；[why 第 77–88 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/why/SKILL.md#L77-L88)接着直接进入综合，没有明确补查轮次及 owner。另一调查者已结束时，线索可能只被记录而未核实。这是流程未明确之处，不是已经发生的漏查事实。
- **需要决定：** 哪些问题值得七类完整调查，何时可以凭充分证据停止？类别与 MCP 是一对一还是覆盖矩阵？谁负责接收并补查跨来源线索？如何在本机保留必要读能力而不扩大写权限？
- **可选方向与推荐：** 可保留完整调查作为所有 why 问题的默认，也可按问题与证据缺口逐步扩展。**建议后者**，在完整历史调查中使用覆盖矩阵，并记录未查、不可用、已查无结果的区别；窄问题先查有直接关联的来源。跨来源线索由协调者明确交接补查，调查阶段坚持只读，不因工具模式放宽授权。与 D06 的角色适配、D08 的宿主能力一起核对。

## D24 interrogate 的运行证明门槛是否覆盖全部审查风险

- **状态：待讨论。** 类型为评审证据与适用范围。
- **Bugbot 的反证门槛：** [bugbot-triage 第 98–114 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/references/bugbot-triage.md:98)要求在当前 PR tip 运行固定文档/协议文字的 contract test，并把绿色运行作为“测试与文档已不匹配”发现的具体反证。若发现声称现有断言会失败，跑绿确实直接反驳该预测；若发现是测试漏掉应有约束，现有断言跑绿本身不能排除漏测。后续需明确先核对 finding 的命题、实际断言与被测文件，再决定反证是否覆盖它。**建议**保留先运行的步骤，不把任意绿色结果升级为对全部合同漂移的反证。
- **原版要求与来源：** [interrogate 第 9、19–23 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/interrogate/SKILL.md#L9-L23)只保留实际运行证明的发现，未运行的结构、命名、风格及需要未来变化才触发的风险全部不报；设计或计划通过原型或当前代码探测证明，再由协调者重跑。输出[第 30 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/interrogate/SKILL.md#L30)精确表述为 `no verified findings`，并没有声称系统安全或无缺陷。
- **关系与风险：** 该门槛适合压低无依据的运行缺陷报告，但尚未实现的公共合同、明显权限边界缺口、数据所有权冲突或需要特定生产条件的失败，可能具有可核实的静态证据而无法在当前环境实际触发。若把 interrogate 当作唯一架构或上线审查，就可能漏报影响决策的事项；反过来也不能把纯猜测升级为阻塞缺陷。
- **需要决定：** interrogate 是专门寻找可复现失败的工具，还是所有风险审查的总入口？静态证据明确但运行未证明的发现如何记录及定级？设计阶段什么证据足以阻塞实施？
- **可选方向与推荐：** 可继续只输出运行缺陷，同时配置其他审查职责；也可在本机版本增加明确分开的静态合同问题与未证实风险。**建议先采用前者**，保持原工具判定含义，按任务风险补充职责明确的合同/架构审查；报告“无已验证发现”时保留未覆盖范围，不改写成“全部安全”。是否增加新输出栏目留待适配方案确认。

## D25 Benchmark 的百分比、调优基线和结论门槛

- **状态：待讨论。** 类型为量测合同和结果解释。
- **原版要求与来源：** [benchmark-checklist 第 21–26 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/benchmark-checklist/SKILL.md#L21-L26)要求确定瓶颈、每侧按生产方式调优、至少交替运行五次并报告中位数与范围；第 23 行称移除占总时长 10% 的部分最多约快 11%，第 26 行称占请求 1% 的 helper 最多让请求快 1%。[第 33 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/benchmark-checklist/SKILL.md#L33)规定无法命名瓶颈、存在未调优一侧、或未确认错误及真实工作量时，将差异结论判为 inconclusive。
- **数学口径：** 固定工作量、其他耗时不变的简单模型中，100 ms 降到 90 ms 是耗时减少 10%，速度比为 `100/90 ≈ 1.111`，即速度增加约 11.1%。100 ms 降到 99 ms 是耗时减少 1%，速度增加约 1.01%。因此原文两个 `faster` 例子可能分别采用速度增幅、耗时降幅或近似表达，不能直接判为同一精确定义下的两条公式。该上限也需要其余工作不变、成本可相加等前提；真实并行、排队或缓存相互作用须另行解释，不能单凭超过简化估计就判定测错。
- **基线与证据范围：** 比较“可调优后的方案潜力”和修复“当前配置下的用户问题”是不同问题。对所有基线先调优，可能改变原来要比较的状态；使用默认配置也不必然说明该配置不适用于实际工作负载。原文把“小于轮次波动的差距”直接写成无可测差异，同时在接近时建议 rank-sum test，需明确波动的定义、采样单位、独立性/配对关系及实际有意义的最小变化。五次与范围是初始观测方法，不应独自决定所有负载下的统计可靠性。
- **需要决定：** 报告中的“快 X%”统一指耗时下降还是吞吐/速度上升？基线要保持真实当前配置还是比较各自最佳可用配置？未确定瓶颈时，如何分别表达已观察到的差异与尚未解释的原因？何时需要增加采样或更合适的统计方法？
- **可选方向与推荐：** 可原样把所有条件作为统一门槛，或先定义具体量测合同再应用检查。**建议后者**，报告原始值、单位和百分比公式；保留现状基线，必要时另列调优后的对照，不混合两种问题。错误、输出正确性和计时区间内确有工作是有效测量的基本前提；瓶颈解释、外推范围和统计不确定性分别标明，不把一种缺口自动解释为所有观察都无效。本次只核对文字和简单算式，未运行 benchmark，也未证实特定统计方法适合任何实际样本。

## D26 Feature map 的格式、覆盖粒度与示例步骤

- **状态：待讨论。** 类型为验证合同与上游示例的具体缺口。
- **原版要求与来源：** [create-verification-skill 第 36 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/create-verification-skill/SKILL.md#L36)要求每个 feature 文件有四个固定 H2，并说明只驱动一个方便入口不足以覆盖地图列出的其他入口；[第 40 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/create-verification-skill/SKILL.md#L40)允许生成阶段只实际证明一个 mapped feature，其余留给后续运行。[maintain-verification-skill 第 15、33 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/maintain-verification-skill/SKILL.md#L15-L33)把 clean 定义为所有 feature 都有源码与 Live 覆盖，并要求每 feature 至少运行一次，同时允许记录带具体前提与已尝试路径的 `verified-unreachable`。
- **已核实的格式事实：** 两份 feature 示例 [create-note.md](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/create-verification-skill/references/feature-map-example/create-note.md)、[search.md](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/create-verification-skill/references/feature-map-example/search.md)均使用规定的四个 H2，标题格式本身没有冲突；README 是索引，不是 feature 文件。真正需要核对的是正文是否覆盖所列入口及是否能按顺序取得声称的证据。
- **具体示例差异：** [create-note 第 13–32 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/create-verification-skill/references/feature-map-example/create-note.md#L13-L32)列出 `n` 快捷键入口，但 Drive 步骤仅给出工具栏与 CLI 创建，没有该快捷键的实际操作。[search 第 33–37 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/create-verification-skill/references/feature-map-example/search.md#L33-L37)先清空查询并进入 Recent notes，再运行 CLI 查询，随后 Proof 却要求浏览器截图包含查询及匹配项，没有写出恢复浏览器搜索结果的步骤。这些是原文步骤覆盖缺口；尚未运行示例应用，不能声称实际截图已经失败。
- **关系与风险：** 生成技能已运行一个 feature，不能等同于所有地图内容都已验证；每 feature 运行一次也未必覆盖该 feature 的所有入口、子行为及失败路径。`verified-unreachable` 可以证明前提不满足和路径已尝试，不能被统计为目标行为运行通过。若把两者混同，会放大完成结论。
- **需要决定：** clean 的最小覆盖单位是 feature、入口还是关键行为？不可达项目是允许的验收例外还是 blocked？示例缺少的步骤后续如何修正，并确认没有用改文档掩盖产品回归？
- **可选方向与推荐：** 可按 feature 数量核对，或按确认过的关键入口/行为记录覆盖。**建议后者**，保留生成阶段“一条完整路径证明工具可用”的合理范围，同时单列地图中未实际运行部分。维护时区分通过、失败、前提不满足和未执行，按已确认验收决定能否收尾；只有后续适配获准才修示例，忠实译文继续反映原文。

## D27 形式化模型与真实代码的对应关系怎样验收

- **状态：待讨论。** 类型为验证证据与合同更新边界。
- **原版要求与来源：** [create-formal-verification-skill 第 19、33、39 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/create-formal-verification-skill/SKILL.md#L19-L39)支持 TLA+ 设计模型或直接检查代码的验证器，并要求通过真实代码上的临时破坏证明生成技能能检测错误。[maintain-formal-verification-skill 第 35–41 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/maintain-formal-verification-skill/SKILL.md#L35-L41)允许依据注释、测试、Changelog 或 Commit 消息修改有意变化的性质，再用真实代码突变证明检查仍能失败。
- **关系与风险：** 与真实代码直接连接的验证器可以响应代码变化；独立手写模型若输入未变，仅修改产品代码不会自动改变模型检查结果。原文要求读代码、维护映射和 sync commit，这些有助于人工确认，但生成技能必须说清检测靠模型同步审阅、自动提取还是代码级检查，不能把模型自身的反例误当作对真实代码突变的自动检测。历史注释或 Commit 说明“有意改变”也不单独证明已获准改变稳定业务合同。
- **需要决定：** 对手写模型如何证明模型与当前代码一致、如何验证其捕捉真实故障的能力？性质改变由什么权威合同确认？模型不一致、边界未覆盖和代码缺陷怎样分别报告？
- **可选方向与推荐：** 可把所有生成技能统一要求自动捕获真实代码突变，或按模型与代码的连接方式分别定义验收。**建议后者**，明确人工映射与自动检查各自证明什么；变更性质仍核对已确认需求，不为了跟随新实现而弱化约束。保持上游已有的 bounds、assumptions 和未覆盖项报告，并保留失败发现，不宣称整个系统已证明正确。未运行本批任何形式化工具。

## D28 Bot UI 的访问边界与失败请求回放

- **状态：待讨论。** 类型为网络暴露、凭据使用与不确定提交恢复。
- **原版要求与来源：** [make-bot-ui 第 57–73 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/make-bot-ui/SKILL.md#L57-L73)要求服务监听 `0.0.0.0`，由服务器持有 sender key 并代浏览器调用 webhook，超时 8 秒、一次调用不重试；可失败的 POST 则将同一 JSON 追加本地日志，由 routine 排空。[第 84 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/make-bot-ui/SKILL.md#L84)默认使用 HTTP；未安装 Tailscale 时还要求安装并启动节点。
- **关系与风险：** 保密 sender key 和把 webhook body 视为不可信数据是明确优点；但全接口监听不等于只对 tailnet 开放，原文未说明浏览器到本地服务器的身份、动作授权及其他网络接口访问限制。请求超时也不能证明 routine 未接收；失败日志排空仍可能形成重放，与“一次、不重试”的字面描述不同。原文未定义请求 ID、去重、确认/移除日志、容量及永久失败处理。
- **需要决定：** UI 的实际使用者和允许网络范围是什么？安装和节点注册是否已有授权？遇到结果不确定的 webhook，哪些动作可以安全重放，如何确认只生效一次？
- **可选方向与推荐：** 可把它限制为无状态、重复无害的通知 UI，或为有副作用的动作补充明确授权与恢复合同。**建议**先依据真实动作决定，限定必要可达范围，并为重复有害的操作明确幂等键或结果查询；不以本地队列盲重放不确定提交。这里记录的是源文缺少的决策，不表示已探测到本机服务漏洞；未启动服务、读取凭据、联网探测或安装 Tailscale。

## D29 个人规则应按重复次数还是明确决定更新

- **状态：待讨论。** 类型为用户偏好证据与长期指令归属。
- **原版要求与来源：** [automate-me 第 40 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/automate-me/SKILL.md#L40)把跨两个以上历史切片的模式判为高置信度，单次信号通常丢弃；[第 87 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/skills/automate-me/SKILL.md#L87)要求多次出现才固化。技能随后确实要求直接询问用户、展示草稿并迭代，因此不能说它完全不经确认就建立偏好。
- **关系与风险：** 重复频率适合挖掘习惯，不足以决定指令权威。用户一次明确宣布的新规则或撤销决定，可以比多份旧记录更新、更确定；同一事件被多个聊天或摘要重复也不构成多次独立偏好证据。若机械按切片计数，可能保留已被撤销的旧约定、丢掉明确的新约定。
- **需要决定：** 如何区分推断习惯、明确指令、局部例外与后续纠正？个人模式技能、AGENTS.md 和项目规则分别拥有哪类约定，避免重复保存产生冲突？
- **可选方向与推荐：** 可一律设置多次出现门槛，或只对推断习惯使用重复证据门槛。**建议后者**，明确决定按其范围、时间和后续修正处理；对统计得到的习惯保留来源和不确定性，交给用户确认，不从聊天频率推导新增授权，也不自动改写本机记忆。

## D30 Benny 触发模板与执行技能的时间戳字段不一致

- **状态：待讨论。** 类型为上游输入合同不一致。
- **原版要求与来源：** [triage 模板第 13–25 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/automations/benny/templates/triage-automation-prompt.md#L13-L25)与 [reproduce 模板第 13–25 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/automations/benny/templates/reproduce-automation-prompt.md#L13-L25)都传入 `source_channel_id`、`message_ts`、可为空的 `thread_ts`，并指定由新顶层报告触发；但 [triage 第 34–40 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/automations/benny/skills/triage-issue-reports/SKILL.md#L34-L40)和 [reproduce 第 38–43 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/automations/benny/skills/reproduce-and-fix-issues/SKILL.md#L38-L43)要求 `thread_ts` 缺失时读取 `trigger.ts`，并在最终线程时间戳为空时停止。
- **关系与风险：** 按模板字面输入，新顶层消息可有 `message_ts` 而没有 `ts`，执行技能就无法取得它要求的回退字段。安全停止仍避免了发错根消息，但可能让正常报告无法开始。模板是交给内置 automate 改写的材料，当前文本不能证明实际生成器是否另做字段归一化，因此这里确认的是文档合同差异，尚未证明线上触发失败。
- **需要决定：** 实际自动化入口接受哪一个时间戳字段？是否由单一入口统一成不可变的源线程坐标？空值、已有回复和缺失字段的预期结果分别是什么？
- **可选方向与推荐：** 可统一模板字段名，或让入口明确归一化已有字段。**建议**先核实宿主真实事件形态，再选一个由入口负责的规范字段；用顶层消息、线程回复及缺失值验证来源坐标，避免执行 Agent 临时猜测。此处只记录，忠实译文不修正原文。

## D31 Benny 跨 tracker 与 Slack 的去重、补偿和恢复归属

- **状态：待讨论。** 类型为外部副作用与分布式恢复合同。
- **原版要求与来源：** [triage 第 127–146 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/automations/benny/skills/triage-issue-reports/SKILL.md#L127-L146)要求 tracker 适配器能在 Slack 交接失败时取消、关闭或删除本次创建的 issue；源 permalink 已关联 issue 或已有 triage 回复时，不重复发帖或创建。[第 171–181 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/automations/benny/skills/triage-issue-reports/SKILL.md#L171-L181)把补偿能力设为创建前提；[第 226–228 行](https://github.com/cursor/plugins/blob/180939f9e59cc9512e9330649175763e81fad16f/pstack/automations/benny/skills/triage-issue-reports/SKILL.md#L226-L228)要求发帖后读回，未落地则执行并核实补偿，补偿不明仅报运行输出。
- **关系与风险：** 先搜索再创建没有在文本中建立并发排他或平台幂等保证；两个重复投递的运行可能同时查不到 issue。若在建单后、发 verdict 前中断，下一次仅因 permalink 已关联就不发帖，可能留下没有交接结论的状态。发帖请求结果不明或读回暂不可见，也不等于消息确定未落地；此时取消 issue 可能与已发出的链接、已启动的 repro 相矛盾。这些是可构造的时序风险，尚未核实真实平台的投递、查询一致性和去重能力，不声称已发生。
- **需要决定：** 每条源报告的运行身份、串行/去重保证由谁拥有？已建单但未确认交接怎样恢复？什么证据足以判定可以补偿，哪些结果必须保留为未知？同一报告重复运行是否能查到前次写入结果？
- **可选方向与推荐：** 可依赖宿主已有的幂等执行和适配器结果查询，或在确有缺口时补最小的按源报告恢复记录。**建议**先验证并复用已有能力，明确单一协调者、查询与补偿条件；不要把一次未读到消息直接等同确定失败，也不要盲重放或删除结果不明的外部写入。与 D28 同样需要区分失败和未知，但本条专指 tracker/Slack 两个系统之间的交接，不要求预建通用事务平台。

## D32 Bugbot 的 fix、ask 与过期安全发现候选由哪条规则优先

- **状态：待讨论。** 类型为上游分类规则的重叠与授权边界。
- **原版要求与来源：** [bugbot-triage 第 9–13 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/references/bugbot-triage.md:9)把可信的安全、权限、数据等问题列入 `fix`，同时把新颖、高严重性、安全/隐私/数据相关或含糊的问题列入 `ask`；[第 75–84 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/references/bugbot-triage.md:75)进一步要求这些类别默认询问，不因历史 PR 驳回过相似发现就自动跳过。后面的 [Stale security-review finding 第 116–122 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/poteto-mode/references/bugbot-triage.md:116)却给出可跳过的 candidate：当前 tip 已有对应权限/校验 gate 及测试，并排除 helper 对主体无效、检查晚于副作用、主体覆盖缺失等情况，例子包含 HIGH 缺失权限检查。
- **关系与风险：** 后一条有具体当前证据要求，不等同“类似问题曾被人驳回所以都忽略”；但它没有明确是否是 Ask by default 的例外，`fix` 与 `ask` 的重叠也未给出优先级。执行者可能对已证实修好的问题反复请求确认，也可能把仍为 candidate 的条目直接升级为自动关闭安全发现的授权。本机要求在已确认范围内自主修复，同时不替用户决定新的风险接受、权限语义或外部写入。
- **需要决定：** 已有授权和当前证据分别如何决定 `fix`、`dismiss`、`ask`？核实旧 finding 已被修复是否允许直接回复并 resolve，还是高风险类别始终交由用户决定？candidate 只是调查线索，还是已经可执行的规则？
- **可选方向与推荐：** 可把高风险类别全部保留为人工确认，或把“当前 head 已证实修复/反证成立”与“接受尚存风险”分开。**建议后者**，先固定审查与当前 head、核对所指主体、检查顺序及相关测试，再按已有评审写入授权处理已解决事项；真正的风险接受、新语义和证据不明仍需决定。历史 candidate 不单独授予关闭权限，本次未审查真实 PR 或解决任何线程。

## D33 make-bot-ui 是否需要独立网页入口，以及 station 的职责

- **状态：待讨论。** 类型为用户流程、部署位置与执行职责；用户要求先记录，后续再讨论，尚未确认实施。
- **原版要求与来源：** [make-bot-ui 第 4–18 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/make-bot-ui/SKILL.md:4)描述的是用户点击网页，由服务端向 webhook routine 发送 JSON 唤醒 Grok Bot 的入口，不是 Web debug 工具。原版依赖 Cursor 的 `update_state` 创建 routine、[secret-request 第 39–51 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/make-bot-ui/SKILL.md:39)传递 sender key，以及[本机服务第 53–73 行](/Users/yangai/Documents/Codex/2026-11-03/https-github-com-cursor-plugins-tree/outputs/astack/upstream/pstack/skills/make-bot-ui/SKILL.md:53)转发请求；HTTP 200 表示 routine 被唤醒，不代表任务已经执行或验收通过。
- **已确认事实与证据来源：** 用户已确认拥有 Grok Bot，但尚未核实它是否支持原版 Cursor `update_state`、secret-request 和 routine webhook。主 Agent 在后续只读核对中报告：Codex 项目列表存在 station remote 项目；通过 SSH 可达 station，hostname 为 `qb.lan`、系统为 Darwin；`/opt/homebrew/bin/node` 和 `Tailscale.app` 存在；LaunchAgents 目录列有 `com.capitalia.station-review.plist`、`com.capitalia.unity-review.plist`、`com.futurespace.kds.harness-daemon.plist`、`homebrew.mxcl.nginx.plist`。这些是主 Agent 的核对结果，本条记录者未独立重跑。
- **关系与风险：** 上述证据只证明项目记录、主机可达性及文件存在，未证明服务健康、可用 API、审核/验收行为或 Bot 接口兼容；不能据此断言 station 已能接收或执行网页任务。本轮没有读取密钥、写配置或部署。部署位置与页面、任务接收、执行、结果证据的归属仍未确定；访问控制和不确定请求重放另见 D28，station 宿主能力另见 D08。
- **需要决定：** 是否真正需要独立网页入口，还是现有操作方式已足够？若需要，部署在本机、station 还是独立服务器？页面、任务接收、执行及结果证据分别由谁负责？哪些动作可由脚本直接完成，哪些需要 Bot 推理？
- **可选方向与推荐：** 可先复用现有审核/验收入口，也可在明确使用场景后新增独立页面。**主 Agent 的工程建议（未获实施确认）是**先核实并复用 station 现有审核/验收能力，能由脚本完成的动作直接调用；确需推理时再唤醒 Bot，不新增通用平台。网页是否需要及部署位置保留为后续决定，不因记录建议而启动适配或部署。

## 当前证据边界

这是文本审阅与讨论清单，不是运行验证、安装验收或安全认证。讨论清单的文本审阅未执行原文命令，未启动服务、创建 PR、推送、合并、删除数据或修改本机规则，也未遍历其他项目和私人聊天。D33 另记录主 Agent 后续通过项目列表与 SSH 完成的只读主机核对；它证明可达性与文件存在，不证明服务健康或接口可用，未读取密钥、写配置或部署。此处也不覆盖主 Agent 在上一轮已完成的模板检查，见 D18。

完整检查过既有 25 份原文与译文，另完整读取了上文引用的 `comment-sicko` 及七份原则原文；`how`、`why`、`architect`、`arena`、`swarm`、`interrogate` 六份技能与其 17 份附属原文；以及 `in-your-own-words`、`tdd`、`blast-radius`、`benchmark-checklist`、`create-verification-skill`、`maintain-verification-skill` 六份技能与三份 feature-map 示例原文。随后完整读取了剩余 20 份主插件技能及 9 份附属原文，包含个人模式、复盘、形式化验证、Bot UI、状态图、写作和 TypeScript 规范；本批又完整读取固定版本的上游 README、10 篇指南及索引、Claude Code adapter，以及 Benny 说明、三份技能和附属资料，共 25 份原文；最后补读 `poteto-mode/references/bugbot-triage.md` 原文。未对全部新增译文做独立审校。这里的风险是可讨论的触发路径，不代表它们已经在本机造成故障。station、依赖完整性与实际宿主能力均尚未完成可执行性验证。所有推荐仍待讨论，不应因其被记录就反向修改忠实译文。
