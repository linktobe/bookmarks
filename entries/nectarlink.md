---
title: NectarLink
repo: offhive/nectarlink
license: GPL-3.0
language: Rust
gh_stars: 11718
pushed: 2027-01-02
added: 2027-01-02
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 两端均为开箱安装包（Windows/Linux/macOS 预览 + Android APK），装好配对即可互通，无需账号
why_alive: 最近一次提交于 2027-01-02
why_docs: README 与 docs/ 提供入门指南、Linux 一键安装脚本、各发行包与 Flatpak 方式说明，另有简体中文文档
why_release: 当前版本 v0.1.8，有正式 Release 且版本号遵循语义化版本
why_demo: 仓库含桌面端截图与 core/desktop 分层工程可直接构建，官网可直接看界面效果
one_liner: 让安卓手机与电脑真正连成一体：通知、消息、来电、剪贴板、文件、照片与投屏互通，本地优先加密无账号。
tags: 跨平台, 协同, 安卓, 桌面应用
---
## 解决的问题

作者原本要同时开着 Phone Link 管通知与消息、KDE Connect 管剪贴板、LocalSend 传文件，三套工具各管一摊，体验割裂。NectarLink 把这些收成一套：通知、短信与消息、来电、共享剪贴板、文件与照片互传、屏幕镜像与手机应用窗口化，全在安卓与电脑两端各一个应用内完成。本地优先、端到端加密、无需注册账号、不上云；桌面端支持 Windows 10（2004+）/11、Linux，macOS 仍为预览版。应用从项目自有下载源或 GitHub Releases 自更新，并校验 SHA-256。

## 评分依据

- **开箱即用**：两端均为开箱安装包（Windows/Linux/macOS 预览 + Android APK），装好配对即可互通，无需账号。
- **维护活跃**：最近一次提交于 2027-01-02。
- **文档充分**：README 与 docs/ 提供入门指南、Linux 一键安装脚本、各发行包与 Flatpak 方式说明，另有简体中文文档。
- **版本规范**：当前版本 v0.1.8，有正式 Release 且版本号遵循语义化版本。
- **有示例**：仓库含桌面端截图与 core/desktop 分层工程可直接构建，官网可直接看界面效果。

## 注意事项

仅安卓手机一侧（Android 8.0+），iOS 不在支持范围；macOS 版仍是预览且尚未经 Apple 签名，首次打开需按文档处理。自更新源为项目自有域名 downloads.nectarlink.org 或 GitHub Releases，安装前请从官方渠道核对。许可为分层混合：应用层 GPL-3.0、核心层 MPL-2.0，再分发与二次开发前请看 LICENSES/LICENSING.md。Linux 一键脚本会顺带配置防火墙与外设权限（手机当摄像头/键鼠），介意系统改动时可改用发行包手动安装。

## 不适用场景

- iPhone 用户（仅支持 Android）。
- 需要官方云同步、跨账号家庭共享的场景（本项目无账号、本地直连）。
- macOS 上要求签名应用、开箱即装的场景（预览版未签名）。
