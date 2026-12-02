---
title: Travel Map Video
repo: 0xMomo-NGClubs/travel-map-video
license: MIT
language: Python
gh_stars: 8
pushed: 2026-12-02
added: 2026-12-02
met: 维护活跃, 文档充分, 有示例
why_runs: 未通过：克隆后看不到成片，要先自备地图与照片，再用 npx 拉 HyperFrames 才渲染得出 MP4
why_alive: 最近一次提交于 2026-12-02，与建仓同日
why_docs: README 与 SKILL.md 覆盖素材准备、trip.json 字段、构建与渲染命令，references/ 另附提示词模板与 schema
why_release: 未通过：建仓当日，无 release 与 tag
why_demo: examples/ 下有两个完整行程示例（水彩明信片、实拍加 BGM），可直接喂给 build_composition.py；示例引用的地图与照片需自备
one_liner: 把行程、手绘地图与旅行照片排成 9:16 地图运镜短片：文字用 HTML 排，路线用 SVG 描，镜头交给 GSAP。
tags: 视频, Agent, Skill, 地图
---
## 解决的问题

用端到端视频模型做「旅行地图短片」，问题集中在三处：中文与英文标题永远糊成乱码，地图上的地名与路线会漂移，改一个字就要重新抽卡。要做十条同样的片子，每条都得赌一次。

这个项目把流程拆成可复算的几段：一张无文字的手绘地图、若干张实拍照片（或 AI 水彩明信片）作为素材，一段 `trip.json` 描述行程，`scripts/build_composition.py` 在 0.05 秒内生成一页 HTML——标题、日期胶囊、车票卡片全是 HTML/CSS 文字，路线是 SVG 的虚线遮罩，镜头位移与缩放由 GSAP 按坐标算，最后交给 HyperFrames 渲染成 MP4。要改文案就改 JSON 再生成，不用重新生成画面。

生成器支持 2–8 个停靠点（D1–D7 的连日行程、一日多点、跨城自驾都行），四种交通图标，三套配色，实拍、插画与混合三种卡片模式；镜头坐标做了边界钳制，放大时不会露出画布外的空白，结束页会把所有地点标签一起亮出。另有 `pick_coords.html` 用来在地图上点选坐标，`references/` 给了地图与明信片的提示词模板。

## 评分依据

- **开箱即用**：未通过。仓库不含地图与照片素材，渲染还要先 `npx` 拉 HyperFrames。
- **维护活跃**：最近一次提交于 2026-12-02（建仓当日）。
- **文档充分**：README 与 SKILL.md 给出安装、素材准备、`trip.json` 字段、构建与渲染命令。
- **版本规范**：未通过。无 release 与 tag。
- **有示例**：`examples/` 下有两个可直接使用的行程示例，覆盖插画与实拍两种模式。

## 注意事项

它是 Agent 技能，不是独立应用：`SKILL.md` 给 Claude Code、Codex、Cursor 一类客户端读，人自己用要按 README 手动跑 Python 与 npx。

成片依赖你提供的素材：一张无文字的地图、每个停靠点的照片、可选的 BGM。示例 JSON 里写的是 `assets/` 下的相对路径，仓库没有这些文件，直接构建出来是缺图的页面。

渲染环节需要 Node 与 `npx hyperframes`（首次会下载），Python 侧本身零依赖，3.9 以上即可。

README 里带了 ZZAI 的商业入口与推广链接，用于生成地图或水彩明信片；不配也能用，换成自己拍的照片或任意生图工具即可。

仓库 2026-12-02 才建，8 个 star，接口与示例随时会改；没有 issue 沉淀，遇到问题只能读源码。

## 不适用场景

- 想要「输入目的地，直接出成片」的一键流程。
- 没有可用的旅行照片，也不打算生成地图素材。
- 需要稳定接口与长期维护承诺的生产环境。
