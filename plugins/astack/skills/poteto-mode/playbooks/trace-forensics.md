### Trace forensics

**你负责根据产物作出诊断。**

它不同于对运行中进程插桩的 **Runtime forensics**。这里的采集结果已经存在。产物是固定数据集，读取它，不要重新运行采集。保持工具通用：cpuprofile 和 `.json.gz` 使用 DevTools 或 Trace 解析器，spindump 使用文本编辑器，heapsnapshot 使用你的 Heap 工具。

1. 识别格式，用正确的工具加载。用 Subagent 解析大型产物，见 **principle-guard-the-context-window** 技能，在主线程保留提炼后的发现。按 Subagent 一节，为每个 Subagent 选择适合任务的推理档位以及快速或标准速度。
2. 将原始产物转换为可查询的形式。把 Trace 或 Heap Snapshot 导入 sqlite，每个采样、调用帧或节点占一行。先取得可查询的结构，再开始读取分析。
3. 缩小范围，定位原因。查询耗时最多的调用帧，沿调用树找到热点路径。对泄漏，沿 Retainer Chain 从泄漏对象追踪到 GC Root。对 spindump，找出持续占用 CPU 或被阻塞的线程，以及其等待原因。
4. 归因到源码。利用产物自身的符号，将热点调用帧映射到文件、符号和行号。没有源码映射的调用帧还不能算诊断。解析符号，或者明确说明产物没有携带它们。
5. 如果有成对的采集结果，对比前后产物以确认。否则，将发现标为产物所能支持的最强假设，而不是已确认原因。
6. 交付带证据引用的诊断，除非被要求，否则不修复。原因明确后转到 Bug fix 或 Perf issue。吞吐检查点保持一行：`throughput checkpoint: n/a, read-only forensics`。

**回复：** 产物及其格式、提炼后的发现、源码位置、产物路径，以及是否经过成对采集结果确认。
