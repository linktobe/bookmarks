---
title: Visualize
repo: Aaryan1524/Visualize
license: MIT
language: HTML
gh_stars: 2493
pushed: 2026-12-21
added: 2026-12-22
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 克隆进智能体的 skills 目录并 npm install 后，一句话提示即可生成交互讲解页；仓库 examples/ 与在线画廊也可直接打开看效果
why_alive: 最近一次提交于 2026-12-21
why_docs: README 提供按智能体分列的安装命令、可直接试用的提示词、架构与排障说明，另有 SKILL.md 与 FOUNDATION 文档
why_release: 当前版本 v4.0.0，有正式 Release 且版本号遵循语义化版本
why_demo: 仓库 examples/ 有成套示例，在线画廊可直接打开猛禽发动机、涡扇发动机等成品课页，另有完整演示视频
one_liner: 给智能体一句话，生成可操控的 3D 剖面式交互讲解页（带解说与自测）。
tags: Agent, Skill, 可视化, 3D
---
## 解决的问题

想搞懂一台机器或一个算法的内部过程，文字讲原理慢、静态图又看不见运动；自己做一个交互式讲解页则要建模、写播放器、配解说，成本很高。Visualize 是一个遵循 Agent Skills 开放标准的智能体技能（面向 Claude Code、Codex、Antigravity）：给它一句话（如「explain how a jet engine works」），它生成一个离线可打开的单文件交互页——物理设备走体积感 WebGL 3D 剖面 CAD，算法与系统走触感式图解仪器；讲解分步推进，画面与运行模型互相校验，附语音解说和先预测再自测的练习环节。

## 评分依据

- **开箱即用**：克隆进智能体的 skills 目录并 `npm install` 后，新开会话用一句话提示即可生成讲解页；仓库 examples/ 与在线画廊亦可直接打开看效果。
- **维护活跃**：最近一次提交于 2026-12-21。
- **文档充分**：README 提供按智能体分列的安装命令、可直接试用的提示词、架构与排障说明，另有 SKILL.md 与 FOUNDATION 文档。
- **版本规范**：当前版本 v4.0.0，有正式 Release 且版本号遵循语义化版本。
- **有示例**：仓库 examples/ 有成套示例，在线画廊可直接打开猛禽发动机、涡扇发动机等成品课页，另有完整演示视频。

## 注意事项

安装路径取决于宿主智能体（Claude Code、Codex、Antigravity 各有对应 skills 目录），且要求 Node 24 或更高；生成质量依赖宿主模型本身。文档与示例提示词以英文为主。3D 内容依赖浏览器 WebGL 环境，个别智能体沙箱会拦住其无头 Chrome 检查步骤（HTML 仍可正常生成，README 给了在沙箱外运行检查脚本的方法）。

## 不适用场景

- 没有支持 Agent Skills 的智能体环境（需自备宿主与模型）。
- 需要纯中文界面与文档的团队（技能说明与示例以英文为主）。
- 只需要静态图文说明、不需要交互探索的场合。
