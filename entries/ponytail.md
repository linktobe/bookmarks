---
title: Ponytail
repo: DietrichGebert/ponytail
license: MIT
language: JavaScript
gh_stars: 201533
pushed: 2026-11-22
added: 2026-11-30
met: 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 未通过：装法是往宿主加插件或把 AGENTS.md 拷进项目，没有能脱离 agent 运行的东西
why_alive: 最近一次提交于 2026-11-22，v5.3.3 发布于 2026-10-29
why_docs: README 之外有 INSTALL.md 逐宿主写步骤，benchmarks/ 给出方法、逐任务表与局限
why_release: v5.3.3 三段式版本号，Release 附 PR 清单与完整 changelog
why_demo: 仓库内 examples/ 是改造前后的对照代码，benchmarks/results/ 是完整评测记录
one_liner: 让 agent 像工龄比版本库还长的老工程师那样，能复用就不新写。
tags: 提示词, 软件工程, Agent, 开发工具
---
## 解决的问题

agent 默认倾向于「给你写一套」。要一个日期选择器，它会装一个库，或者手搭一个日历组件，三百多行；而仓库里已经有 `Input`，浏览器也自带日期选择器，把两者接起来是十行。

Ponytail 是一段提示词，把「先找再写」变成默认动作。写代码之前先爬七级梯子，停在第一级成立的台阶上：这东西需要存在吗、代码库里已经有了吗、标准库有吗、平台原生的能力有吗、已装的依赖里有吗、能不能一行、最后才是最小可用实现。前提是先读懂：它要求先读改动会碰到的代码、把真实数据流走一遍，再选台阶——对方案偷懒，不对阅读偷懒。

它划了一条不能越的线：信任边界校验、数据丢失处理、安全、可访问性不在可砍范围；带分支、循环、解析、金额或安全的逻辑要留一个小测试；每次回答结尾说明跳过了什么、没检查什么、有什么风险。

配套三个命令：`/ponytail-review` 按「会被叫起来修 bug 的那个人」的标准审 diff，读改动碰到的代码而不只看 diff，逐条说清这段代码在做什么、问题是什么、怎么修、不修会怎样；`/ponytail-audit` 把同一套检查铺到整个仓库并排优先级；`/ponytail-debt` 把 `shortcut:` 注释收成账本。5.3 起在 Claude Code 里多了一条 band，显示本次任务的花费、token、agent 时间、复用率与测试状态，另有本地 board 汇总跨项目数据。

作者的基准：39 个任务（含一个真实的 FastAPI + React 仓库）、Opus 5.5、每个任务 5 次。结果是代码 -53%、耗时 -41%、成本 -26%、token -45%；带测试的高风险逻辑 98%（不装 68%）；自己的测试抓到 66% 的注入 bug（不装 46%）；6 个安全任务 30 次全过。

## 评分依据

- **开箱即用**：未通过。装法是往宿主加插件或把 AGENTS.md 拷进项目，没有能脱离 agent 运行的东西。
- **维护活跃**：最近一次提交于 2026-11-22，v5.3.3 发布于 2026-10-29。
- **文档充分**：README 之外有 INSTALL.md 逐宿主写步骤，benchmarks/ 给出方法、逐任务表与局限。
- **版本规范**：v5.3.3 三段式版本号，Release 附 PR 清单与完整 changelog。
- **有示例**：仓库内 examples/ 是改造前后的对照代码，benchmarks/results/ 是完整评测记录。

## 注意事项

先看方法再看数字。所有百分比都来自作者自建基准，对照组是同一个 agent 不装 skill；`benchmarks/results/2026-10-07-agentic.md` 里有方法、逐任务表与局限。这些数字说明这套提示词在那些任务上有效，不是普遍规律，换模型、换代码库、换任务类型都可能不同。

它的「懒」是有意的取舍，不是省事。跳过的东西会写在回答末尾；如果团队没有 review 与测试习惯，只靠它省代码，砍掉的校验没人补。

安装位置要认准：只从 `DietrichGebert/ponytail` 或 npm 的 `@dietrichgebert/ponytail` 装。作者特意声明不会发 `.exe` 或 `.dll`，带这些文件的副本不是他的——提示词类仓库被仿冒的概率不低。

命令要宿主支持 skill：Claude Code、Codex、Devin CLI、OpenCode、Gemini、Antigravity CLI、pi、Hermes、Qoder、Grok Build。Cursor 装了 hook 也只拿到等级切换，要当普通消息打；Windsurf、Cline、Copilot、Kiro、Antigravity 的 AGENTS.md 回退只有常驻规则，没有命令。

band 只支持 Claude Code 2.1.290 以上的终端或桌面版，VS Code 聊天面板、云会话、`claude -p` 里都不显示；board 默认只写本机 `~/.config/ponytail/band/`。

星标数（20 万）与代码量不成比例，它主体就是一个提示词加配套脚本。热度可以当参考，评分只看五条标准。

## 不适用场景

- 想让 agent 帮你搭原型、铺脚手架、快速铺开目录结构。
- 团队没有测试与 review 流程，只靠提示词压代码量。
- 需要严格按设计稿还原复杂 UI，而平台原生控件不满足设计。
