---
title: ego lite
repo: citrolabs/ego-lite
license: MIT
language: JavaScript
gh_stars: 29119
pushed: 2026-12-21
added: 2026-12-22
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 下载安装包（macOS/Windows）即用零配置；也可 npx skills add 只装 ego-browser skill，首次浏览器任务时引导装 App
why_alive: 最近一次提交于 2026-12-21
why_docs: README（含简体中文版）有 Quick Start 与按智能体分列的接入方式，另有在线文档站
why_release: 当前版本 v2.3.0，有正式 Release 且版本号遵循语义化版本
why_demo: README 内嵌演示视频，仓库含可直接装入智能体的 ego-browser skill 包
one_liner: 为 AI 智能体设计的浏览器：智能体在隔离空间里干活，你照常使用已登录的浏览器，两不打扰。
tags: 浏览器, Agent, 自动化, 桌面应用
---
## 解决的问题

browser-use、agent-browser 这类工具只是通向浏览器的桥：它们需要另一个浏览器来驱动，登录态与标签页很难完整带过去，连接不稳定，而且人和智能体会抢同一个浏览器。ego lite 从一开始就是为「你和智能体共用一个浏览器」设计的：智能体在浏览器内的独立 Spaces（隔离工作区）里跑任务，你在自己的空间照常浏览，谁也不抢谁；智能体通过 ego-browser 技能触达你真实的登录态与标签页，自动化本身也更快、消耗更少 token。安装一份应用即可，它会把 ego-browser skill 加到本机每个智能体的 skills 目录。

## 评分依据

- **开箱即用**：下载安装包即用、零配置；也可 `npx skills add citrolabs/ego-lite` 只装技能，首次浏览器任务时再引导安装 App。
- **维护活跃**：最近一次提交于 2026-12-21。
- **文档充分**：README（含简体中文版）有 Quick Start 与面向不同智能体的接入方式，另有在线文档站。
- **版本规范**：当前版本 v2.3.0，有正式 Release 且版本号遵循语义化版本。
- **有示例**：README 内嵌演示视频，仓库含可直接装入智能体的 ego-browser skill 包。

## 注意事项

目前仅支持 macOS（Apple Silicon / Intel）与 Windows，Linux 尚在路线图。需要配合支持技能（Agent Skills）的智能体使用（如 Codex、Claude Code）。把已登录的浏览器状态共享给智能体，等于把这些站点的操作权限一并授予，敏感账号需谨慎授权。应用安装包由官网 CDN 分发，与仓库代码的获取方式不同。

## 不适用场景

- Linux 环境（尚不支持）。
- 无法安装桌面浏览器应用、只能用无头浏览器自动化的场景。
- 不愿把已登录账号状态交给智能体的场景。
