# 代码考古（git + 仓库内资料）

## 此来源包含什么

- commit 历史（消息、日期、作者、diff）
- PR 描述、审查评论和讨论串（通过 `gh`）
- 行内代码注释、TODO、FIXME、弃用说明
- ADR（架构决策记录），如果仓库保存了它们
- 测试：名称和断言常常编码了促成某项改动的边界情况
- 同一批 commit 中修改的关联文件（共同修改信号）
- 仓库中的 CHANGELOG 条目与发布说明
- commit 消息和 PR 正文中的 Issue / 工单 ID

这是与代码直接关联、最可信，也最完整的来源。所有经过仓库的内容都应在这里。

## 如何搜索

扩展初始 commit 列表：

```bash
# 跨重命名追踪历史
git log --follow --oneline -- <file>

# Pickaxe：添加或删除了这段确切文本的 commit
git log -S '<exact_string_from_code>' -- <file>

# 或使用模式：
git log -G '<regex>' -- <file>

# 谁在何时写了每一行
git blame -L <start>,<end> <file>

# 某个 commit 的完整 diff
git show <hash>

# 两个时间点之间影响此文件的 commit
git log <old>..<new> -p -- <file>
```

寻找代码之外的文档：

```bash
# ADR 通常位于 docs/adr/ 或类似目录
rg -l -i 'architecture.decision' --glob '*.md'

# 目标附近的 TODO 和 FIXME
rg -n -C2 '(TODO|FIXME|HACK|XXX|NOTE)' <target_file>

# 相关测试
rg -l '<symbol>' --glob '*test*'
```
