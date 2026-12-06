---
title: Cua
repo: trycua/cua
license: MIT（主体；Cua Spaces 与 Cua Driver Bench 为 FSL-1.1-MIT）
language: Rust + Python + TypeScript
gh_stars: 34392
pushed: 2026-12-05
added: 2026-12-06
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 评测组件 cua-bench 只要 Python 3.12/3.13 与 uv，uv tool install 'cua-bench[browser]' 装好后 cb run example_tasks/hello_file_env 就能出一条评测结果，按 README 说法这条路径不需要 VM、Docker 或模型 key
why_alive: 收录前一天（2026-12-05）仍连着发布 cua-spaces-v0.41.55 至 v0.41.59 与 cua-sdk-v0.31.16，仓库当天还有提交
why_docs: cua.ai/docs 分 Spaces、Driver、Lume、SDK、Bench 五条路径，每条都有 quickstart 与 CLI 参考；README 对每条路径都写明"第一个结果"该做什么
why_release: 正式发布按 cua-spaces-v0.41.59、cua-sdk-v0.31.16 编号，三段式语义化版本，预发布另有标注
why_demo: libs/cua-bench/example_tasks 下有 hello_file_env、basic_gui_env、2048_env、minesweeper_game_env 等七个可直接 cb run 的任务，另有 examples/external_collector.py 与 README 里的 Python 沙箱代码
one_liner: 给 agent 一台能操作的电脑：本地虚拟机、跨系统桌面驱动、沙箱 SDK 与评测集，全在同一个仓库。
tags: Agent, 桌面自动化, 沙箱, 评测
---
## 解决的问题

让 AI 自己操作电脑，卡人的不是模型，是环境：要有一台可随时重建的桌面、一条能把截图和键鼠输入喂给模型的通道、一套能判对错的评测集，还要能同时开几十台并行跑。过去这几块要自己用 VM、容器、RPA 和自建评分脚本拼起来，拼完还不通用。

Cua 把这件事拆成可组合的几层。底层是 Lume：在 Apple 芯片上用 Virtualization.framework 管本地 macOS 与 Linux 虚拟机，一条命令建 VM、启动、SSH 进去。往上是 cua SDK 与 `cua` 命令行：同一个接口既管本地 VM，也管 gVisor 容器，还能把另一台电脑通过中继接进来（`cua host setup`）。再往上是 cua-driver：在 macOS、Windows、Linux 上给 agent 提供检查与操作原生应用和浏览器的手段，可接 CLI、MCP 或 SDK，Claude Code、Codex、Cursor 这类工具能直接挂上去。最上层是 Cua Spaces（团队共享桌面、把登录状态的应用"传送"进沙箱、多人各自一个光标）与 Cua Bench（建任务、跑参考解、打分、导出轨迹），另有一组 CUA-S1 小模型做表单类决策。

## 评分依据

- **开箱即用**：不必先碰虚拟机——cua-bench 用 Python 3.12/3.13 加 uv，`uv tool install 'cua-bench[browser]'` 装完，`cb run example_tasks/hello_file_env` 就得到一条带分数的评测结果，README 明说不需 VM、Docker 或模型 API key。
- **维护活跃**：2026-12-05 一天内连发 cua-spaces-v0.41.55 到 v0.41.59 五个正式版，外加 cua-sdk-v0.31.16，仓库同日有提交。
- **文档充分**：cua.ai/docs 按 Spaces、Driver、Lume、SDK、Bench 分五条线，各有 quickstart 和 CLI 参考页；README 对每条线都给了"第一个结果"的具体操作，安装脚本的选项另有 README。
- **版本规范**：发布用 `cua-spaces-v0.41.59`、`cua-sdk-v0.31.16` 这类三段式版本号，正式版与预发布分开标注。
- **有示例**：仓库内 libs/cua-bench/example_tasks 有 hello_file_env、basic_gui_env、test_notepad_env、2048_env、minesweeper_game_env 等七个任务可直接跑，tasks/ 下另有 OSWorld、WebArena 系数据集的适配。

## 注意事项

许可证分三层：仓库主体（SDK、CLI、cua-driver、Lume）是 MIT；Cua Spaces 与 Cua Driver Bench 用 FSL-1.1-MIT，源可用、可自建，但不许拿去做与官方竞争的托管服务，发布满两年后转 MIT；可选的 `cua-som` 包是 AGPL-3.0。商用前要看 legal/LICENSING.md 里的分目录清单，不能只看根 LICENSE。

平台绑定：Cua Spaces 要 macOS 26 或更高；Lume 只跑在 Apple Silicon 上，Windows 与 Linux 机器用不了这条本地 VM 路径。Windows 侧目前只有 cua-driver 的桌面操作能力（PowerShell 一行装），没有对等的本地 VM 管理。

体量与维护成本：仓库约 830 MB，monorepo 里塞了 SDK、macOS 应用、Swift 流媒体、评测集、K8s 镜像等十几条线，1663 个 open issue，读代码要先认路，按 libs/ 下的子 README 走。

云服务已下线：Cua Cloud 结束，cua-bench 的 `--on cloud` 会直接报错指向公告；托管路径只剩 Cua Spaces 的商业版（个人免费，Pro 18 美元/月，Teams 30 美元/席位/月）。

安全边界：这些组件本质是把"操作你的电脑"这件事交给 agent，桌面权限、登录态、Keyvault 里的会话都随之暴露。CUA-S1 的 SECURITY.md 里写明模型只做有界决策、动作边界由应用代码控制，真跑生产前值得先读一遍。

## 不适用场景

- 只想让模型回答问题、不需要它点鼠标的场合。
- 只有 Windows 或 Linux 机器、又想用本地虚拟机而非容器的场景（Lume 不支持）。
- 不愿意在本机装虚拟机或容器运行时的环境。
- 需要开箱即用的成品 Agent 产品、不想自己接 harness 的用户。
