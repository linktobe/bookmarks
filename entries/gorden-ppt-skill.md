---
title: Gorden PPT Skill
repo: GordenSun/GordenPPTSkill
license: 自定义非商业许可（LICENSE 存在但 GitHub 识别为 NOASSERTION，禁止商业使用与二次分发）
language: Python
gh_stars: 4304
pushed: 2026-06-22
added: 2026-12-06
met: 开箱即用, 维护活跃, 文档充分, 有示例
why_runs: 装好 python-pptx 1.0+ 后选定一个模板，写一份 edits.json，跑 python3 scripts/build_pptx.py 就能出真正的 .pptx，渲染预览才需要 LibreOffice 与 poppler
why_alive: 建仓于 2026-05-27，最后一次提交在 2026-06-22，仍在半年窗口内
why_docs: README 给依赖检查、命令行三步与字体配置，SKILL.md 是给智能体看的入口，templates/INDEX.md 按场景推荐模板，references/ 另有编辑 Schema、工作流与自定义模板说明
why_release: 仓库里只有 VERSION 文件写着 1.0.0 与 CHANGELOG，没有任何 release 或 tag
why_demo: assets/ 有 3 张实际生成的页面截图，templates/ 下 17 套模板各自带 template.pptx、detail.json 与说明，可直接打开或构建
one_liner: 给 AI 助手装一个做 PPT 的技能：17 套中文模板，写 JSON 就能生成版式完好的原生 PPTX。
tags: PPT, 模板, Agent, Skill, 办公
---
## 解决的问题

用 AI 生成 PPT，多数方案最后给的是 HTML 或图片，要么导入 Power Point 就散架，要么只能看不能改。真正的痛点在于：模板的版式、字号、配色、占位符关系都在母版里，模型看不见，也就改不动。

这个技能把「模板」和「内容」分开：模板是人工调好的 PPTX，每个模板配一份 detail.json 描述各页结构；内容写成 edits.json（哪一页、哪个形状、放什么文字），由 python-pptx 做非破坏性替换——只改文字、不动版式，生成出来在 PowerPoint 里仍可继续编辑。17 套模板覆盖商务总结、数据可视化、咨询风格、答辩论文、党政学习、比赛路演等中文常见场景。

## 评分依据

- **开箱即用**：装 python-pptx 后选模板、写 edits.json、跑 build_pptx.py 三步出片，脚本自带参数说明；渲染预览才额外需要 LibreOffice 与 poppler。
- **维护活跃**：2026-05-27 建仓，2026-06-22 有提交，仍在半年窗口内。
- **文档充分**：README 有依赖检查与命令行示例，SKILL.md 面向智能体，templates/INDEX.md 按场景推荐，references/ 有 Schema、工作流与自定义模板教程。
- **版本规范**（未通过）：只有 VERSION 文件与 CHANGELOG，没有 release、没有 tag。
- **有示例**：assets/ 有三张实拍生成效果图，17 套模板本身带 template.pptx 与 detail.json，可直接打开构建。

## 注意事项

**这不是开源许可**。README 写明「仅供个人学习与研究，禁止任何商业用途」，致谢里另写「禁止任何二次分发」；根目录 LICENSE 的内容 GitHub 无法识别为常见协议（NOASSERTION）。拿它做商业交付、二次分发模板或打包进自己的产品，都不在授权范围内。作者另提供付费的私有模板定制。

模板字体依赖微软雅黑：模板里大量使用，Linux 与 macOS 要配 fontconfig 别名或装替代字体，否则排版会挤行。

内容要自己写对：edits.json 的字段与层级要按 references/pptx-edit-schema.md 填，写错会静默丢页或覆盖错形状；生成后建议用渲染脚本出预览核对。

自动更新会改仓库：check_update.py 与 apply_update.py 会按 manifest.json 拉新版本，模板与脚本可能一起变，介意的话关掉更新或锁版本。

## 不适用场景

- 任何商业用途或对外交付。
- 需要自定义品牌模板又不想付费定制的团队。
- 只想要一键生成、不愿写 JSON 的用户。
