---
title: Ollama
repo: ollama/ollama
license: MIT
language: Go
gh_stars: 188957
pushed: 2026-12-03
added: 2026-12-03
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 一条安装脚本即可装好（macOS/Linux 用 curl，Windows 用 irm 装 ps1），装完 ollama run gemma4 就能对话，默认在本机 11434 端口起服务
why_alive: 当天仍有提交（2026-12-03），正式版 v0.40.19 于 2026-11-26 发布，之前两天连着出了 0.40.18 与 0.40.17
why_docs: README 给全三平台安装命令、REST API 的 curl 示例、Python 与 JavaScript 两版最小调用，docs/ 另有 CLI、API、Modelfile、导入模型、GPU 与故障排查专页
why_release: 正式版按 v0.40.19 编号，三段式语义化版本，另有 -rc 预发布线单独标注
why_demo: api/examples 下有 chat、generate、generate-streaming、multimodal、pull-progress 五个可直接 go run 的示例，docs/examples.md 另收 Python 与 JS 侧的例子
one_liner: 在自己的电脑上跑开源大模型：一条命令装好、拉起模型，顺手给出 REST API 与 OpenAI 兼容层。
tags: AI, 本地部署, 大模型, 工具
---
## 解决的问题

在本机跑开源模型，过去要自己配推理后端：装编译工具链、下量化权重、处理 GPU 驱动与显存切分、起一个 HTTP 服务、再给前端接上。每一步都能卡住人。

Ollama 把这套收敛成两条命令：装好之后 `ollama run gemma4`，模型自动下载并按机器情况加载；后台进程在 11434 端口提供 REST API，另有 OpenAI 兼容接口，Claude Code、Codex、Copilot CLI、OpenCode 这类工具可以直接把 base URL 指过来用，`ollama launch claude` 就是替你做这件事的快捷命令。Python 与 JavaScript 各有一个薄客户端，`Modelfile` 用来固化系统提示词、模板与参数，模型库按名字拉取。推理后端是 llama.cpp，Apple 芯片另走 MLX 路径。

自 2026 年的版本起，它还把自己接进了云端：README 的说法是本地或云端都能拿到最新开源模型，`ollama launch` 系列命令覆盖编码助手与 OpenClaw 这类个人助理场景。

## 评分依据

- **开箱即用**：安装脚本一条命令，`ollama run` 直接进对话，不需要注册账号或填 key。
- **维护活跃**：收录当天仍有提交，正式版保持两天一版的节奏。
- **文档充分**：安装、CLI、REST API、Modelfile、模型导入、GPU 支持各有专页，README 里的 curl 与 SDK 调用可直接照抄。
- **版本规范**：v0.40.19 为正式发布，rc 线单独以 `-rc` 后缀标注。
- **有示例**：仓库内 api/examples 有五个 Go 示例，覆盖对话、流式生成、多模态与拉取进度。

## 注意事项

硬件决定体验：仓库只给推理框架，显存与内存要自己够。装得下参数量的模型才能跑在 GPU 上，不够就退回 CPU，速度差一个量级；量化等级（q4 之类）在拉模型时就要选好，改档等于重新下载。文档的 GPU 页按厂商列了支持情况，老显卡与核显要查那一页再决定。

端口与鉴权：默认只监听本机 11434，没有内置鉴权。把 `OLLAMA_HOST` 改成对外地址前，最好前面加一层带鉴权的反代，否则同网段任何人都能调用你的模型。

"本地"与"云端"是两个入口：`ollama run` 走本机推理，模型与对话不出机器；但新版 `ollama launch` 接云端模型时数据会发到服务方。给公司代码、病历之类材料用之前，先确认当前用的是哪条路径。

许可证只覆盖框架：Ollama 本体 MIT，拉下来的每个模型各有自己的许可证，Gemma、Llama、Qwen 等条款不同，商用前要逐个看，不能拿框架的 MIT 当模型授权。托管的云服务另有账号与额度。

体积与构建：仓库约 98 MB，自己从源码编要 Go、CGO 与 CMake，llama.cpp 与 MLX 都在里面；日常用下 release 里的预编译包即可。另有官方 Docker 镜像 `ollama/ollama` 可走容器。

## 不适用场景

- 多租户、要吞吐与并发保障的生产推理服务：那是 vLLM、SGLang 这类专用服务端的领域。
- 只为了试一次模型效果：网页版或 API 按量付费比下载几十 GB 权重更省事。
- 要微调权重：Ollama 负责跑推理与打包模型，训练与微调不在它的范围内。
