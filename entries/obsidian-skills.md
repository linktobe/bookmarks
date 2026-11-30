---
title: Obsidian Skills
repo: obsidianmd/obsidian-skills
license: MIT
language: Shell
gh_stars: 55077
pushed: 2026-11-26
added: 2026-11-30
met: 维护活跃, 文档充分, 版本规范
why_runs: 未通过：装进去的是 7 个 skill，要宿主支持插件或 skills，而且得有一个 Obsidian 库才有东西可操作
why_alive: 最近一次提交于 2026-11-26，1.2.3 发布于 2026-11-25
why_docs: README 按宿主逐个给安装命令，7 个 skill 各有 SKILL.md 写清语法与边界
why_release: 1.2.3 三段式版本号，Release 只挂一个 obsidian-gemini.tar.gz
why_demo: 未通过：仓库只有 skill 说明与插件清单，没有可运行或可查看的示例
one_liner: 教 agent 写 Obsidian 的方言：wikilink、Bases、JSON Canvas 与 CLI。
tags: Obsidian, 笔记, Skill, Agent
---
## 解决的问题

agent 会写 Markdown，但不会写 Obsidian 那一套：wikilink 写成普通链接、callout 写成引用块、properties 写成正文列表，文件能读，进库不生效；Bases（`.base`）与 JSON Canvas（`.canvas`）是两种结构化格式，靠模型自由发挥基本写不对。

这是 Obsidian 官方给出的 7 个 agent skills，按 Agent Skills 规范发布，支持 skills 的宿主都能装：`obsidian-markdown`（wikilink、embed、callout、properties 等 Obsidian 风格语法）、`obsidian-bases`（视图、筛选、公式、汇总）、`json-canvas`（节点、连线、分组）、`obsidian-cli`（调 Obsidian CLI，含插件与主题开发）、`obsidian-headless`（不开桌面端，命令行同步与发布库）、`defuddle`（把网页洗成干净 Markdown，省 token）、`knap`（从 JSON 或 CSV 批量渲染模板）。

安装面铺得很宽：Claude 的插件市场与 `claude plugin marketplace add`、ChatGPT 与 Codex 的插件、Antigravity 的 `agy plugin install`、Grok Bot、Cursor 市场、Hermes、Kiro、`npx skills add`，再不行就直接把 `plugins/obsidian/skills/` 下的目录拷进宿主的 skills 文件夹。仓库本体只有 196 KB，是纯文本与清单。

## 评分依据

- **开箱即用**：未通过。装进去的是 7 个 skill，要宿主支持插件或 skills，而且得有一个 Obsidian 库才有东西可操作。
- **维护活跃**：最近一次提交于 2026-11-26，1.2.3 发布于 2026-11-25。
- **文档充分**：README 按宿主逐个给安装命令，7 个 skill 各有 SKILL.md 写清语法与边界。
- **版本规范**：1.2.3 三段式版本号，Release 只挂一个 obsidian-gemini.tar.gz。
- **有示例**：未通过。仓库只有 skill 说明与插件清单，没有可运行或可查看的示例。

## 注意事项

覆盖不均。Obsidian 作为官方插件上架了 Claude、ChatGPT、Dots、Cursor、Grok Bot、Hermes、Kiro；其余宿主只能从 GitHub 装，能不能用取决于宿主对 skills 的支持程度，别指望一条命令全通用。

两个 skill 依赖本地环境：`obsidian-cli` 要本机有 Obsidian CLI，`obsidian-headless` 要 Obsidian Headless。Muse 跑在 Meta 的云上，本地工具用不了，只能靠云端登录同步。

发布流程有硬约束，改之前先读 README：Gemini CLI 只认 Release 里恰好一个文件，所以只能挂 `obsidian-gemini.tar.gz`；多挂一个附件，Gemini 就会退回源码包，而源码包里没有 Gemini 的清单。版本号改动要跑 `scripts/bump.sh`，它会把所有清单里的版本一起改。

仓库里没有示例库。7 个 skill 是说明书，效果要在自己的库里、用真实文件试；想让 agent 学会写 Bases，准备几个手写好的 `.base` 当参照，比读文档更快。

MIT 许可，但 Obsidian 是商标加商业产品，二次分发要保留版权与许可声明。这些 skill 描述的是 Obsidian 的格式，格式本身另有规范：Bases 语法与 JSON Canvas 的文档在 help.obsidian.md 与 jsoncanvas.org。

## 不适用场景

- 用 Logseq、Roam、Notion 或纯文件夹笔记。
- 想要的是 Obsidian 插件（`.js` 插件）——这是给 agent 的 skill，不是给 Obsidian 的插件。
- 宿主既不支持 skills，也用不了 `npx skills`。
