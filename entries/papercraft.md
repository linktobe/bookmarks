---
title: Papercraft
repo: xikhar/papercraft
license: MIT
language: JavaScript
gh_stars: 2220
pushed: 2026-11-28
added: 2026-12-01
met: 维护活跃, 文档充分, 有示例
why_runs: 未通过：它是一份 Agent Skill，要装进 Claude Code、Codex 这类宿主才会生成画面，单独 clone 看不到效果
why_alive: 最近一次提交于 2026-11-28；项目 2026-11-21 才创建
why_docs: SKILL.md 写清材料模型、结构类型、镜头与检查流程，references 按主题拆成十几份
why_release: 未通过：没有 Release，也没有版本号体系，更新只体现在提交里
why_demo: assets/templates 里两套模板与 structures.html 可直接起静态服务器查看，examples/ 另有两个现成场景
one_liner: 把网页、小游戏与动画做成手工立体书风格的 Agent Skill，附 three.js 与 Canvas 两套模板。
tags: 智能体, 前端, 3D
---
## 解决的问题

网页、小游戏与动画里想做出「手工立体书」的质感，难点不在建模，而在材质与镜头的一整套参数：卡纸要哑光，每一块印刷都要像分层拼贴，切边是细的深色线、受光侧还有一道浅高光，阴影带环境色，镜头是俯视的移轴微距，动作要像纸被铰链慢慢顶起。再加上角色卡纸之间不能互相穿插、不同画幅要保持构图——这些经验通常散在各个项目里，换一个人就要重调一遍。

Papercraft 是一份 Agent Skill：把这套做法写成规范，配好可直接引用的库与模板，让支持 Agent Skills 的编码智能体按主题生成纸艺场景。它给的不只是提示词，还包括结构类型（插接十字、分层平板、折盒与棱柱、穹顶、印刷水面，以及可走上去的甲板、桥与楼梯）、纸张运动（弹簧、风摆、固定时钟、行走场）、程序化纸声与音乐、天气与生物，以及取景与导出。

仓库里能直接用的部分：`assets/lib` 六个 JS 库；`assets/templates` 的 three.js 与 Canvas 2D 两套模板，各带一个可替换的示例场景；`gallery` 五个完整世界与十六张方向图；`scripts/capture.py` 用 Playwright 渲染静帧与带声音的 MP4。安装是 `npx skills add xikhar/papercraft`，或把 `skills/papercraft` 拷进宿主的 skills 目录。

## 评分依据

- **开箱即用**：未通过。它是一份 Agent Skill，要装进 Claude Code、Codex 这类宿主才会生成画面，单独 clone 看不到效果。
- **维护活跃**：最近一次提交于 2026-11-28；项目 2026-11-21 才创建。
- **文档充分**：SKILL.md 写清材料模型、结构类型、镜头与检查流程，references 按主题拆成十几份。
- **版本规范**：未通过。没有 Release，也没有版本 tag，更新只体现在提交里。
- **有示例**：assets/templates 里两套模板与 structures.html 可直接起静态服务器查看，examples/ 另有两个现成场景。

## 注意事项

它是 skill，不是应用。没有 Claude Code、Codex、Cursor、Gemini CLI 这类支持 Agent Skills 的宿主，就只剩一个 JS 库和一堆文档；安装命令只负责把文件放进宿主，生成效果取决于宿主模型。

仓库没有 Release 与版本号，SKILL.md 的规则、库的 API 与目录结构都随提交变。团队要用就锁 commit，别跟 main 漂。

出片质量受参考图影响很大。给一张纸模照片，它会照着重建；只给主题，容易做成同质化的「纸感滤镜」。`gallery` 是源游戏的成品，README 明确说不是拿来抄的内容，商用前自己确认素材来源。

模板可以直接看，但渲染视频要装 Playwright + Chrome 与 ffmpeg；3D 场景对 GPU 与移动端不轻。生成结果里的文字、UI 与版权素材要自己校对——图像生成是可选步骤，纯代码也能做，但要做到能交付仍要人工过一遍。

## 不适用场景

- 想要现成网站模板或成品小游戏。
- 用的工具链不支持 Agent Skills。
- 需要稳定版本号、changelog 与长期兼容承诺。
