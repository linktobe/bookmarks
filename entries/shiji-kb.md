---
title: 史记知识库
repo: baojie/shiji-kb
license: CC BY-NC-SA 4.0 / MIT（README 声明）
language: HTML + Python
gh_stars: 3893
pushed: 2026-11-29
added: 2026-12-05
met: 开箱即用, 维护活跃, 文档充分, 有示例
why_runs: README 给了完整链路：git clone、pip install -r requirements.txt、python render_shiji_html.py 渲染单章、generate_all_chapters.py 生成全部，成品在 docs/chapters/ 下；不想装环境也可直接打开仓库里已生成的 HTML
why_alive: 最近一次提交在 2026-11-29，收录时六天前仍有推送；README 记录 Butler 自动维护累计 1.2 万轮，仓库整体仍在更新
why_docs: README 约 16 KB，讲清项目定位、核心数字、目录用途与快速开始；另有 CLAUDE.md 说明协作规范、doc/ 一千余个文件、resources/help/PROJECT_STRUCTURE.md 目录说明，以及两本 400 多页的 PDF 方法论书
why_release: 未通过：仓库没有任何 release 或 tag，CHANGELOG 只按日期记流水、不标版本号，站点内容随 push 直接发布，没有可引用的稳定版本
why_demo: app/metro/index.html 与 app/game/index.html 是纯前端成品，克隆后直接打开就能用；docs/ 下有 4.2 万个已生成的章节与索引页，README 也给了可直接替换的渲染命令
one_liner: 用 AI Agent 把《史记》57 万字拆成 22 类实体、3198 个事件与 7637 条关系的知识库，附阅读器、事件地铁图与两万页 Wiki。
tags: 古籍, 知识图谱, AI, 历史, 阅读器
---
## 解决的问题

读《史记》的难处不在篇幅，在结构：130 篇、约 57.7 万字，人物数千、地名官职成百上千，同一个人在不同篇里换称呼，同一件事分散在本纪、世家、列传里。纸质书靠索引与人脑把线索串起来，全文检索只能按字面找，查「这个人还在哪几篇出现过」「这件事的前后因果」都要来回翻。

这个项目用 AI Agent 把全文拆开重排：22 类实体（18 类名词、4 类动词）逐段标注，共 12.6 万次；每段给一个可引用的段落编号（Purple Numbers，9,588 段）；抽出 3,198 个事件与 7,637 条事件关系，把 130 篇画成 130 条线路的「事件地铁图」；再把实体做成 22 类索引与 Wiki。读的时候实体高亮、点击跳转，时间线可缩放检索。

它同时是一份方法论文档：标注管线、skills/ 下近两百篇方法论笔记、五级质量评估（stub 到 premium）、Butler 自动维护流程都放在仓库里，对做古籍或领域知识库的人，这套工程实践比结果本身更可借鉴。

## 评分依据

- **开箱即用**：克隆后 `pip install -r requirements.txt` 就能渲染章节，命令在 README 里；仓库内也有生成好的 HTML 可直接打开看效果。
- **维护活跃**：2026-11-29 仍有提交，CHANGELOG 与日志按日续写。
- **文档充分**：README、CLAUDE.md、PROJECT_STRUCTURE.md、一千余篇工作文档，外加两本 PDF 方法论书，最小渲染命令可直接照抄。
- **版本规范**：未通过，没有 release 或 tag。
- **有示例**：地铁图与卡牌游戏是可直接打开的纯前端应用，docs/ 下有整套成品页面。

## 注意事项

许可要自己核实：README 写「标注数据 CC BY-NC-SA 4.0、脚本 MIT」，但仓库根目录没有 LICENSE 文件（`raw.githubusercontent.com/.../main/LICENSE` 返回 404，GitHub 的 license 接口也查不到），所谓 MIT 目前只是一句声明。商用、二次分发、打包进产品之前，先向作者确认书面授权；学术引用按作者给的格式标。

AI 标注不是定论：作者自己声明「由 AI 辅助生成，不可避免地存在错误和疏漏」，正在持续修正。wiki 里的 premium / featured 页也是 AI 写的。引用具体人物关系、年代、事件因果之前，回原文核对。

数字在滚动：README 写 14,065 个实体、126,441 次标注、7,637 条关系，首页写 15,747 个实体条目、126,101 次标注、7,652 条关系，说明 README 没跟上数据更新。以站点首页为准，引用时注明抓取日期。

体积不小：仓库约 780 MB、5.6 万个文件，其中 docs/ 占 4.3 万（生成产物）、backups/ 与 temp/ 也有备份与临时件。只想看书不想跑管线，直接开线上站更省事；要克隆，挑网络好的时段。

文本底本是维基文库《史记》，不是校勘本；三家注（集解、索隐、正义）标注还在计划中，十表的交互查询也在计划中。线上有 GitHub Pages 与自有域名 memify.wiki 两个入口，内容同源。

## 不适用场景

- 需要权威点校本、校勘记或版本比对（应查中华书局点校本等）。
- 需要商用分发或闭源产品集成（非商用限制，且许可文件缺失）。
- 需要《史记》以外的史书或通史数据。
- 需要轻量仓库、快速克隆（780 MB，含大量生成物与备份）。
