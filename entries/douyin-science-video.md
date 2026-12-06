---
title: 抖音故事化知识视频
repo: Bruce-7/douyin-science-video
license: MIT
language: Python
gh_stars: 26
pushed: 2026-12-04
added: 2026-12-06
met: 维护活跃, 文档充分, 有示例
why_runs: 克隆后要装 Python 3.13、NumPy/Pillow/OpenCV/SciPy/fontTools、FFmpeg、Remotion 4.0.518，并在 Codex 会话里按 SKILL.md 推进，正式配音还绑 Apple Silicon 的 MLX 与 Qwen3-TTS，单独跑一条命令看不到成片
why_alive: 建仓于 2026-12-04，当天即有提交，属于刚公开的新项目
why_docs: README 把每个阶段（查证、口播稿、配音、字幕对齐、分镜、逐笔动画、合成）需要的环境、命令、环境变量与验收方式分开写，另附 SKILL.md 与 references/local-env 说明
why_release: 仓库没有任何 release 或 tag
why_demo: demo/ 下有 33 秒成片 whiteboard-showcase.mp4、对应封面 png 与可复现的 render.py，正文另给了一条小型绘制示例命令
one_liner: 给 Codex 一个历史或生活问题，做成旁白讲到哪、白板就画到哪的中文竖屏知识视频。
tags: 视频, AI, Codex, Skill, 白板动画
---
## 解决的问题

知识类竖屏视频的难点不在选题，在"边讲边画"：手写板动画、人物与地图按解说顺序出现、字幕对到真实配音时间轴上、画过的内容还得留在原位供后续指认。人工做要同时管脚本、素材、时间轴和渲染四套东西。

这个项目把这些拆成一组可交接的中间产物：事实核查记录、口播稿、WAV、字幕时间轴、分镜、逐笔动画与最终 MP4 都按阶段落盘，改一张图能找到它的源图和轨迹，改旁白能按新音频重新对齐。制作由 Codex 按 SKILL.md 驱动，人只负责选题与关键验收，最后交给 FFmpeg 与 Remotion 合成。

## 评分依据

- **开箱即用**（未通过）：克隆后第一件事是让 AI 检查本机环境并按表补齐依赖；正式配音只提供 Apple Silicon Mac 的 MLX + Qwen3-TTS 路径，Windows 与纯 CPU 机器只能跑无声演示。
- **维护活跃**：2026-12-04 建仓，同日有提交。
- **文档充分**：README 按阶段列依赖与命令，SKILL.md 写分工，references/ 里另有一份本地环境与可配置资源说明。
- **版本规范**（未通过）：没有 release 也没有 tag。
- **有示例**：demo/ 里有 33 秒成片与封面，render.py 可复现，正文给了可直接粘的小型绘制命令。

## 注意事项

发布版只验证过一套环境：Python 3.13.2、Node.js 24.11.1、Remotion 4.0.518、FFmpeg 8.1.2、WhisperX 3.8.6、MLX Audio 0.5.0，作者写明是 macOS 记录，其他平台组合未验证。Remotion 对组织使用有单独许可，企业用要自己核对。素材版权自己负责：正文插画、配乐、音效都要求可商用来源。机械校验只保证字幕、图层与渲染参数自洽，事实准确性和成片观感要人确认。

## 不适用场景

- 没有 Codex 或类似编程智能体会话的环境。
- 只想要剪辑软件模板、不想跑脚本的团队。
- 需要批量日更、要求稳定产能的生产线。
