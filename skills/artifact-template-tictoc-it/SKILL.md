---
name: artifact-template-tictoc-it
description: "Create a presentation using the TICTOC IT 项目汇报基座 template and its retained reference file. Use when the user selects this template, names TICTOC IT 项目汇报基座, or explicitly invokes $artifact-template-tictoc-it. 快速生成兼顾管理决策与技术执行证据的 IT 项目汇报，包含状态、Gantt、RAID、决策、预算、KPI、架构、流程、目标、能力演进、建设模式、范围边界、TCO、治理、切换门禁、高密度附录、三种内容卡片和可编辑组件。"
---

# TICTOC IT 项目汇报基座

Create a presentation from this template. Keep the reference file unchanged.

## Workflow

1. Read `artifact-template.json` and resolve its paths relative to this skill directory.
2. Load [@presentations](plugin://presentations@openai-primary-runtime) and invoke its reference/template workflow with the retained file.
3. Treat the user's prompt and available sources as the content input. Do not invent facts merely to fill a template slot.
4. Clone or import the reference instead of replacing its visual system with generic defaults.
5. Render and verify the finished presentation, then return the final artifact.

## Layout routing

- Management core: cover, agenda, executive summary, project health, key message, evidence, progress, decision request, budget/resources and KPI.
- Delivery control: Gantt, RAID, standard table, RAG, RACI, decision log, process flow, cutover readiness, release gates and a readable 8–12 row appendix register.
- Strategy and investment: project objectives, capability evolution, build-model evaluation, scope/sourcing boundary, TCO/payback and governance organization.
- Technical evidence: current/future comparison, architecture, screenshots, editable charts and architecture/status primitives.
- Reusable content components: ordered block cards, unordered block cards, and decision/KPI highlight cards.

Choose only the layouts that serve the source content. Do not fill every reference slide. Speaker notes on each reference slide define its semantic contract, capacity and overflow rule.

## Fidelity

Preserve source slides, layouts, masters, typography, geometry, images, charts, tables, and recurring slide chrome.

User instructions control requested content and explicit deviations. The retained reference controls layout and formatting where the user has not requested a change.
