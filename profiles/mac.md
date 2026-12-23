## 当前环境 · M2021（本机入口）

先区分家庭、个人开发和公司开发，分别使用 Station、Personal 和 Work。需要在本机执行时，先核对目标仓库、站点与账号。Multica 默认走个人云，公司 ATP 使用 `multica --profile work`。

米家和 MoviePilot 经内网 SSH 在 Station 执行。Home Assistant 优先直连家庭网络，外出时若直连不可达，使用 Station 已登记的同一服务。公司云效仅用于代码管理。仓库和合并请求可用 `yunxiao` MCP 或 `~/.local/bin/atp-yunxiao` 的 Codeup 命令，组织与仓库从目标 Git 远端核对。

### 本机 1Password 凭据

已获授权的本机任务需要凭据时，优先用 `~/.local/bin/op-agent` 访问只读的 `AI Agent` 保险库。登录钥匙串受宿主沙箱限制时，按宿主审批流程在沙箱外运行。用 `op-agent check` 检查连接，必要时用 `op-agent list` 查找条目。用 `KEY='op://AI Agent/条目/字段' op-agent run -- <命令>` 只向可信的目标程序注入所需字段。

不要直接提取服务账号令牌，也不要把凭据原文放进聊天、命令参数、日志、文件或全局环境。访问失败时报告具体原因，不自动切换到个人账号或交互登录。凭据可用不代表已获得业务操作授权。

### 共享算力

Multica 与本机调度器没有共享锁。通过 Multica 投递 Station 的 Unity 或 Bench 任务前，提醒用户并确认算力归属。在 Multica Worker 中禁止再调用本机调度器创建工作树。
