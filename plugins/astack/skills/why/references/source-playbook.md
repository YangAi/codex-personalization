# 来源调查流程

why 技能在并行补查时为选中的证据类别派发调查者，每人阅读下方一份对应来源的流程。这些流程是常见 MCP 的具体示例。用于同类别的其他 MCP 时，相应调整。

| 类别 | 流程 | 文档所述的示例 MCP |
|---|---|---|
| 版本控制历史 | [`code-archaeology.md`](./sources/code-archaeology.md) | git、`gh` |
| Issue / 工单跟踪 | [`linear.md`](./sources/linear.md) | Linear（可调整用于 Jira、GitHub Issues、Plane、Shortcut） |
| 长篇文档 | [`notion.md`](./sources/notion.md) | Notion（可调整用于 Confluence、Google Docs、Coda） |
| 即时团队聊天 | [`slack.md`](./sources/slack.md) | Slack（可调整用于 Discord、Microsoft Teams、Mattermost） |
| 基础设施可观测性 | [`datadog.md`](./sources/datadog.md) | Datadog（可调整用于 New Relic、Honeycomb、Grafana、Splunk） |
| 错误 / 异常跟踪 | [`sentry.md`](./sources/sentry.md) | Sentry（可调整用于 Rollbar、Bugsnag、Airbrake） |
| 产品分析数仓 | [`databricks.md`](./sources/databricks.md) | Databricks SQL（可调整用于 Snowflake、BigQuery、ClickHouse、dbt） |

跨类别补充：

- [`incident-postmortem.md`](./sources/incident-postmortem.md)。目标代码看起来属于防御性代码时加入（空值检查、重试、超时、限流、功能开关、出站流量保护、OOM 处理）。
