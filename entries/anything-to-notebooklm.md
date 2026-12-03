---
title: Anything → NotebookLM
repo: joeseesun/qiaomu-anything-to-notebooklm
license: MIT
language: Python
gh_stars: 6613
pushed: 2026-10-22
added: 2026-12-03
met: 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 克隆进 ~/.claude/skills 后跑 ./install.sh 装依赖，再配 MCP、重启 Claude Code，最后 notebooklm login 认证一次；之后用自然语言提需求，也可直接 python main.py <链接>
why_alive: 建仓于 2026-01-25，最近一次提交于 2026-10-22，v1.0.1 于 2026-01-25 发布
why_docs: README 把 15 种内容源、6 层付费墙绕过的策略、8 种输出、安装三步与五个端到端场景都写成了可直接照抄的命令
why_release: 以 v1.0.0 / v1.0.1 发布，三段式语义化版本
why_demo: README 的五个场景都给了具体输入与产物路径（.mp3 / .pdf / .json），main.py 带 --deep-analysis 等参数可直接运行
one_liner: 把文章、播客、视频、电子书丢进 NotebookLM 再产出播客、PPT、思维导图与 Quiz 的 Claude Code 技能。
tags: AI, 音频, 转写, 工具, Skill
---
## 解决的问题

NotebookLM 能把资料变成播客、幻灯片、思维导图，但喂料这一步全靠手工：微信文章要另存，播客要转文字，付费墙要自己想办法，PDF 与 EPUB 得先转格式，上传完再在网页里点生成，产物还要下载回来。

这个项目把这串动作收进一个 Claude Code 技能：用一句话描述需求，它先识别链接类型（微信公众号、X 线程、YouTube、小宇宙/喜马拉雅/B站播客、公开网页、搜索词、PDF/EPUB/Markdown/TXT、Word/PowerPoint/Excel、图片、音频、ZIP），取回正文或转写音频，再上传 NotebookLM 生成目标格式——播客、PPT、思维导图、Quiz、闪卡、信息图、视频、报告，最后落到本地文件。另有 `--deep-analysis` 模式：按概览、深挖、反刍三轮共 12 个问题递归提问，输出结构化 JSON，可再写进飞书文档。

代码 MIT，Python 3.9+，除主入口外自带两个 MCP 服务器（微信公众号抓取、飞书文档抓取）与一个 13 项环境自检脚本。

## 评分依据

- **开箱即用**（未通过）：要先把仓库放进 Claude Code 的技能目录、跑 install.sh、配好 MCP 并重启，再完成一次 NotebookLM 登录；换到别的客户端不通用。
- **维护活跃**：建仓于 2026-01-25，最近一次提交于 2026-10-22，仍在半年窗口内。
- **文档充分**：安装三步、首次认证、可选转写配置、五个场景的完整调用链、项目结构图与三轮提问策略都写在 README 里。
- **版本规范**：发布过 v1.0.0 与 v1.0.1 两个正式版本，语义化三段式。
- **有示例**：README 的每个场景都给到可直接执行的命令与产物路径，`python main.py` 本身也是可运行入口。

## 注意事项

付费墙绕过是这项目的核心卖点，也是最需要拿捏的部分：README 列了 6 层级联（代理服务 → Googlebot/Bingbot UA → UA+Referer 伪装与 AMP → archive.today → Google Cache → 本地抓取工具），声称覆盖 300+ 付费站点。这类做法通常违反目标站点的服务条款，也可能触及版权法，条目只记录能力，不构成对用途的背书；只在自己有权访问的内容上使用。

内容会离开本机：取回的正文与转写文本都要上传到 Google NotebookLM 才能生成，等于把材料交给第三方账号，敏感文档不适合走这条路。播客与视频转写还依赖「Get笔记」的 API key（`GETNOTE_API_KEY`、`GETNOTE_CLIENT_ID`），不配置就只能处理有现成字幕或文本的内容。

运行环境不是零配置：公众号抓取用 Playwright 模拟浏览器，首次要下载浏览器内核；两个 MCP 服务器要手工接进客户端；NotebookLM 侧的生成额度与可用格式由谷歌账号决定，仓库只负责调用。

示例偏用法说明：README 的场景很具体，但仓库里没有随附的样例文件或测试用例，`--deep-analysis` 的效果取决于所喂材料与 NotebookLM 的回答，不能当确定性流水线复现。

## 不适用场景

- 不使用 Claude Code 的团队：它按技能目录与 MCP 组织，换客户端要重做接线。
- 处理内部机密、合规敏感材料：中间环节会上传到 NotebookLM 与第三方转写服务。
- 需要稳定批量生产、可审计的流水线：这里靠对话驱动，产物质量随材料与模型波动。
