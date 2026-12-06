---
title: 纸上剧场（Paper Theatre）
repo: limin112/paperX
license: 未声明（仓库无 LICENSE 文件）
language: JavaScript
gh_stars: 5
pushed: 2026-12-05
added: 2026-12-06
met: 开箱即用, 维护活跃, 文档充分, 有示例
why_runs: Node 22 以上、Chrome、ffmpeg 装好后 npm install && npm start，浏览器打开 http://localhost:5183/workbench.html，填参考图、旁白与时长就能出片，首次生成素材要先下载模型、约 3–4 分钟
why_alive: 2026-12-05 建仓，当天即有提交，是最新公开的项目
why_docs: README 逐条写清 Fast/Full 两种流程、环境依赖、工作台操作、常见问题；docs/ui-guide.md 有界面截图说明，SKILL.md 面向 OpenCode 智能体
why_release: 仓库没有任何 release 或 tag
why_demo: 自带 13 个故事、53 个角色、37 个地点、414 个剪纸元素与 5 套画风，可在工作台直接选；线上也有一份可交互的样本
one_liner: 把童话文本做成剪纸风插画、分镜与配音，再拼成竖屏短片。
tags: 视频, 插画, 剪纸, AI, 工具
---
## 解决的问题

想要童话绘本那种纸质剪贴质感，素材要么买现成图库，要么一张张画。真做视频时还要把角色、场景、道具按镜头拆开，画面与旁白对时间轴，口型与动作不能穿帮。

paperX 把这件事压成「选故事 → 生成素材 → 排分镜 → 配音 → 合成」一条链。它自带一套剪纸画风的素材库（13 个故事、53 个角色、37 个地点、414 个元素、5 套画风），素材按图层拆好，可以被分镜直接引用；工作台里改旁白、换画风、调镜头，最后导出竖屏 MP4。也提供面向 OpenCode 的 Step 5 Skill，让智能体按剧本自动排片。

## 评分依据

- **开箱即用**：Node 22+、Chrome、ffmpeg 装好后 `npm install && npm start`，浏览器打开工作台即可；Fast 流程不下载视频模型也能预览。
- **维护活跃**：2026-12-05 建仓并有提交。
- **文档充分**：README 写了两个流程的差别、依赖、工作台操作与常见问题；docs/ 有界面指南，SKILL.md 写智能体怎么用。
- **版本规范**（未通过）：无 release、无 tag。
- **有示例**：13 个故事与 414 个元素随仓库附赠，工作台可直接选；线上也放了样本。

## 注意事项

**没有许可证**：仓库根目录没有 LICENSE，按默认版权「保留所有权利」处理，商用前必须联系作者；README 也没提授权范围。

配音只有 macOS 路径：默认用系统 `say` 命令生成口播，Windows 与 Linux 要自己接 TTS。

模型要另配：素材生成走图像模型服务，README 给了接口与环境变量，没给免费用量；首次运行要下载模型，磁盘与时间都要留余量。

平台绑定：Step 5 Skill 面向 OpenCode，换成别的智能体要自己改 SKILL.md 里的调用约定。

## 不适用场景

- 商业用途未获授权的团队。
- 需要稳定批量出片的生产环境（项目刚公开，接口未定型）。
- 没有 macOS 又不想接第三方 TTS 的用户。
