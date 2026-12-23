---
title: Graphify
repo: Graphify-Labs/graphify
license: Apache-2.0 / MIT
language: Python
gh_stars: 164062
pushed: 2026-12-20
added: 2026-12-23
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: uv tool install graphifyy（或 pipx）+ graphify install 后在智能体里 /graphify . 即可建图，官方称 30 秒上手，需 Python 3.11.5–3.14 与 uv/pipx
why_alive: 最近一次提交于 2026-12-20（v0.9.132 发布当天），发版频繁
why_docs: README 与 docs.graphify.com 提供快速开始、CLI 参考、查询指南、配置与排障全套文档
why_release: 当前版本 v0.9.132，有正式 Release 且版本号遵循语义化版本
why_demo: README 含对真实代码库（FastAPI）的完整 query/path/explain 输出示例与交互图演示，仓库 tests/ 与 worked/ 可直接跑
one_liner: 把整个代码库（代码、文档、SQL、PDF）变成可查询的知识图谱，让智能体查图而不是翻文件。
tags: 知识图谱, 代码分析, Agent, Skill
---
## 解决的问题

接手陌生代码库、追一条调用链或改一个共享组件时，靠文件搜索与逐个读文件既慢又容易漏上下文。Graphify 把代码、文档、SQL 架构、配置甚至 PDF 一起映射成一张可查询的知识图谱：代码经 tree-sitter AST 本地确定性解析（约 40 种语言），跨文件 calls/imports/inherits 边被解析出来，每条边标注 EXTRACTED（源码明示）还是 INFERRED（推断得出）；产物是浏览器里可点可搜的 graph.html、要点报告 GRAPH_REPORT.md 与完整的 graph.json。智能体此后用 query/path/explain 查图而不是反复 grep，跨会话复用同一张图。没有向量库——遍历的是真实的图结构。

## 评分依据

- **开箱即用**：`uv tool install graphifyy`（或 pipx）加 `graphify install` 后，在智能体里运行 `/graphify .` 即可建图，官方称 30 秒上手；需 Python 3.11.5–3.14 与 uv/pipx。
- **维护活跃**：最近一次提交于 2026-12-20（v0.9.132 发布当天），发版频繁。
- **文档充分**：README 与 docs.graphify.com 提供快速开始、CLI 参考、查询指南、配置与排障全套文档。
- **版本规范**：当前版本 v0.9.132，有正式 Release 且版本号遵循语义化版本。
- **有示例**：README 含对真实代码库（FastAPI）的完整 query/path/explain 输出示例与交互图演示，仓库 tests/ 与 worked/ 可直接跑验证。

## 注意事项

代码部分纯本地解析、不经 LLM；文档/PDF/图片的语义层则需要宿主智能体模型或自配 API key（Gemini、Kimi、Claude、DeepSeek、Ollama、AWS 等，自动探测会打印所用变量名，也可用 GRAPHIFY_BACKEND=none 只建代码图）。查询会被记日志到 ~/.cache/graphify-queries.log（可经环境变量关闭），介意数据留痕时先看隐私一节。跨 AST 缓存 schema 的升级后，相关输入会在首次构建时重新提取。本条评的是开源 CLI/skill 本体；同名托管服务 Graphify（app.graphify.com，always-on 持续建图）是另行注册的商业服务，勿混淆。

## 不适用场景

- 数据驻留要求极高、且不接受任何语义层外发的场景（可用 backend=none 只索引代码）。
- 没有 Python/uv 环境、只要一次性问答而不建持久图的场景。
- 需要开箱即用的跨仓库常驻图谱（属于其托管服务范畴）。
