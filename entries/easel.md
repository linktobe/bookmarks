---
title: Easel
repo: ZJU-REAL/Easel
license: Apache-2.0
language: Python
gh_stars: 5159
pushed: 2026-11-29
added: 2026-12-06
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 一条 bash setup.sh 自动装 Python/Node/FFmpeg/Playwright 依赖，Windows 另有 PowerShell 安装器，装完 python app.py 打开界面就能建第一个任务
why_alive: 建仓于 2026-08-28，2026-11-29 仍有提交，2026-10-12 发布 v0.3.0
why_docs: README 写清五个阶段、依赖、安装、模型配置与两条安装路径，docs/ 另有架构、Agent、Skill 与配置说明
why_release: v0.3.0、v0.2.x 等正式版按三段式语义化版本发布
why_demo: examples/trends 提供了可运行的选题示例（feed.xml 与采集脚本），113 个 Skill 各自带提示词与调用约定
one_liner: 把社媒运营拆成发现、策划、创作、发布、复盘五个 Agent 阶段，113 个技能可插拔。
tags: AI, 运营, Agent, 社媒, 内容
---
## 解决的问题

做一个账号不是写一条内容：要盯热点、定选题、写脚本、配图、定时发布、看数据再回头调方向。人做这些靠经验与手感，换个人就断档；交给通用大模型，它拿不到平台数据，也记不住上一条为什么好。

Easel 把运营拆成五个阶段，每个阶段对应一组可插拔的 Skill（共 113 个）：发现阶段抓热点与竞品，策划阶段排选题与内容日历，创作阶段写稿、配图、剪短视频，发布阶段按平台规则推草稿或定时发，复盘阶段把数据回收成下一轮的输入。所有阶段共用一个任务库与一套产物，人在界面上接管任何一步。

## 评分依据

- **开箱即用**：`bash setup.sh` 一次装完 Python 3.10+、Node 24/26/27、FFmpeg 与 Playwright，Windows 有 PowerShell 安装器；`python app.py` 起界面。
- **维护活跃**：2026-08 建仓，2026-11-29 仍有提交，最近正式版 v0.3.0（2026-10-12）。
- **文档充分**：README 覆盖五阶段、依赖、安装、模型配置与配置项，docs/ 有架构与 Skill 说明。
- **版本规范**：v0.3.0 等三段式正式版。
- **有示例**：examples/trends 里有可直接跑的 feed.xml 与采集脚本，113 个 Skill 各带提示词。

## 注意事项

**发布环节有账号风险**：自动发到小红书、抖音等平台会触发风控（滑块、限流、封号），README 自己也提示要用创作者身份与官方接口，批量群发不建议。账号安全由使用者承担。

依赖较重：Node 要求 24/26/27 这几个非 LTS 版本，Playwright 要装浏览器内核，FFmpeg 要单独配；装完占几个 GB。

模型要自己配：五阶段都靠大模型，OpenAI 兼容接口与 Key 自己填，额度与费用自理；不同阶段适合的模型不同，README 给了建议。

学术项目：浙大 REAL Lab 出品，接口仍在演进，0.x 阶段，升级前看 CHANGELOG。

## 不适用场景

- 要求稳定商用、有 SLA 的运营团队。
- 不愿承担平台风控风险的品牌账号。
- 只想写单篇文案、不需要全流程编排的人。
