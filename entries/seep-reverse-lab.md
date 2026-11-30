---
title: Seep Reverse Lab
repo: angusdevgo/Seep-Reverse-Lab
license: GPL-3.0
language: Lua
gh_stars: 2386
pushed: 2026-11-23
added: 2026-11-30
met: 维护活跃, 文档充分, 版本规范
why_runs: 未通过：克隆下来没有能直接跑的程序，要装进 Pi Agent 或 DeepSeek Harness 才出现能力，仓库本身 881 MB
why_alive: 最近一次提交于 2026-11-23，v1.15.0 发布于 2026-11-09
why_docs: INSTALL.md 把 Pi 与 DSH 两条接线分开写，MANUAL/ 下 14 篇 SOP，README 中英双语
why_release: v1.15.0 三段式版本号，Release 附 DSH 接线包 tgz 与 shasum
why_demo: 未通过：演示是截图与文字转写，14 个范式为脱敏复盘，仓库内没有可运行样例
one_liner: 把逆向工具链、294 篇实战笔记与 38 个 MCP 工具塞进 agent，用 lab: 开会话级开关。
tags: 逆向, 安全, 安卓, 工具链
---
## 解决的问题

逆向工程的活，难处通常不在某一个工具，而在工具之间的缝：Radare2 看二进制、JADX 反编译 DEX、Apktool 拆资源、Frida 挂运行态、IDA 看伪代码，各有各的输出格式与调用方式；再加上「这一类壳怎么脱」「这个授权校验归服务端还是客户端」这类经验，散在笔记、群聊与个人记忆里。

Seep 把这些收进一个工作台，交给 agent 编排。对外是 38 个 MCP 工具（Radare2、JADX、Apktool、Frida、一个自己写的 PE 引擎，以及知识库检索），对内是一套纪律：`lab:` 显式开启（DSH 里是模型选择器左边那个按钮），状态只活在当前会话，新会话默认关闭；`softseep` 先判平台（Windows PE、Android APK、Linux ELF、Web），再判 9 类任务，走 7 道闸（G0–G6）决定动不动手；动手前先 `seep_kb_search` 查 294 篇实战笔记，避免从头写脚本。

真正做出产品感的是 CWE-602 这条线：客户端授权审计。判定一个功能锁是「本地布尔」还是「服务端裁决」，不靠读代码猜，靠飞行模式、回环劫持、时间戳偏移三组实验；确认归客户端之后，再按 14 类脱敏范式选手段——等长二进制补丁（改完重算校验和并从磁盘回读验证）、AOB 特征码唯一性判定、DLL 搜索顺序劫持（保住宿主原本的 Authenticode 签名）、Frida 脚本自愈（失败三次后结构化交接），以及 .NET、Unity IL2CPP、PyInstaller、Flutter AOT 各自的路线。交付物固定三段：漏洞与风险（确切 RVA 或偏移、调用链、CWE 映射）、复现与 PoC、纵深防御建议。

工程量也不小：657 MB 预置工具链（jadx 1.5.6、radare2 5.9.8、apktool 2.11.0、Frida 模板、IDA 桥、js-reverse、可选 playwright），四份上游镜像（apk-reverse、open-tgtylab、open-reverselab、exe-reverse）带声明式同步规则与越界检查，64 项自检，DSH 侧另有专项核对。

## 评分依据

- **开箱即用**：未通过。克隆下来没有能直接跑的程序，要装进 Pi Agent 或 DeepSeek Harness 才出现能力，仓库本身 881 MB。
- **维护活跃**：最近一次提交于 2026-11-23，v1.15.0 发布于 2026-11-09。
- **文档充分**：INSTALL.md 把 Pi 与 DSH 两条接线分开写，MANUAL/ 下 14 篇 SOP，README 中英双语。
- **版本规范**：v1.15.0 三段式版本号，Release 附 DSH 接线包 tgz 与 shasum。
- **有示例**：未通过。演示是截图与文字转写，14 个范式为脱敏复盘，仓库内没有可运行样例。

## 注意事项

体积是第一个门槛。仓库 881 MB，其中 657 MB 是工具链，clone 与首次安装都要等；装完还要重启 agent 会话，新的 skills 与扩展才会加载。它不是下下来双击就能试的东西。

只验证了两个宿主：Pi Agent 与 DSH，各走各的接线——Pi 写 `mcp.json` 并复制 skills，DSH 装一个 45 KB 的 npm 接线包。文档写得很清楚：一份内容、两套接线；换别的 agent 要自己接 MCP 与提示词。

它内置了绕开模型拒答的设计：`BLOCK_NONE` 注入、敏感术语改写、认知重定向；DSH 插件还把单次工具超时设到 900 秒，因为默认 60 秒会把长任务截断。这是功能的一部分，但也意味着工具会主动把「破解」叙述成「授权审计」。

用途边界得自己守。14 个范式拆的是商业软件的功能锁、序列号、试用期与在线授权，作者用「已授权安全研究」框定用途，README 与 Release 都写着要书面授权、隔离环境、不打生产。落到实际，未经授权去改别人的客户端授权校验，在国内可能触及破坏计算机信息系统与侵犯著作权——界线不在工具，在授权文件。

跨平台有缺口：`aotopsy`（Flutter AOT）只支持 Windows；8 个 `seep_web_*` 工具驱动 PowerShell 脚本，Unix 上要先装 pwsh 7。缺外部能力包（ffmpeg、frida、APKiD、nuclei、ffuf）时，工具返回修复提示、自检标 DEGRADED 而不是报错，容易让人以为一切正常。

更新走 `update.ps1` / `update.sh`，它会 stash、pull、备份配置、增量同步；只 `git pull` 不会更新已装进 agent 目录的 skills。许可证 GPL-3.0，改完分发要开源。

## 不适用场景

- 只想静态看一眼某个二进制——radare2 或 Cutter 更直接。
- 需要的是合规的渗透测试流程与报告，面向服务端与网络层。
- 团队没有隔离环境，打算在办公机上直接跑。
