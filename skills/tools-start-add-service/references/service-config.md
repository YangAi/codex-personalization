# tools-start service config reference

## 配置位置

真实注册文件放在：

```text
~/.config/tools-start/services/*.json
```

tools-start 仓库默认在：

```text
/Users/yangai/FutureSpace/workspaces/tools-start
```

仓库里的 `examples/services/*.json` 是样例，不是 Start 实际读取的注册目录。

## 顶层字段

```json
{
  "id": "service-id",
  "name": "Service Name",
  "description": "optional description",
  "cwd": "/absolute/project/path",
  "kind": "managedScript",
  "params": [],
  "runtime": {},
  "openUrl": "http://127.0.0.1:3000/",
  "preStart": [],
  "healthCheck": {
    "type": "http",
    "url": "http://127.0.0.1:3000/",
    "intervalMs": 5000,
    "timeoutMs": 2000
  }
}
```

Rules:

- `id`, `name`, `cwd`, `kind`, and `runtime` are required.
- `kind` must match `runtime.type`.
- Unknown fields are rejected.
- `openUrl`, `healthCheck.url`, `runtime.*`, `cwd`, `preStart[].path`, and `preStart[].value` may use `{{paramName}}` templates.
- Every template name must exist in `params[].name`.

## params

Supported parameter types:

```json
{
  "name": "target",
  "label": "目标",
  "type": "select",
  "default": "game-client",
  "required": true,
  "options": [
    {
      "label": "Game Client",
      "value": "game-client"
    }
  ]
}
```

Rules:

- `name`, `label`, and `type` are required.
- `type` is one of `string`, `number`, `boolean`, `select`.
- `select` must define non-empty `options`.
- Parameter names must be unique inside a service.

## managedScript

Use this when the target project already has stable management commands.

```json
{
  "id": "example-managed",
  "name": "Example Managed",
  "description": "Example managed script service",
  "cwd": "/absolute/project/path",
  "kind": "managedScript",
  "params": [
    {
      "name": "target",
      "label": "目标",
      "type": "select",
      "default": "web",
      "required": true,
      "options": [
        {
          "label": "Web",
          "value": "web"
        }
      ]
    }
  ],
  "runtime": {
    "type": "managedScript",
    "start": "pnpm run dev:up -- {{target}}",
    "status": "pnpm run dev:status",
    "stop": "pnpm run dev:down -- {{target}}",
    "logs": "pnpm run dev:logs -- {{target}} --tail=300",
    "open": "pnpm run dev:open -- {{target}}",
    "watch": "pnpm run dev:watch -- {{target}}"
  },
  "healthCheck": {
    "type": "http",
    "url": "http://127.0.0.1:5173/",
    "intervalMs": 5000,
    "timeoutMs": 2000
  }
}
```

Required runtime fields: `start`, `status`, `stop`, `logs`.

Optional runtime fields: `open`, `watch`.

## longRunning

Use this when tools-start should create and own a tmux session for a long-running command.

```json
{
  "id": "example-long-running",
  "name": "Example Long Running",
  "description": "Example tmux-managed service",
  "cwd": "/absolute/project/path",
  "kind": "longRunning",
  "params": [
    {
      "name": "port",
      "label": "端口",
      "type": "number",
      "default": 3031,
      "required": true
    }
  ],
  "runtime": {
    "type": "longRunning",
    "command": "pnpm dev -- --host 127.0.0.1 --port {{port}}",
    "sessionTemplate": "start-example-{{port}}",
    "exclusiveSessionPrefix": "start-example-"
  },
  "openUrl": "http://127.0.0.1:{{port}}/",
  "healthCheck": {
    "type": "http",
    "url": "http://127.0.0.1:{{port}}/",
    "intervalMs": 5000,
    "timeoutMs": 2000
  }
}
```

Required runtime fields: `command`, `sessionTemplate`.

Optional runtime fields: `stopCommand`, `exclusiveSessionPrefix`.

## preStart writeJsonFile

Use `preStart` only when startup requires writing a local runtime selection file before the command starts.

```json
{
  "type": "writeJsonFile",
  "path": "/absolute/project/path/.debug-runtime/selection.json",
  "skipWhenParamsEqualDefaults": false,
  "value": {
    "storeCode": "{{storeCode}}"
  }
}
```

## Validation

Validate the edited service file:

```bash
jq empty "$HOME/.config/tools-start/services/<service-id>.json"
```

Validate the tools-start loader:

```bash
cargo test service_config::tests --manifest-path /Users/yangai/FutureSpace/workspaces/tools-start/src-tauri/Cargo.toml
```

For repo-wide frontend or Tauri edits, use the repository validation from `AGENTS.md`:

```bash
cd /Users/yangai/FutureSpace/workspaces/tools-start
pnpm typecheck
pnpm build
pnpm tauri info
```
