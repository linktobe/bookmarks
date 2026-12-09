---
title: 百年前的今天（民国报纸档案）
repo: mengxy/minguo-newspaper-archive
license: MIT
language: JavaScript
gh_stars: 27
pushed: 2026-12-08
added: 2026-12-09
met: 开箱即用, 维护活跃, 文档充分, 有示例
why_runs: npm install + npx playwright install chromium + 复制 .env 就能跑；先 npm start 抓 timeline 里的待处理节点，或 node src/index.js --today-100 一键抓「百年前今天」四版，npm run web 起内网工作台
why_alive: 2026-12-08 建仓当天即推送并公开可用的线上站，README 与代码同步
why_docs: README 有完整架构图、目录说明、环境变量、CLI 参数、内网工作台能力、Cloudflare 部署、MCP 与 JSON 接口、双数据源防坑机制，另附 docs/mcp-and-bot-guide.md
why_demo: 线上 bainian.today 就是成品，可直接看到当日日报与原报灯箱；README 给出从 1926-11-29 起的真实日期命令与 today.json 接口，能立刻验证
one_liner: 把 1911–1949 年民国报纸从两个官方馆藏高清抓下来，AI 读图汇稿，每天在 bainian.today 发一条「百年前的今天」，还带 MCP 接口给社媒 Bot 取素材。
tags: 民国, 报纸, 档案, 抓取, MCP
---
## 解决的问题

民国报纸是研究近代史的第一手材料，但散在两个官方馆藏里：抗日战争与近代中日关系文献数据平台（`modernhistory.org.cn`）有 1200 余种报刊，中国国家图书馆（`read.nlc.cn`）有更清晰的扫描原图。两个站点的版次编号规则不同，IIIF Manifest 对原图的尺寸限额也不一样，手工点开、找头版、下载大图，一天下来只能做完一两个日期。

这个项目把全链路自动化：双源路由（国图优先生成超清原图，缺藏自动回退近代史平台）、按 IIIF `info.json` 的 `width/height/maxArea` 自适应下载不触发 403 的原图、按 `timeline.json` 断点续抓 1911–1949 的每个历史节点。抓到之后用多模态模型读图汇稿，生成跨报的「百年前的今天」摘要；再转成 480w/1280w 的 WebP 静态站，通过 Cloudflare Workers 发布到 `bainian.today`。公网只公开 `1926-11-29` 到「今天减 100 年」的每日一条，未来 7 天的预抓稿与更早资料留在内网。另带一个 stdio MCP Server 与 `today.json` 只读接口，社媒 Bot 可以直接拉当天文字与配图包。

## 评分依据

- **开箱即用**：Node 18+，`npm install`、`npx playwright install chromium`、`cp .env.example .env` 三步；不配 LLM 也能先跑抓取与内网工作台，`node src/index.js --today-100` 直接产出当天四版。
- **维护活跃**：2026-12-08 建仓，当天完成推送并已有公开可用的线上站，README 与代码一致（含 AGY 每日 00:00 自动任务的完整 SOP）。
- **文档充分**：README 覆盖架构与内外隔离、目录结构、环境变量（Gemini 原生 / OpenAI 兼容双路）、CLI 全部参数、工作台能力、公网构建与部署、MCP 工具与 JSON 接口、双源防坑机制；`docs/mcp-and-bot-guide.md` 另有 Bot 对接细节。
- **有示例**：`https://bainian.today` 就是可直接访问的成品（当日日报、原报灯箱、SEO 结构）；README 给出真实日期命令（如 `--date 1926-11-29 --paper 申报,大公报,益世报 --editions 1-4`）与 `today.json` 接口，装好即可验证。

**未满足：版本规范**。仓库没有发过任何 release，只能 clone 源码，属于 v0 形态。

## 注意事项

**没有 release 是最大的实用门槛。** 想用就直接 clone；版本靠 README 与代码，没有可回退的稳定包，升级时没有变更日志。

**抓的是别人的网页，选择器会随平台改版失效。** 双源解析逻辑集中在 `config/selectors.js`，平台改 DOM 或 IIIF 结构就要自己补 `paperAliases` 与选择器；海外网络或触发风控时可能直接抓空，作者也留了 `ArchiveNotFoundError` 与 `unavailable_papers` 来跳过缺藏。

**LLM 与发布都要额外账号。** 汇稿与封面图需要 Gemini 或 OpenAI 兼容接口的 key；公网发布要 Cloudflare 账户与 `wrangler` 授权（或 `CLOUDFLARE_API_TOKEN`）。只跑抓取可以不配。

**内网工作台没有鉴权。** `npm run web` 默认监听 `0.0.0.0:3000`，README 明确说只在内网用；别直接暴露到公网。

**史料版权与平台条款要自己判断。** 扫描图来自官方馆藏平台，项目只提供采集与发布工具；二次分发、商用、批量转载前先看清两站的授权说明，不要默认 MIT 覆盖了史料本身。

**仓库不含数据。** 308 KB 的代码，`output/` 是抓取产物且不入库；想要全量 1911–1949 得自己按 timeline 慢慢抓，抓完的磁盘占用与耗时都不小。

**每日自动任务绑定作者环境。** 00:00 定时抓报、生封面、部署那套 SOP 依赖 AGY Automations 与 `image-generator`，移植到自己机器要改。

## 不适用场景

- 想直接拿现成民国报纸图片集的人（仓库只有工具，不含素材）。
- 没有 Node 环境、或不愿配 LLM key 与 Cloudflare 账号的人。
- 需要商业级稳定性与版本支持的团队产品。
- 对史料再分发权属敏感、不打算逐条核对授权的人。
