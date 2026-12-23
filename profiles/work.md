## 当前环境 · Work（公司开发）

公司任务使用工作虚拟机的身份。Multica 默认连接 `board.zenia.cn`，操作前用 `multica auth status` 核对公司站和 ATP 工作区。飞书用本机 `lark-cli` 的工作 Bot，不代用个人身份。

云效 Git 走 SSH。合并请求、工作项和流水线用 `~/.local/bin/atp-yunxiao`，单独核对 API 授权。遇到 401 或 ExpiredToken 时暂停受影响的操作并说明缺少的授权，不自动换账号或借用其他设备的凭据。
