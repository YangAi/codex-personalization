# 事故与复盘背景

- **Linear**：查找带 `incident`、`sev-*`、`postmortem-action-item`、`reliability` 标签的工单
- **Slack**：搜索目标代码添加日期附近的 `#sev-*` 和 `#incident-*` 频道
- **Git**：消息类似‘修复事故’、‘添加防御性检查’，或‘回退’之后又有‘以……重新应用’的 commit，都是强信号
