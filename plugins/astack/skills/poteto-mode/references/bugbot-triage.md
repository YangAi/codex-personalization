# Bugbot 分诊

Babysit playbook（`../playbooks/babysit.md`）处理 Bugbot 或审核自动化评论时，使用本参考。目标不是默认忽略 Bugbot，而是不再将每条评论都当成必须修改代码的要求。

## 决策标准

行动前先为每个 Bugbot 讨论串分类：

- `fix`：评论指出了合理的正确性、安全、隐私、数据丢失、身份验证、计费、迁移、幂等性、竞态或已交付行为问题。在最底层的归属 PR 中修复，再用 commit SHA 回复并解决讨论串。
- `dismiss`：评论符合已记录的低风险噪声模式，且当前代码或上下文证明不需要改代码。用简短理由回复并解决讨论串。
- `ask`：评论属于新情况、高严重性、安全、隐私或数据相关问题，或存在歧义。询问用户，不要猜测。

有疑问就问。跳过嘈杂的代码质量评论代价低；漏掉真实数据或安全 bug 则不是。

## 经验模式格式

以后按此格式添加模式：

```markdown
### <short pattern name>

- Confidence: candidate | recurring | strong
- Skip when: <conditions that must be true>
- Do not skip when: <risk boundaries>
- Example signal: <phrases or code context that identify the pattern>
- Source: <PR/comment URL or short historical note>
```

一两个示例使用 `candidate`。多次真实驳回后使用 `recurring`。只有模式狭窄、反复验证且低风险时，才使用 `strong`。

## 可反复跳过的候选模式

### 有意的 UI 或设计系统视觉改动

- Confidence: candidate
- Skip when: PR 描述、截图、设计审核或相邻代码已明确说明视觉改动，而 Bugbot 只是重述共享视觉默认值发生变化。
- Do not skip when: 评论指出了 PR 无意改变的可访问性、焦点可见性、键盘导航、颜色对比度或组件 API 合同问题。
- Example signal: 关于焦点轮廓、按钮尺寸、间距或共享组件视觉默认值的评论，负责人回复“有意如此”或“符合预期”。

### Bugbot 看不到的上层 PR 或栈内用法

- Confidence: candidate
- Skip when: Bugbot 将导出、组件、辅助函数或文件标为未使用，而当前代码托管平台的 PR 列表与 diff、上层 PR diff 或 PR 上下文显示，栈中后续 PR 使用了它。
- Do not skip when: 当前 PR 不属于 stacked PR、符号是公开 API，或无法验证声称的上层用法。
- Example signal: “导出的组件从未使用”，人工回复类似“上层 PR 中会用到”。

### 并行实现期间的临时重复

- Confidence: candidate
- Skip when: PR 有意复制少量代码，让新路径与正在删除、替换或验证的旧路径并存。
- Do not skip when: 重复代码改变了安全、计费、数据访问、API 行为，或长期共享抽象明显能降低风险。
- Example signal: “大量重复”或“重复验证逻辑”，而负责人解释旧路径会被删除，或重复逻辑有意保持局部。

### 已有框架或组件不变量覆盖警告

- Confidence: candidate
- Skip when: 当前 diff 或相邻代码中可见的共享组件、框架合同、类型不变量或单一事实来源，已经保证了所担心的事项。
- Do not skip when: 不变量只是被假设而未被强制，依赖时序，或跨越可能使值分歧的异步、状态边界。
- Example signal: 共享 popover 已强制视口边界，却评论内层 popover 缺少 max-height；或本地已检查值与传入值来自同一来源，却评论可能为空。

### 负责人声明的后续工作或延期整理

- Confidence: candidate
- Skip when: PR 负责人明确说明问题是已知后续工作，当前 PR 没有使行为变差，且评论不涉及高风险区域。
- Do not skip when: Agent 没有负责人意见就自行行动、问题属于中高严重性的产品行为，或延期会让新回归被合并。
- Example signal: “我之后再处理”或“我们最终会删掉它”。

### 自行撤回或明确判为误报的规则评论

- Confidence: recurring
- Skip when: 评论正文或后续 Bugbot 回复明确表示发现已撤回、符合规则或属于误报，且 Agent 能在本地验证相关规则。
- Do not skip when: 唯一证据只是有人对高风险问题说“误报”，没有解释。
- Example signal: 文件命名规则评论的正文已经说明文件符合规则。

## 默认询问

即使以前的 PR 驳回过类似问题，也不要自动跳过以下类别：

- 安全、隐私、身份验证、计费、数据保留、训练数据和权限边界发现。
- 高严重性发现。
- 迁移、schema、幂等性、并发和跨系统行为发现。
- 建议修复很小，并且明确能降低风险、又不改变产品意图的评论。

历史数据显示，人有时会驳回安全或数据流评论。将其视为负责人作出的判断，不要变成全团队跳过规则。

## 近期 Babysit 的候选经验

Babysit 过程中或之后，发现看起来对团队有用但尚不成熟的新经验时，追加在这里。多个 PR 确认模式后，优先将反复出现的候选提升到上面的部分。

### 手工重新实现浏览器原生行为

- Confidence: candidate
- Skip when: 几乎从不跳过。diff 用手工等价实现替换浏览器原生行为时（原生 sticky → JS 定位副本、原生滚动目标 → 转发 wheel/touch 事件、绘制顺序遮挡 → mask/clip-path），Bugbot 针对这类代码的逻辑 bug 发现一直都是真实的。
- Do not skip when: 发现涉及这类代码中的事件转发缺口（wheel deltaMode、触摸平移、边缘 scroll-chaining、tap slop）、mask/clip 与命中测试的分歧，或 observer 与 React 状态之间的时序竞态。默认修复。
- Example signal: “mask 不影响命中测试”“覆盖层阻止滚轮滚动”“忽略 deltaMode”“在 React 应用状态前就于 IntersectionObserver 回调中运行”。
- Source: 一个 sticky 遮挡 PR：六轮 Bugbot，约十八项发现，全部修复，没有驳回。

### 合同测试漂移的主张很容易验证——先运行测试

- Confidence: candidate
- Skip when: 绝不跳过验证本身；只需一条命令。当 PR
  提供了固定协议或文档文字的合同测试（对 SKILL.md 做正则匹配，
  或对文档措辞做快照），而 Bugbot 声称“测试已经
  不再匹配文档”（或反过来）时，在分类前先对 PR 最新版本
  运行该测试。失败以实验证实主张；通过则是
  驳回回复可以使用的具体反证。
- Do not skip when: 不适用——这是验证捷径，不是驳回
  模式。注意，偏向在反复审核中驳回评论的启发式会在这里误判：
  固定文字的测试发生漂移，恰恰是因为前几轮修复编辑了文字。
- Example signal: “合同测试漏掉修复前等待”，而该 PR 较早的
  修复 commit 改写了被固定的段落；对最新版本运行测试，
  恰好在评论引用的断言上失败。
- Source: 一个固定文字的 PR，经过八轮 Bugbot；尽管此前
  每轮都已修复并解决，第七轮的主张仍然真实。

### 同一 PR 后续已经修复的过时安全审核发现

- Confidence: candidate
- Skip when: Agent 安全审核或类似审核声称缺少授权或验证调用，而当前 PR 最新版本已明确包含完全对应的关口及测试，通常是在审核运行之后的加固 commit 中加入的。
- Do not skip when: 被引用的辅助函数对所讨论主体没有作用、检查发生在它要保护的副作用之后，或缺少针对所声称主体的覆盖。
- Example signal: 一项 HIGH“缺少授权检查”发现，但最新版本中已在副作用之前调用完全对应的保护。
- Source: 一个 webhook 端点 PR，其加固 commit 晚于审核运行。

### 扩大有意收窄的错误条件会掩盖真实错误

- Confidence: candidate
- Skip when: 发现要求将狭窄错误条件（特定
  `errno`、错误码或状态类别）扩大成兜底处理，而这种收窄
  表达了真实区别。典型形式是依赖回退，
  仅由 `ENOENT` 触发：“二进制未安装”与
  “命令已运行但失败”是不同情况。对任何非零退出重试，都会将
  合法失败（未找到、身份验证过期、网络问题）交给回退路径重新运行，
  最后报告回退路径的错误，掩盖真正原因。
- Do not skip when: 狭窄条件遗漏了同一类别中的情况
  （例如另一个“二进制不可用”的 errno，如 `EACCES`，或其他传输层
  故障），未处理路径丢失数据或留下部分状态，或者重试
  具有幂等性且仍会暴露原始错误。
- Example signal: “只有 X 因 ENOENT 失败才重试……即使有可用 Y，也从不
  尝试回退”，指向的代码中，回退是为缺失依赖
  而存在，不是为失败操作存在。
- Source: 一个 CLI 重命名 PR，其回退针对缺失二进制，
  而不是命令失败。
