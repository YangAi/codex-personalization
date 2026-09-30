---
name: tools-start-add-service
description: "当用户要求把当前项目、开发服务、Slidev deck、本地网页服务、tmux 长驻命令或 managed script 注册到 tools-start / Start 时使用。负责定位并新增或修改 ~/.config/tools-start/services/*.json，判断 managedScript 与 longRunning，保持 command、openUrl、healthCheck.url 等端口相关字段一致，并调用 tools-start 仓库的校验命令确认 service JSON 能被加载。"
---

# tools-start 添加服务

## 目标

把任意项目里的本地开发服务注册到 tools-start / Start。默认编辑用户级配置目录 `~/.config/tools-start/services/*.json`，不要优先修改当前业务项目。

## 快速流程

1. 先定位 tools-start 仓库，默认路径是 `/Users/yangai/FutureSpace/workspaces/tools-start`。如果不存在，先搜索或询问。
2. 确认目标服务信息：`cwd`、启动命令、停止方式、状态检查方式、日志方式、打开 URL、健康检查 URL、端口、是否需要参数。
3. 检查已有配置：

   ```bash
   find "$HOME/.config/tools-start/services" -maxdepth 1 -type f -name '*.json' -print 2>/dev/null | sort
   ```

4. 决定服务类型：
   - 用 `managedScript`：项目已经有稳定的 `start/status/stop/logs/open/watch` 类命令。
   - 用 `longRunning`：只有一个长驻 dev command，需要 tools-start 通过 tmux 托管。
5. 新增或修改 `~/.config/tools-start/services/<service-id>.json`。每个文件只定义一个 service。
6. 如果改了端口，要同时检查并同步命令、`openUrl`、`healthCheck.url`。
7. 验证 JSON 和 loader：

   ```bash
   jq empty "$HOME/.config/tools-start/services/<service-id>.json"
   cargo test service_config::tests --manifest-path /Users/yangai/FutureSpace/workspaces/tools-start/src-tauri/Cargo.toml
   ```

8. 只有用户明确要求启动真实服务时，才执行端到端启动、打开、状态、日志和停止验证。

## 决策规则

- 注册入口是用户级 `~/.config/tools-start/services/*.json`，不是业务项目仓库。
- `kind` 必须和 `runtime.type` 一致。
- 运行状态和健康状态是两个维度；不要把进程运行中当成健康。
- 不要只靠 PID 判断服务身份；`longRunning` 要依赖 tmux session 和 `sessionTemplate`。
- 模板变量只能引用 `params[].name`，例如 `{{target}}`。
- `select` 参数必须有 `options`。
- 未知字段会被 Rust loader 拒绝，不要随意发明字段。
- 真实启动可能会改本机运行状态；如果用户只是要求注册，默认只做静态验证。

## 参考

需要写 service JSON 时读取 `references/service-config.md`。该文件包含当前 schema、`managedScript` / `longRunning` 最小样例和验证命令。
