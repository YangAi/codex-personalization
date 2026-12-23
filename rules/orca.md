## Orca 对话技能

用当前设备的 Orca CLI 执行 `skills get <名称>`，读取与当前版本匹配的完整指南。优先使用本次会话的 `"$ORCA_CLI_COMMAND"`，未提供时 macOS 用 `/Applications/Orca.app/Contents/Resources/bin/orca`，Linux 用 `orca-ide`。不执行 Linux 的裸 `orca`。

- `orca-cli` 管理 Orca 工作区、终端、会话和内置浏览器。
- `orchestration` 在已获授权时编排 Orca 工作代理和收集结果。
- `orca-computer-use` 仅在需要操作可见桌面时读取。先确认实际控制的设备、平台支持和授权。

只读所需项，不安装到用户或项目技能目录。指南不改变现有权限、派工和确认规则。入口不可用时说明影响。
