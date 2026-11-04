# Sentry 错误历史

## 如何搜索

使用 Sentry MCP。

1. **了解位置。**如果不知道项目 slug 和组织：

   ```
   find_organizations
   find_projects
   ```

2. **搜索与目标相关的 issue。**

   ```
   search_issues （自然语言，例如‘PaymentService 超时错误’、‘uploadFile 中未处理的异常’）
   ```

   根据目标处理的异常类名、函数或类名、检查的错误消息字符串及文件路径构建查询。

3. **按 release 和时间窗口缩小范围。**

   ```
   search_issue_events （按 release、时间、环境、trace ID、标签过滤）
   get_issue_tag_values （查看某个 issue 在版本、用户、环境之间的分布）
   ```

   对可疑 issue，检查**首次出现**和**最后出现**（停止时间是否与目标上线日期吻合？）、**受影响的 release**（哪些出现过，哪个是修复版本？），以及**频率轨迹**（是否先突增、后解决？）。

4. **获取完整事件以了解上下文。**

   ```
   get_sentry_resource （传入 Sentry URL 或 type+ID）
   ```

   堆栈是否经过目标代码？标签和 breadcrumbs 是否匹配目标所防范的条件？

5. **检查目标附近上线的 release。**

   ```
   find_releases （目标 commit 日期附近）
   ```

   将 release 版本与 PR 合并日期交叉核对。

6. **谨慎少用 Seer。**

   ```
   analyze_issue_with_seer
   ```

   Seer 的 AI 根因分析用于生成假设。将它视为推断，而不是权威。实际事件和堆栈才是一手证据。

## 返回什么

对于每个相关 issue：
- Issue ID 和标题
- 项目和组织
- 首次 / 最后出现的时间戳
- 事件数量（及已知的采样率）
- 受影响的 release
- 展示与目标相关性的代表性堆栈片段（逐字摘录，不是摘要）
- 首次 / 最后出现时间与目标上线日期的关联
- issue 链接
- 任何作者评论或解决说明
