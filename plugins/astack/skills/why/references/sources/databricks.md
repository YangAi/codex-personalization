# Databricks 分析与系统表

## 此来源包含什么

Databricks 是产品分析、数据管道和数仓遥测层，与 Datadog 互补。Datadog 提供*基础设施 / 运行时*视角，Databricks 提供*产品 / 数据*视角（用户做了什么、运行了哪些实验、功能使用如何变化、某个阈值常量来自哪里）。

- **产品分析事件。**`your_warehouse.events.analytics_track_event`（原始表），以及 `<your_analytics_db>.<schema>.<table>` 中按事件划分、已类型化并去重的 dbt 模型。用户行为包括功能调用、点击、接受 / 拒绝、提交、客户端上报错误。
- **用量与计费事件。**`your_warehouse.events.usage_event` / `<your_analytics_db>.<schema>.stg_usage_events`、`your_warehouse.events.raw_model_event` / `<your_analytics_db>.<schema>.stg_raw_model_events`。用于调查由成本或规模驱动的决策。
- **实验 / 功能开关数据。**曝光与结果表。**schema 因公司而异。**不要假定名称，先用 `SHOW TABLES` 探查。
- **系统表。**`system.query.history`、`system.compute.warehouses`、`system.billing.*`、`system.access.audit`。回答‘这个查询代价高吗？’、‘运行频率多高？’、‘数仓负载何时突增？’。
- **dbt 血缘。**`<your_analytics_db>.<schema>` 中的模型揭示哪些管道依赖某张表 / 某个字段。上游改动经常促成消费方代码变化。
- **Databricks notebook。**工程师在修改代码前写的探索分析。**无法通过 SQL MCP 查询。**如果怀疑理由保存在 notebook 中，将它记为缺口。

## 如何搜索

使用 Databricks SQL MCP。主要工具：`execute_sql_read_only`。如果返回 `statement_id`，使用 `poll_sql_result` 轮询，不要重新运行查询。

**先了解结构，再查询。**schema 因公司而异。相信表名之前，先探查：

```sql
SHOW TABLES IN <your_analytics_db>.<schema> LIKE '*<keyword>*';
DESCRIBE TABLE <your_analytics_db>.<schema>.stg_<event>;
```

**每个查询都限定时间。**这些表很大，无约束扫描会超时。对 `_timestamp`（事件）或 `start_time`（`system.query.history`）过滤，使用涵盖上线日期的窗口，通常前后各约 30 天；只有充分理由才扩大。

**优先使用已类型化的 dbt 模型，而非原始表。**`<your_analytics_db>.<schema>.<table>` 已去重、类型化，并采用 liquid clustering。`your_warehouse.events.analytics_track_event` 有重复数据和未类型化的 `properties_json`。模型名模式为 `stg_<source>_<event_name_with_underscores>`，其中 `<source>` 是 `app`、`backend`、`website` 或 `cli`。仅凭模式无法确定名称时，用 `SHOW TABLES` 确认准确模型名。只有尚无 dbt 模型，或需要 dbt 刷新延迟窗口内的事件时，才退回原始表。

**已类型化 dbt 模型的列约定**（了解这些可省去一次 `DESCRIBE` 往返）：

- `_timestamp`、`_id`、`_auth_id`、`_request_id`、`event_name`。每个模型的标准列
- `properties_<name>`。已类型化、使用下划线命名的事件属性（`properties_entrypoint`、`properties_size_bytes` 等）
- `context_team_id`、`context_client_version`、`context_country`、`context_client_os`。预先提取的客户端上下文

### 通常有效的调查模式

选择与目标匹配的表和列组合：

1. **事件使用轨迹。**统计 PR 合并前后各 30 天窗口内，相关 `stg_*` 模型的每日数量。合并后一两天内从零跃升到稳定量级，是该 PR 上线功能的有力旁证。衰减到零则暗示弃用或删除。
2. **保护措施 / 防御性检查的来源。**查看 PR *之前* 14 天内相关 `properties_<name>` 列的分布（中位数 / p99 / 最大值）。p99 与目标阈值常量一致，暗示这个数字可能依据数据选取。
3. **实验 / 功能开关查询。**用 `SHOW TABLES ... LIKE '*experiment*'` 找到曝光表，再获取 PR 日期附近相关开关键按实验变体划分的曝光数量。
4. **迁移、回填或性能重写的查询历史证据。**查询 `system.query.history`，以 `statement_text ILIKE '%<table_or_symbol>%'` 和较窄的 `start_time` 窗口过滤，找出很可能促成改动的高成本查询（按 `total_duration_ms` 排序，或聚合 `SUM(read_bytes)`、`COUNT(*)`）。
5. **dbt 血缘。**如果目标读取或写入某个 `<your_analytics_db>.<schema>` 模型，该模型自身在本仓库中的 git 历史常有理由。将线索交给 git 调查者，不要自己继续追踪。

## 这里的好证据是什么样

除上述模式之外：

- 防御性代码 PR 后几天，某类错误事件计数降到接近零，暗示 PR 解决了该类错误
- 曝光表某行记录了目标功能开关键，并在 PR 上线日期附近附有‘已上线’/‘已结束’决策

## 常见陷阱

- **有埋点 ≠ 有因果。**事件存在只说明有人认为值得记录，并不说明目标代码*因为*它而存在。声称因果关系前，结合 git 调查者提供的 PR / commit 引用。
- **未被察觉的埋点变化。**事件量阶跃可能意味着开始记录新事件，而非用户行为变化。在将增长解读为功能上线信号前，检查同一窗口内的埋点 PR。
- **schema 漂移。**事件属性会演变。今天 dbt 模型上的列，在目标代码编写时可能不存在。较老数据可能只在原始 `properties_json` 中包含该属性。
- **dbt 刷新延迟。**`<your_analytics_db>.<schema>.*` 按计划重建（常为每小时 / 每天）。查询最近几小时事件时，退回 `your_warehouse.events.*`，并按 `_id` 去重。
- **公司特有的表。**实验、功能开关、计费和用量表各不相同。尚未确认表存在就报告其查询结果，是典型失败模式。先用 `SHOW TABLES` / `DESCRIBE TABLE` 探查。
- **保留期限断层。**相关窗口早于表的保留期限或 dbt 模型创建日期时，那是*缺口*，不是空结果。明确说明，避免综合者将‘没有结果’理解为‘没有活动’。
- **notebook 无法查询。**SQL MCP 看不到 Databricks notebook。如果怀疑理由在其中，返回一个缺口。

## 返回什么

对于每项相关发现：
- 类型（产品事件 / 实验曝光 / 用量或计费事件 / 系统表行 / dbt 模型）
- 完全限定表名及实际执行的准确查询
- 查询的时间窗口
- 精简数字摘要（数量、百分位、首次 / 最后出现的时间戳）。**不要倾倒原始行。**
- 与目标上线日期的时间关联（例如‘首行出现于 2024-08-15，PR #49074 合并于 2024-08-14’）
- 相关性与强度：直接 / 旁证 / 弱
