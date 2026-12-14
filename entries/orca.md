---
title: Orca
repo: stablyai/orca
license: MIT
language: TypeScript
gh_stars: 180395
pushed: 2026-12-14
added: 2026-12-14
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 官网与 Releases 直接下 macOS / Windows / Linux 安装包（另有 brew cask 与 AUR），装完把本机已有的 Claude Code、Codex 等 CLI agent 接进去就能在图形界面里跑；只有想改源码才需要 Node 24 + pnpm + Bun 与 C++ 工具链
why_alive: 2026-03-17 建仓，2026-12-14 仍有提交；12-11 到 12-13 连发 v1.4.306、v1.4.307、v1.4.308、v1.4.309
why_docs: README 提供十种语言（含中文），每项功能都链到 orca.dev/docs 的专题页；源码侧有 CONTRIBUTING.md 与 docs/development.md 讲清 Node/pnpm/Bun 版本、各平台依赖与构建
why_release: release 数已过千，桌面端按 v1.4.x 语义化版本推进，latest 指向 v1.4.309，移动端另走 android-v0.0.78 轨道
why_demo: 仓库内 examples/plugins 提供 hello-orca、hello-tsx、hello-worker-panel、components-gallery 等最小插件样例（orca-plugin.json + main.mjs + panel.html 三件起步）；README 每项功能都配录屏动图
one_liner: 把 Claude Code、Codex 这类 CLI agent 装进一个开源 IDE 的 agent 工作台：一个 workspace 一个 worktree，协调者 agent 派活给并行 worker，diff 上逐行批注回传，Slack、GitHub、手机都能远程喊话，自带 CLI 与插件系统。
tags: Agent, IDE, 桌面应用, 编排, 自动化
---
## 解决的问题

一个人同时用几个 CLI agent 的真实瓶颈不在模型，在窗口管理：每个任务一个 repo、一个终端、一堆会话，切回去时上下文已经串台；跑长任务时人得守着终端；离开工位就断线。

Orca 把这些收进一个 IDE。每开一个 workspace 就配一个独立 git worktree，各自挂自己的 agent，互不干扰；大任务交给一个协调者 agent，它拆活、在各自隔离的工作区里拉起 worker、再把结果收回来。界面里 agent 聊天、终端、浏览器、diff 可以随意分屏并排——同一段 agent 会话还能在 Chat UI 和原始 CLI 之间来回切换而不丢上下文。

人的位置也被重排了：离开工位时在 Slack、Linear 或 GitHub 上给 bot 丢一个 bug，回来收一个跑过测试的 PR；在手机上收到"agent 需要你"的推送，回一句就能让它继续。agent 本身还是本机装的那些 CLI，模型与订阅仍是自己的，Orca 只负责把它们编排起来。

## 评分依据

- **开箱即用**：orca.dev/download 或 Releases 直接下 macOS（arm64 / x64）、Windows、Linux 安装包，也能 `brew install --cask stablyai/orca/orca` 或 `yay -S stably-orca-bin`；装完接上本机已有的 CLI agent 即可用，支持的 agent 列表里也已列出 DeepSeek Harness。
- **维护活跃**：2026-03-17 建仓，2026-12-14 仍有提交；12-11 至 12-13 三天连发 v1.4.306 到 v1.4.309，issue 区同样是每天在动。
- **文档充分**：README 十种语言（含中文、日文、韩文），每个功能块都链到 orca.dev/docs 对应专题（agent、编排、worktree、远程运行、bots、CLI、插件、审阅）；源码侧 `CONTRIBUTING.md` 与 `docs/development.md` 把 Node 24 / pnpm / Bun 版本、各平台编译依赖、Docker 交叉构建与排错讲全。
- **版本规范**：release 数已过千，桌面端 v1.4.x 语义化版本，latest 指向 v1.4.309；Android 单独打 `android-v0.0.78`。
- **有示例**：`examples/plugins/` 下是 hello-orca、hello-components、hello-tsx、hello-worker-panel、components-gallery、orca-gleam-syntax 等插件样例，最小样例三个文件（`orca-plugin.json` + `main.mjs` + `panel.html`）就能加载；README 里每个功能（bots、编排、远程、手机端、diff 批注、设计模式、CLI）都配有录屏动图。

## 注意事项

**它自己不是模型。** 装完再漂亮也只是个空壳编辑器——必须自备至少一个 CLI agent（Claude Code、Codex、Grok、Cursor、OpenCode、DSH 等）和对应订阅，Orca 做的就是把这个 CLI 套进 GUI 并加编排。

**仓库很重。** GitHub 显示仓库体积约 4.8 GB，全量克隆很慢（历史里塞了大量资源与安装包相关文件）；只想用就别克隆，下安装包。要自建则需 Node 24、`package.json` 里指定的 pnpm 版本、`config/.bun-version` 的 Bun，以及 C++ 工具链和 Python 3（Windows 上要 Visual Studio Build Tools）。

**日更节奏，接口在动。** 一天发好几个版本是常态，功能列表"永远落后于实际"（作者原话），插件格式与配置项也跟着变；1 万多条 open issue 说明反馈量大、也需要自己先翻文档和 Discord 再提问。

**默认带匿名遥测。** README 指向 orca.dev/docs/telemetry 说明收集内容与关闭方式，介意的话装完先关。

**Windows ARM64 落后一版。** v1.4.306 的发布说明里明确写着 Windows ARM64 停留在 1.4.305。

**商业公司在持续开发。** 仓库属 Stably AI（YC 背景），开源的是应用本体；仓库内没有定价说明，团队/云端相关能力是否收费需自行确认，我不确定。

## 不适用场景

- 只想直接用模型、不愿在本地装一堆 CLI 与 Electron 应用的人。
- 把它当纯托管服务用的：默认形态就是把本机 CLI 包进 GUI，机器关了就断。
- 机器资源紧张：Electron 本体 + 多个 worktree + 多个 agent 并行，内存和 CPU 都是实打实的开销。
- 需要稳定插件 API 的集成方：日更节奏下插件与配置接口仍在演进。
- 只想读源码学架构的：仓库体量大、平台代码多（TypeScript / Rust / Swift / Kotlin 混编），入门成本不低。
