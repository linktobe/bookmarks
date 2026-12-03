---
title: Supermemory
repo: supermemoryai/supermemory
license: MIT
language: TypeScript
gh_stars: 31996
pushed: 2026-12-02
added: 2026-12-03
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 官方脚本一条命令拉起本地服务，默认监听 6767；也可 npx supermemory local，或按发布页的 compose.yaml 走容器
why_alive: 最近一次提交于 2026-12-02，server-v0.0.9 于 2026-10-12 发布
why_docs: README 给出 TypeScript 与 Python 两版最小调用、MCP 配置与两条自托管路径，docs 站另有升级与备份说明
why_release: 以 server-v0.0.9 的形式标注包名与语义化版本，附预编译二进制、安装脚本与 compose.yaml
why_demo: apps/sdk-playground 与 apps/memory-graph-playground 是可直接运行的示例应用，前者一个界面切七种 SDK 接入方式
one_liner: 给 AI 装长期记忆与用户画像：从对话里抽事实、处理矛盾与过期，一次调用同时拿到画像与检索结果。
tags: AI, 记忆, RAG, 自托管
---
## 解决的问题

对话型 AI 没有跨会话的记忆。常见的补法是拼接完整历史、外挂向量库、自己切块与写提示词，结果要么上下文爆掉，要么检索回来的片段对不上人。

Supermemory 把这一层做成一个引擎：从对话与文档里抽取事实，维护每个用户的静态画像与近期动态，处理信息更新与相互矛盾的说法，让过期内容自动失效，再按需返回混合检索结果——知识库文档与个人上下文在同一次查询里排序。连接器负责把 Google Drive、Gmail、Notion、OneDrive 与 GitHub 的内容持续同步进来，提取器覆盖 PDF、图片 OCR、视频转写与按 AST 切分的代码。

对外有三种用法：给编码助手装插件或 MCP，让它在多轮之间记住偏好与项目；用 npm 或 pip 的客户端接云端 API；或者下载预编译二进制在本机跑一份完整服务。README 自称在 LongMemEval、LoCoMo、ConvoMem 三项记忆基准上均为第一，Recall@15 达 95%、上下文压缩率 99.4%、画像生成约 50 毫秒；这些是项目自己的说法，页面上未附带复现命令。

## 评分依据

- **开箱即用**：安装脚本、npx 与容器三条路都在，首次启动自动建库并打印本地 API key。
- **维护活跃**：最近一次提交于 2026-12-02。
- **文档充分**：README 有 TS/Python 最小示例与 MCP 配置，docs 站分快速上手、自托管、配置三块。
- **版本规范**：正式发布以 `server-v0.0.9` 标注，附二进制与校验和。
- **有示例**：两个 playground 应用直接可跑。

## 注意事项

本地服务在首次启动时会建图引擎并下载本地嵌入模型（默认 `Xenova/bge-base-en-v1.5`，不需要额外 key），之后从 6767 端口提供服务；把客户端的 `baseURL` 指过去即可，其余 API 与云端一致。自 0.0.9 起，即使访问 localhost 也要带 API key，可用容器内的 `/data/api-key` 或首次启动时打印的值。

平台支持有缺口：0.0.9 只发布 macOS（arm64/x64）与 Linux（arm64/x64）的原生二进制，Windows 原生版本按发布说明仍停在 0.0.8；Docker 镜像也只有 Linux amd64 与 arm64 两种。Windows 用户要么退回旧版，要么用 WSL 或容器。

模型不在仓库里：首次启动会走一遍向导，让你填 OpenAI、Anthropic、Gemini 或任意兼容端点；要完全离线得再接 Ollama。URL 抓取走的是托管读取服务，纯离线场景只能喂本地文件与文本。

仓库是 monorepo，`bun install` 后跑起来的是整个工作区（Web 控制台、MCP、两个 playground），并不等于把产品部署到生产；README 里的自托管指引才是正式路径。

## 不适用场景

- 只需要单轮问答、不打算跨会话保留用户信息的产品。
- 完全离线，且不愿接受任何托管抓取服务与首次模型下载的环境。
- 需要一个已经跑满 SLA 的记忆服务：仓库给的是可自托管的实现，托管版才是带保障的产品。
