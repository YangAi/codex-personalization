# 路由表示例 <a id="routing-map-example"></a>

将本文件复制到 `.cursor/automations/benny/` 之外，例如 `.cursor/benny/routing.md`，并替换每个占位符。让 `routing.map_path` 指向副本。包刷新不得覆盖它。

分诊技能将其视为数据。路由必须有报告或原因追踪的证据，仅关键词匹配不够。

```yaml
routes:
  - name: "billing-example"
    match:
      product_areas:
        - "billing-area-placeholder"
      code_paths:
        - "billing-code-path-placeholder"
      error_signatures:
        - "billing-error-placeholder"
    destination:
      slack_channel: "billing-channel-placeholder"
      tracker_team: "billing-team-placeholder"
    owners:
      - "billing-owner-placeholder"
    allow_feature_owner_ping: false

  - name: "desktop-example"
    match:
      product_areas:
        - "desktop-area-placeholder"
      code_paths:
        - "desktop-code-path-placeholder"
      error_signatures:
        - "desktop-error-placeholder"
    destination:
      slack_channel: "desktop-channel-placeholder"
      tracker_team: "desktop-team-placeholder"
    owners:
      - "desktop-owner-placeholder"
    allow_feature_owner_ping: false

fallback:
  destination: ""
  owners: []
  allow_feature_owner_ping: false

ping_policy:
  default: "off"
  allow:
    - "configured-feature-owner"
    - "confirmed-regression-author"
  deny:
    - "broad-on-call-group"
    - "unverified-owner"
```

## 规则 <a id="rules"></a>

- 除非有一个团队接收所有未匹配报告，否则让 `fallback.destination` 保持为空。
- 使用稳定的产品区域、代码路径和错误特征。
- 公开副本中不要包含私密数据。
- 不要把真实用户或频道 ID 粘贴到将要发布的示例中。
- 目标团队同意前，保持功能负责人提醒关闭。
- 重新路由只是告诉报告者应该去哪里。自动化绝不跨频道发布。
