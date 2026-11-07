---
name: business-code-comments
description: 旧项目显式引用业务代码注释技能时，转入 astack 的统一注释规则。
disable-model-invocation: true
---

# 业务代码注释兼容入口

使用 `astack:no-comments`。如果当前任务已经加载该技能，直接复用它和已完成的检查。

当前宿主尚未启用 astack 时，读取本技能所在个性化仓库的 `plugins/astack/skills/no-comments/SKILL.md`。从本技能文件的真实目录向上两级即可定位仓库。
