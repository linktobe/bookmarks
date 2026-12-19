---
title: Signal Brief（信号简报）
repo: ChengTang1205/signal-brief
license: MIT
language: Python
gh_stars: 24
pushed: 2026-12-19
added: 2026-12-19
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 可直接用 Python 运行内置验证示例，无需 API Key；也可打开在线演示站查看成品
why_alive: 最近一次提交于 2026-12-19
why_docs: README 提供 Python 快速验证、部署到 GitHub Actions/Pages、n8n 集成与去重接口说明
why_release: 有版本化 Release（如 v1.4.1、dedup-v0.1.0）
why_demo: 仓库内含可运行示例与测试，另有在线演示、去重 Playground 与 RSS/页面成品
one_liner: 双语新闻聚合与去重工具，把中英文 RSS 里同一事件的报道合并成一组并生成简报
tags: RSS, 新闻, 聚合, 自动化
---
## 解决的问题

同一条新闻常被多家中英文媒体重复报道，手工刷信息流会反复看到同一事件。Signal Brief 从 RSS 抓取条目，按事件对中英文报道去重分组，输出可浏览的简报/故事页（也支持 GitHub Actions 定时生成静态站），并提供 Python 去重接口与 MCP/ n8n 集成。

## 评分依据

- **开箱即用**：`git clone` 后可直接运行 `python3 -m examples.verify_groups` 验证去重效果，无需 API Key；也可直接访问在线演示站。
- **维护活跃**：最近一次提交于 2026-12-19。
- **文档充分**：README 与 docs 提供 Python 用法、GitHub Actions 自托管、n8n 工作流、数据源配置等说明。
- **版本规范**：仓库发布了版本化 Release（如 v1.4.1、dedup-v0.1.0）。
- **有示例**：内置 `examples/` 可运行示例与测试用例，另有在线演示/Playground/RSS 成品。

## 注意事项

默认静态站与基础去重可零密钥运行；若启用 AI 精选/翻译等增强功能需自行配置对应模型密钥。抓取的新闻内容版权归原媒体所有，部署与复用时注意来源与授权。

## 不适用场景

- 需要权威媒体全文镜像或替代原站阅读的场景。
- 对事实核查、法律合规有硬要求且不做人工复核的场景。