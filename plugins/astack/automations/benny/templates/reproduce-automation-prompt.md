# 复现自动化提示词 <a id="reproduce-automation-prompt"></a>

> 供复制后的设置流程使用的来源材料。只有 `automate` 确认复制的包已提交到自动化将运行的仓库后，才将这里的意图用自己的话转成内置 `automate` 草稿。

本次运行读取并遵循 `.cursor/automations/benny/skills/reproduce-and-fix-issues/SKILL.md`。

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

创建意图应将其描述为配置的来源 Slack 频道中一条新的顶层报告。应包含配置的仓库、默认分支、issue 跟踪器、控制适配器、功能地图及 Draft pull request 能力。

将来源频道和根讨论串时间戳视为不可变。任一缺失或与配置不符时，停止，不发布消息。

在这个确切讨论串中，等待来自配置的分诊身份的已配置分诊标记。只有 `[benny:bug]` 或 `[benny:performance]` 才继续。

尝试复现前，必须具备配置的控制适配技能。通过真实 UI 将具有区分力的确切症状复现两次。验证已有 pull request 或 commit，不在其上另写修复。只有确认复现并通过操作文件的修复关口后，才尝试有边界的修复。

只有协调者可以发布 Slack 消息。每条子任务提示词必须禁止 `SendSlackMessage`、`PostToSlack`、`chat.postMessage` 以及其他所有 Slack 写操作。子任务只返回发现。

绝不在来源频道发布根消息。
