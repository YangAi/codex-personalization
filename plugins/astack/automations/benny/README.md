# benny

benny 为 Slack 问题报告提供两个 Cursor 自动化。一个为每条报告分诊，另一个复现已确认的 bug，并可能准备一项小型 Draft 修复。

本目录中的文件是尚未启用的设置与自动化源文件，不会显示为 slash 技能。

## 设置 <a id="set-it-up"></a>

1. 让 Cursor 读取 [`FOR_AGENTS.md`](./FOR_AGENTS.md)，并指定目标仓库。
2. 让设置流程将整个目录合并到目标位置 `.cursor/automations/benny/`。必须保留目标独有文件，并检查冲突，不能覆盖本地修改。
3. 让设置流程在目标仓库的 `.cursor/settings.json` 中启用 pstack，以提供共享依赖：

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

4. 将用户拥有的配置保存在复制的包之外，例如 `.cursor/benny/`。调整 [`configuration.example.yaml`](./templates/configuration.example.yaml) 和 [`feature-map.example.md`](./skills/reproduce-and-fix-issues/references/feature-map.example.md)。
5. 启用任一自动化前，提交 `.cursor/settings.json`、`.cursor/automations/benny/` 及所有不含密钥的配置。
6. 审核每个新自动化的草稿，或在编辑器中更新已有自动化。随后发送一条无害测试报告，验证向来源频道发布的每条消息都留在原始讨论串内。
