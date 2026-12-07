---
title: Freehand
repo: microsoft/FreeHand
license: MIT
language: Python
gh_stars: 4218
pushed: 2026-12-06
added: 2026-12-07
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: macOS / Linux 上一行 install.sh 或 pip install freehand-ai 即可装上，freehand login 用 ChatGPT Plus/Pro 或 API key 登录后就能在项目目录里开跑；另有 web 界面和桌面 app
why_alive: 2026-11-17 建仓，12-06 仍在提交，12-03 到 12-06 连发 v0.1.0 到 v0.1.3 四个版本
why_docs: docs/ 下有 usage、config、gateway、benchmarks、security、container、acp、web-ui、workbench 九篇专题文档，README 六种语言，配 arXiv 论文
why_release: v0.1.0 到 v0.1.3 四个正式 release，语义化版本，latest 指向 v0.1.3
why_demo: README 内嵌桌面端实机演示（GPT-6-astra 读代码、加函数与七个测试、跑通 12 个用例），另有基准对比图与项目主页
one_liner: 微软的极简 agent harness：约 200 词运行时说明、一个 bash 工具、模型自己管理上下文与超时，只留一个成本/上下文的计量器，在前沿模型上分数最高、成本最低，但没有沙箱。
tags: agent, CLI, coding-agent, harness
---
## 解决的问题

主流编程 agent 把大量决策提前写死：系统提示规定怎么拆任务，二十来个预设工具规定怎么动手，固定超时规定命令跑多久，到阈值就自动压缩上下文。这些设定对弱模型是拐杖，对前沿模型却成了笼子——模型还没看到任务，做法已经被定死了。

Freehand 走反方向：给模型一段约 200 词的运行时描述、一个 `bash` 工具，把上下文、超时、任务策略全部交给模型自己决定，每轮结束只回一个计量器（上下文大小、token、成本、耗时）。人类这一侧反而做全了：终端、浏览器（`freehand web`）、桌面 app 三端共享同一会话与设置，支持流式 Markdown、打断、会话续接、逐轮撤销、模型切换、成本与上下文展示、HTML 导出，还能用 `freehand acp` 把同一个 agent 接到编辑器和别的本地客户端。

## 评分依据

- **开箱即用**：macOS / Linux 一行 `curl -LsSf .../install.sh | sh`（自动装 uv 与 Python 3.12），或 `pip install freehand-ai`；`freehand login` 用 ChatGPT Plus/Pro 登录即可开工，也可换 API key。
- **维护活跃**：2026-11-17 建仓，12-06 仍有提交；v0.1.0（12-03）、v0.1.1（12-03）、v0.1.2（12-04）、v0.1.3（12-06）四连发。
- **文档充分**：`docs/` 覆盖用法、配置、网关、基准复现、安全模型、容器隔离、ACP、Web UI、Workbench；README 提供英、中、日、韩、法、西六种语言；另附 arXiv 论文 2612.02442。
- **版本规范**：四个正式 release，0.1.x 语义化版本，latest 指向 v0.1.3。
- **有示例**：README 内嵌桌面端完整演示（一段"给 textkit 加 word_count 函数与测试"的真实会话，22 秒 2 倍速），配基准对比图与 `microsoft.github.io/FreeHand` 项目页。

## 注意事项

**没有沙箱，也不问一句。** 模型执行的命令带着你的文件、网络、凭据与环境变量运行，不弹确认，这是官方明说的设计而不是疏漏。跑来路不明的代码前先套容器或虚拟机（`docs/container.md` 有做法），并把仓库内容当不可信输入——`AGENTS.md` 与项目 skill 只在你信任过的目录里加载。

**只支持 macOS 与 Linux。** 终端与 Web 界面可以在 WSL2 里跑；原生 Windows 明确写着 coming soon。桌面 app 是需要自签名的 beta，macOS 装完要先 `xattr -cr` 清一次隔离属性。

**必须配前沿模型才占优。** 作者自己给了反例：Terminal-Bench 4 上，换成 GPT-6 Sol、Claude Sonnet 5.5、DeepSeek V4.1 Flash 时，各自的官方 harness 分数反而更高（如 DeepSeek 28.9% vs Freehand 23.8%）。它的优势来自"模型能自己做出好决策"，弱模型喂不出这个前提。

**成本按量计。** 基准里每任务 $0.19–$8.76 不等，ChatGPT 订阅之外的 API 调用要自己盯计量器；自动上下文压缩默认关闭，模型自己剪历史，剪坏了要手动兜底。

**Alpha 阶段。** 版本号 0.1.x，接口与配置（`config.json`、`.freehand/` 目录结构）都可能变。

## 不适用场景

- 想在原生 Windows 上直接用（现在只能 WSL2）。
- 在不可信仓库或生产凭据环境里无人值守地跑（无沙箱、无确认）。
- 用便宜小模型跑量的场景：这时传统 harness 更划算。
- 需要开箱即带任务模板、规则与审批流的团队工作流：它刻意不提供这些。
