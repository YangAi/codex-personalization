---
name: unslop
description: 去除任何文字中的 AI 痕迹。
disable-model-invocation: true
---

# Unslop

编辑文本以移除 AI 表达模式。扫描下列模式，再改写。保留原意，符合预期语气。

## 要识别并修正的模式

规则编号是其他技能引用的稳定 ID。移除规则后保留编号空缺。

### 内容

3. **肤浅的 -ing 短语。**例如 "highlighting..."、"ensuring..."、"reflecting..."、"showcasing..."、"fostering..."。删除，或用真实来源展开。
5. **模糊归因。**例如 "Experts believe"、"Industry reports suggest"、"Some critics argue"。指出来源，否则删除。

### 语言

7. **AI 常用词。**Additionally、crucial、delve、enduring、enhance、fostering、garner、interplay、intricate、landscape（抽象用法）、pivotal、showcase、tapestry（抽象用法）、testament、underscore、vibrant。换成普通词。
8. **花哨地表达‘是’。**例如 "serves as"、"stands as"、"boasts"、"features"。改说 "is" 或 "has"。
9. **‘不只是 X，更是 Y。’**直接陈述要点。
10. **三项法则。**不要强行将观点凑成三项。按自然数量组织。
11. **轮换同义词。**一段中同时使用 protagonist、main character、central figure、hero。选一个，重复使用。
12. **虚假范围。**使用 "from X to Y"，但 X 和 Y 并不处于有意义的同一尺度。直接列出主题。

### 风格

13. **滥用破折号。**完全避免 em dash，只使用句号或逗号，不用括号、en dash 或连字符替代破折号。意思需要分隔时，结束句子或使用逗号。
14. **滥用冒号。**列表或示例前可以用冒号，不要将其作为句中连接符。"If you're coming from traditional automation: instead of registering event handlers, you describe conditions" 中的冒号没有作用。改写，让观点独立成立，不用对比框架。"Describing when the scheduler should fire works best as plain English." 含义相同，无需依赖标点。
15. **滥用粗体。**不要将每个专有名词或缩写都加粗。
16. **行内标题式列表。**典型痕迹是粗体标签加冒号，重复后文："**Performance:** Performance improved..."。改成叙述。粗体引导语若以句号结束、指出项目，后接真正的新细节，则可以接受，不算痕迹，例如 "**Schema in TypeScript.** Tables live in one file."。
17. **标题式大小写。**改用句式大小写。
18. **装饰性 emoji。**从标题和列表中移除。
19. **弯引号。**使用直引号。

### 聊天痕迹

20. **聊天机器人套话。**例如 "I hope this helps!"、"Let me know if..."、"Of course!"、"Certainly!"、"Found the smoking gun!"。删除。
22. **迎合语气。**例如 "Great question! You're absolutely right!"。直接回答。

### 冗词

23. **填充短语。**"In order to" 改为 "To"，"Due to the fact that" 改为 "Because"，删除 "It is important to note that"。
24. **过度保留。**"could potentially possibly be argued that it might" 改为 "may"。
25. **泛泛结尾。**例如 "The future looks bright."。陈述具体计划或事实。

### 术语堆砌

26. **抽象隐喻名词。**Substrate（base）、wedge、wedge in（add）、vector（way、method）、locus、vantage、nexus、作名词的 primitive、作隐喻的 harness、"API surface" 中的 surface、bedrock、作隐喻的 scaffolding、modality、paradigm、gold-plating（超出任务需要）、作隐喻的 ratchet（使用机制真实名称，或只会收紧的限制）、用于移动代码的 evacuate（move out）、endgame（最后阶段）、north star、flywheel。这些看起来技术性很强，但通常有更普通具体的词。选择具体的词。

### 平实表达

27. **说它做什么，不说感觉如何。**"the database stays close at hand"、"SQL you can read"、"types that follow your schema" 描述的是感觉。修正时说出机制或数字：‘`.toSQL()` 返回实际发送到数据库的字符串’、‘列重命名会导致构建失败’。问这句话让读者做什么或知道什么，再写下来。如果无法重述为具体指令、事实或数字，就删掉。再检查一次：如果原封不动放到另一个项目的文档中也成立，它就没有说明本项目的任何事情，删掉。
28. **缩短或拆分密集句子。**读者需要回头才能理解一句话时，拆成两句，或删除从句。每句一个意思。
29. **主动语态。**优先使用。识别 "is/are/was/were + past participle" 并指出执行者："queries are validated" 改为 "the compiler validates queries"，"the file is parsed by the loader" 改为 "the loader parses the file"。只有执行者未知或确实不重要时，才使用被动语态。
30. **删除副词，或换用更有力的动词。**"runs quickly" 改为 "is fast" 或具体数字，"significantly improves" 改为测得的差值。需要副词支撑弱动词，说明动词选错了。
31. **优先普通词。**"utilize" 和 "leverage" 改为 "use"，"facilitate" 改为 "help"，"numerous" 改为 "many"，"in the event that" 改为 "if"。更花哨的同义词很少更清楚。
32. **刻意造作的文字。**已有直白说法却用隐喻或修饰：格言（"wire it or delete it"）、为效果而写的修辞片段、拟人化代码（"the plan holds it"）、比喻动词（"rides along"、"stands on"）、惯用框架句。"A dial worth turning" 改为 "a parameter worth varying"。直接说出意思。规则 26 处理隐喻名词。
33. **过度压缩。**省略冠词、没有动词的片段、符号化表达和缩写，使读者必须解码而不是阅读。"Parser rejects bad date → exit 2, no write" 改为 "The parser rejects a bad date, exits with code 2, and writes nothing." 写完整句子，保留冠词和动词，将箭头和缩写展开。
