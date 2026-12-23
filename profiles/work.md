## 当前环境 · Work（公司开发）

公司任务使用工作虚拟机的身份。Multica 默认连接 `board.zenia.cn`，操作前用 `multica auth status` 核对公司站和 ATP 工作区。飞书用本机 `lark-cli` 的工作 Bot，不代用个人身份。

云效仅用于代码管理。Git 走 SSH，仓库和合并请求可用 `yunxiao` MCP 或 `~/.local/bin/atp-yunxiao` 的 Codeup 命令。先从目标仓库远端确认组织与仓库，不依赖组织列表。遇到 401 或 ExpiredToken 时暂停受影响的操作并说明缺少的授权，不自动换账号或借用其他设备的凭据。
