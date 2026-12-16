---
title: OpenCode
repo: anomalyco/opencode
license: MIT
language: Rust
gh_stars: 233436
pushed: 2026-12-16
added: 2026-12-16
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 官网一行安装脚本，或 npm i -g @opencode/cli@latest、brew、pacman、mise、nix；装完在项目目录敲 opencode 进 TUI，/connect 接上自己的模型密钥就能开工，另有 Beta 桌面端、opencode pair 网页端与 Docker 镜像
why_alive: 2025-04-30 建仓，2026-12-16 仍在提交；12-09 发 v2.5.0 与 v2.5.1，同周还有 cli-rs 预览与 process-daemon 更新
why_docs: 文档站 opencode.ai/docs 分 Intro、Config、Agents、Models、Skills、Plugins、Providers、MCP、Permissions、Policies、Compaction、Tools 等数十页，README 有 25 种语言，CHANGELOG 逐版记录
why_release: 主程序按 v2.5.x 语义化版本推进，稳定版 latest 为 v2.5.1（2026-12-09）；另有 cli-rs-v0.1.0-preview.x 与 process-daemon-v0.6.x 等独立发布线，预览版明确打 prerelease
why_demo: packages/ai-rs/crates/opencode-ai/examples 下有 65 个可运行的 Rust 示例（流式、工具调用、压缩、各家 provider、图像/音频/视频）；仓库另带终端、桌面、手机界面截图与 .opencode/skills、.opencode/command 配置样例
one_liner: 开源的编码 agent 本体：终端 TUI 为主、桌面端 Beta、网页端可配对，自带 build/plan 双 agent、技能、插件、MCP、权限策略与多家模型接入，V2 起主程序改用 Rust 重写。
tags: Agent, CLI, coding-agent, Rust
---
## 解决的问题

编码 agent 不缺，缺的是一个把自己的环境捏在手里的：模型要能换（官方 API、兼容网关、本地模型），上下文要能管（压缩、快照、引用、附件），权限要能收紧（哪些命令要问、哪些文件不许改），还要能接 MCP、插件、自定义命令和技能。市面上的产品往往各占一半，或者只能在自家模型上用。

OpenCode 把这些收进一个独立程序。主界面是 TUI，另有 Beta 桌面端、可用 `opencode pair` 连的网页端与 Docker 镜像；内置 build（全权）与 plan（只读、改动要许可）两个 agent，Tab 切换，另有 `@general` 子 agent 处理搜索与多步任务。模型通过 `/connect` 或配置接入，Providers 页覆盖 Anthropic、OpenAI、Google、Bedrock、Azure、OpenRouter、本地推理等；MCP、插件、自定义命令、skills、formatter、LSP、web search、上下文压缩、快照、权限与策略都在配置里。V2 起主程序是 Rust 重写（仓库语种已标 Rust），CLI、TUI、server、desktop、plugin、SDK、protocol 等拆成多个 package。

## 评分依据

- **开箱即用**：`curl -fsSL https://opencode.ai/v2/install | bash`，或 `npm i -g @opencode/cli@latest`、`brew install anomalyco/tap/opencode-v2`、pacman、mise、nix；Windows 有独立二进制。装完 `opencode` 进 TUI，`/connect` 接上模型即可用；另有桌面端（Beta）、`opencode pair` 网页端和版本化 Docker 镜像。
- **维护活跃**：2025-04-30 建仓，2026-12-16 仍有提交；12-09 同日发 v2.5.0、v2.5.1，同周还有 cli-rs 预览与 process-daemon 发布。
- **文档充分**：`opencode.ai/docs` 分 Intro/Config/Agents/Models/Skills/Themes/Commands/Plugins/Providers/Web search/Network/Snapshots/Compaction/Formatters/References/Attachments/Tools/MCP/Permissions/Policies/Instructions/Warming 等页，另有 Enterprise 与 V1 迁移专页；README 提供 25 种语言；CHANGELOG 逐版列改进与修复。
- **版本规范**：主程序 v2.5.x 语义化版本，稳定 latest 为 v2.5.1（2026-12-09）；`cli-rs-v0.1.0-preview.x` 与 `process-daemon-v0.6.x` 是独立发布线，preview 明确标 prerelease。
- **有示例**：`packages/ai-rs/crates/opencode-ai/examples/` 下 65 个 Rust 示例（`basics_*`、`compaction_*`、`providers_*`、`media_*`、`errors_*` 等），仓库另带终端/桌面/手机截图，`.opencode/` 下有 agent、command、skills 配置样例可直接照抄。

## 注意事项

**它不带模型。** 装完第一步是配凭据：自带 provider 的 key，或接自己的网关。官方的 OpenCode Console 与 OpenCode Go（$10/月）是可选的托管方案，不用也能跑。

**V2 刚换成 Rust 重写，发布线有点乱。** 主程序 v2.5.x 之外还有 `cli-rs` 预览与 `process-daemon`；文档专门有「Migrate from V1」，旧配置、插件、用法不一定直接搬得过来。桌面端仍标 Beta。

**Windows 安装面窄。** 文档明说 Windows 不支持包管理器安装，得走安装脚本、npm 或下独立二进制；x64 CPU 要求 SSE4.2 与 POPCNT（Intel Nehalem / AMD Bulldozer 以后），老 CPU 直接不提供构建。

**仓库很大。** GitHub 显示约 1 GB，全量克隆不轻快；4,500+ open issue 说明反馈量级，也意味着遇到问题先搜 issue 与 CHANGELOG。

**权限要自己收。** 默认 build agent 有完整权限，能改文件也能跑命令；陌生仓库先用 plan agent，或查 Permissions/Policies 文档把规则写进配置，别在存放凭据的目录里裸跑。

**计费走你自己的 provider。** 除 Console/Go 外，token 费用都是你和模型厂商之间的事；开了 MCP、web search 等工具还会额外产生调用。

## 不适用场景

- 想开箱就有免费模型、不想配任何 key 的。
- 依赖 winget/scoop 安装或 CPU 较老的 Windows 机器。
- 需要 V1 插件与配置稳定兼容的生产环境（V2 重构中）。
- 只想要 IDE 插件形态：它是独立的 TUI/桌面/网页程序，不是 VS Code 扩展本体（官方另有 `sdks/vscode`）。

