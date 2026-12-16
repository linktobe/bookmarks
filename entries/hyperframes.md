---
title: HyperFrames
repo: heygen-com/hyperframes
license: Apache-2.0
language: TypeScript
gh_stars: 107569
pushed: 2026-12-16
added: 2026-12-16
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 备好 Node 22.19+ 与 FFmpeg，npx hyperframes init my-video 起项目、preview 预览、render 出 MP4，三步见片；不想装环境可开 HeyGen 的 Studio 网页版或桌面版（有免费档）
why_alive: 2026-03-10 建仓，2026-12-16 仍在提交；12-13 到 12-15 连发 v0.10.42 到 v0.10.46，release 累计七百余个
why_docs: 文档站 hyperframes.heygen.com 有 quickstart、guides、catalog、examples、deploy、sdk 等分区，仓库 docs/ 是同一套 MDX 源，另有 prompting、reference、contracts 章节与 CONTRIBUTING
why_release: 正式 release 按 v0.10.x 语义化版本推进，latest 指向 v0.10.46（2026-12-15）
why_demo: registry/blocks 下 200+ 可安装动画块（skill 文档称约 450 个 block 与组件）、docs/public/catalog/items 下 44 套示例工程、examples/ 三种云部署样例、skills/ 十个可装给 agent 的技能；README 与 docs/examples.mdx 另有成片演示
one_liner: 用 HTML、CSS 与可寻址动画写视频、逐帧渲染成确定性 MP4 的开源视频框架：CLI、浏览器编辑器、数百个现成动画块与十个 agent 技能都能本地跑，HeyGen 的 Studio 与云渲染是它的托管形态。
tags: 视频, 视频生成, 动效, Agent, Skill
---
## 解决的问题

做视频和动效，眼下两条路都不顺手。走 GUI 时间线，改一个字要重新对齐十几层轨道；交给端到端视频模型，提示词动一点整条重抽，中文标题容易糊、细节会漂移，同一段片子没法复现。

HyperFrames 押的是第三条路：**视频就是 HTML**。画面由 HTML/CSS/JS 描述，标题、字幕、媒体用 `data-start`、`data-duration`、`data-track-index` 这类属性排时间线，动画交给 GSAP、CSS、Lottie、Three.js、WAAPI 或自己的帧适配器；渲染器在无头 Chrome 里逐帧 seek 截图、交给 FFmpeg 编码，同一份输入每次出同样的 MP4。没有构建步骤，`index.html` 直接能在浏览器里播；同一份代码也方便 CI 与回归测试。

它对 agent 特别友好：装好 skills 后，Claude Code、Codex、Cursor 这类客户端能自己写 HTML 并渲染出片；不想碰代码就用同仓的 Studio 编辑器（或 HeyGen 托管的网页版/桌面版）。仓库里数百个现成动画块（图表、字幕、转场、地图、代码 diff 等）可以直接 `hyperframes add` 装成可编辑源码，Remotion 工程也有迁移 skill。

## 评分依据

- **开箱即用**：Node.js 22.19+ 与 FFmpeg 就位后，`npx hyperframes init my-video` → `npx hyperframes preview` → `npx hyperframes render` 三步出 MP4；也可 `npx skills add heygen-com/hyperframes` 交给编码 agent；不想装环境就直接开网页版 Studio 或下桌面版（免费档）。
- **维护活跃**：2026-03-10 建仓，2026-12-16 仍有提交；12-13 至 12-15 三天连发 v0.10.42 到 v0.10.46，release 累计七百余个。
- **文档充分**：文档站分 quickstart、guides、catalog、examples、deploy、sdk 等区；仓库 `docs/` 下是完整 MDX 源，另含 prompting、reference、contracts、contributing；README 按「四种用法」「能做什么」「按 job」给出入口，并写了与 Remotion 的逐项对比。
- **版本规范**：release 按 v0.10.x 语义化版本，latest 指向 v0.10.46（2026-12-15）。
- **有示例**：`registry/blocks/` 下 200+ 可用 `hyperframes add` 安装的动画块、`docs/public/catalog/items/` 下 44 套完整示例工程、`examples/` 下 AWS Lambda / GCP Cloud Run / K8s Jobs 三种部署样例、`skills/` 下 10 个技能；README 与 `docs/examples.mdx` 另有成片展示（视频托管在 HeyGen CDN）。

## 注意事项

**开源与托管要分清。** 仓库是 Apache-2.0，代码、CLI、引擎、Studio 编辑器源码都在里面（`packages/studio`、`studio-server` 等），没有按次渲染费与商用门槛；但 HeyGen 的托管服务是商业产品——Studio 有免费档（新账号一次性额度），Pro $25/月才给更强的视频/图像/语音/音乐模型与每月 25,000 credits，云渲染、分享、生成媒体也走它的付费体系。自己本地跑 CLI 不必付费。

**环境门槛是 Node 22.19+ 和 FFmpeg。** 渲染靠无头 Chrome 逐帧截图，长片、高分辨率吃 CPU 与时间；第一次跑还要下载 Puppeteer 的浏览器。仓库用 Git LFS 存了约 240 MB 的回归测试基准视频，开发向克隆记得装 Git LFS 或跳过 smudge；整仓约 587 MB。

**还在 0.10.x。** 发布节奏是一天几版，CLI 参数、composition 约定、skills 接口都在动；README 自己说功能列表「永远滞后于发布」。要拿它搭长期流水线，先锁版本。

**素材与模型要另备。** 它不是端到端生成模型：视频、配音、配乐、地图素材仍要自己拍/录/生成或调付费模型；`/media-use` skill 里混合了 HeyGen 的付费生成与免费本地工具，用前看清哪一步花钱。

**品牌与第三方资产不在 Apache-2.0 里。** catalog 与 themes 里的素材、Logo、字体、配乐各有归属（见 `CREDITS.md`），商用前逐项确认。

## 不适用场景

- 想要「一句话直接出成片」、不打算碰 HTML/CSS 或不会用编码 agent 的人：直接买视频模型或 Studio 付费档更省事。
- 机器装不了 Node 22.19+/FFmpeg/Chromium，或没有可用 GPU/CPU 预算的批量渲染。
- 需要稳定 API 与长期兼容承诺的生产流水线。
- 只需要现成模板套素材、不关心可复现与可编程的剪片需求。

