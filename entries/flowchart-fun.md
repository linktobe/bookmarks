---
title: Flowchart Fun
repo: tone-row/flowchart-fun
license: MIT
language: TypeScript
gh_stars: 3411
pushed: 2026-11-22
added: 2026-12-03
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 打开 flowchart.fun 输入几行文本就能出图，不用注册；本地跑 pnpm install 后 pnpm dev 即可，不带登录那套后端
why_alive: 最近一次提交与最新版 1.72.4 都在 2026-11-22，此前 10 月连着发了 1.72.3 与 1.72.2
why_docs: README 写清前置条件、两条启动路径（vercel dev 带登录 / pnpm dev 不带）、必须先构建 shared 与 formulaic、单元与 e2e 测试命令、打包分析命令；docs/adr 存架构决策
why_release: 正式发布按 1.72.4 / 1.72.3 / 1.72.2 编号，三段式语义化版本，tag 与 release 名一致
why_demo: README 给出一段可直接粘贴的输入文本和它对应的成图，仓库根另有界面截图 app.png
one_liner: 用缩进文本画流程图的网页应用：写几行「谁指向谁」就得到一张可编辑的图。
tags: 图表, 可视化, 前端, 工具
---
## 解决的问题

画流程图的老路是拖拽：摆框、对齐、拉线、调间距，想改一处就得重排一片。真正常用的是脑子里那层关系——"A 之后走 B 和 C，C 回指 A"——而工具要你先把它翻译成几何位置。

Flowchart Fun 让人直接把关系写下来：缩进表示层级，`goes to:` / `and:` 表示出边，括号包住名字表示回指，几行文本就是一张有向图。底层用 React 加 cytoscape.js 渲染，解析器是作者另开的 Graph Selector 与 formulaic（仓库里各占一个 workspace 包）。生成后仍可在画布上手动调整，也能导出、分享、套模板；编辑器的界面文案走 `.po` 文件，社区可以补语言。

线上 flowchart.fun 是官方托管版，基础编辑免费、无需账号；Pro 方案由仓库里的 api/ 支撑——Stripe 订阅、客户门户、订单历史、邮件通知都在那一层。

## 评分依据

- **开箱即用**：网页版打开即用，输入文本立刻出图，不需要注册；本地开发也有不带后端依赖的 `pnpm dev` 路径。
- **维护活跃**：最近一次提交于 2026-11-22，同日发布 1.72.4。
- **文档充分**：README 覆盖环境准备、两种启动方式、workspace 构建顺序、测试与打包分析，连"部署要 Vercel Pro"这种门槛也写明。
- **版本规范**：正式发布为 1.72.x 三段式版本，tag 与 release 对应。
- **有示例**：README 的输入文本可直接粘贴复现成图，配了输入与结果两张截图。

## 注意事项

本地跑起来有顺序要求：`pnpm install` 之后必须先 `pnpm -F shared build && pnpm -F formulaic build`，否则 app 起不来；这是 monorepo 里两个独立包被 app 依赖导致的，README 专门标了 Note。

两套启动方式能力不同：`pnpm dev` 只有编辑器，没有登录与云端保存；`vercel dev` 才带登录、保存、分享这套，需要同时配好 Vercel、Supabase、Stripe、Sendgrid 四家账号。部署也有限制——功能超过 12 个 serverless functions，按 README 的说法要 Vercel Pro。

线上服务的免费与付费边界在仓库里能看到：api/ 下是订阅、退订、客户门户、订单、邮件等付费链路，仓库根还留着一份定价页改版方案；也就是说编辑器免费，账号体系下的云端能力属于 Pro。仓库本身 MIT，自建不涉及授权费用。

文档偏工程侧：docs/ 只有 adr 架构决策记录，面向用户的语法手册不在仓库里，语法细节要看 Graph Selector 仓库与站内编辑器提示；示例也只有 README 里那一组输入/成图，没有可直接运行的示例工程。

## 不适用场景

- 需要泳道图、UML、时序图这类有严格图形语义的图：这里生成的是通用有向图，版式自动布局。
- 要完全离线、双击即用的桌面工具：它是 Web 应用，本地跑要 Node 与 pnpm 工具链。
- 多人实时协作编辑：云端版围绕个人账号做保存与分享，不是协同白板。
