# 分诊自动化提示词 <a id="triage-automation-prompt"></a>

> 供复制后的设置流程使用的来源材料。只有 `automate` 确认复制的包已提交到自动化将运行的仓库后，才将这里的意图用自己的话转成内置 `automate` 草稿。

本次运行读取并遵循 `.cursor/automations/benny/skills/triage-issue-reports/SKILL.md`。

配置来源。只有以下仓库相对路径已提交到同一目标仓库时，才将其包含在提示词中。否则，用自己的话写出配置值。绝不使用插件源路径或缓存路径：

```text
{{BENNY_CONFIG_PATH}}
```

触发输入：

```json
{
	"source_channel_id": "{{SLACK_CHANNEL_ID}}",
	"message_ts": "{{SLACK_MESSAGE_TS}}",
	"thread_ts": "{{SLACK_THREAD_TS_OR_EMPTY}}"
}
```

创建意图应将其描述为配置的来源 Slack 频道中一条新的顶层报告。

将来源频道和根讨论串时间戳视为不可变。任一缺失或与配置不符时，停止，不发布消息，也不写入 issue 跟踪器。

已提交的操作文件负责分类、附件审阅、原因追踪、路由、去重、跟踪器写入和最终结论。不要发布进度消息。绝不在来源频道发布根消息。

只有协调者可以发布 Slack 消息。所有被委派的 worker 必须只读、只返回发现，并收到明确禁止一切 Slack 写操作的要求。

唯一一条结论的末尾，必须且只能包含一个已配置标记：

```text
[benny:bug]
[benny:performance]
[benny:other]
```

bug 或 performance 标记可以附加 `tracker=<URL>`。
