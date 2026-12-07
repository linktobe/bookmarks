---
title: 默读 · Modu Reader
repo: sobranie2406/modureader
license: GPL-3.0-or-later（GitHub 识别为 NOASSERTION，README 与 LICENSE 明确为 GPL-3.0-or-later）
language: Dart
gh_stars: 670
pushed: 2026-12-06
added: 2026-12-07
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: release 提供 Android、iOS、macOS、Windows、Linux（deb/AppImage）与鸿蒙安装包，装上导入书就能读，本地阅读不需要任何 AI 账号
why_alive: 2026-09-05 建仓，12-06 仍在提交，v1.3.10 到 1.3.14 一个月内连发五版
why_docs: README 是一份完整的功能导览，另有 docs/ 下的功能说明、设置指南、安装与发布说明、更新记录，以及一份可直接打开的示例 epub
why_release: v1.3.10 到 v1.3.14 五个正式 release，语义化版本，latest 指向 v1.3.14
why_demo: docs/images/showcase 有整套 iPhone 与 Mac 实机截图（PDF 重排、OCR、竖排、翻译、听书、CSS 样式），docs/examples 里附了可导入的示例电子书
one_liner: Flutter 写的跨平台开源阅读器，PDF 与扫描书能离线 OCR 重排，带竖排、逐段翻译、多种 TTS 听书、AI 阅读和 WebDAV 同步。
tags: 阅读器, 电子书, PDF, OCR, Flutter
---
## 解决的问题

中文读者手上的书是散的：EPUB 在手机、PDF 在电脑、扫描本想摘抄一段却只能截图。阅读器要么只认一两种格式，要么排版简陋，要么把翻译、TTS、笔记拆成三四个应用，还各自登录各自的账号。

默读把这些收进一个本地书库：EPUB、PDF、MOBI、AZW3、FB2、TXT、Markdown、UMD 统一管理，扫描页用设备上的轻量 OCR 变成可选中、可排版的文字，还能原页与重排文字同屏对照。竖排、CSS 自定义样式、逐段翻译（文言与白话互译单独设置）、听书（系统朗读、Edge TTS、OpenAI 兼容、DashScope 等）、AI 解释选文与生成导图、WebDAV/S3 同步，都在同一本书的阅读界面里。本地阅读不要求任何 AI 账号，在线能力按需自配。

## 评分依据

- **开箱即用**：release 覆盖 Android、iOS、macOS、Windows、Linux（Debian 13 的 `.deb`、x64/ARM64 AppImage）与原生鸿蒙，装上导入书即可读；本地阅读环节完全不依赖账号或网络。
- **维护活跃**：2026-09-05 建仓，2026-12-06 仍有提交，v1.3.10（11-18）到 v1.3.14（12-05）一个月内五个版本。
- **文档充分**：README 逐功能给截图与说明，`docs/` 另有 FEATURES、SETTINGS、RELEASING、RELEASE_NOTES 与文档目录，`docs/examples/` 提供示例 epub 可直接导入验证。
- **版本规范**：五个正式 release，1.3.x 语义化，latest 指向 v1.3.14。
- **有示例**：`docs/images/showcase/v1.3.0/` 是 iPhone 与 Mac 双端实机截图组，覆盖 PDF 原页、OCR 重排、竖排、CSS、逐段翻译、听书；另附可运行的示例电子书。

## 注意事项

**GPL-3.0-or-later，且是衍生作品**：项目基于 Anx Reader（MIT）与 ReadAny（GPL-3.0-or-later）持续开发，`UPSTREAM.md` 记录上游与修改，`LICENSES/` 保留原许可。二次分发或改造成商用产品要按 GPL 开源，且要保留上游版权声明。

**在线功能需要自备服务**：翻译、AI 阅读、部分 TTS（Edge TTS、OpenAI 兼容、DashScope）都要填自己的 key 或接口地址；不配也能读书，只是没有这些增强。

**Linux 的坑**：Ubuntu 24.04 的 AppImage 需要先启用官方 Bubblewrap 配置；1.3.12 之前 Ubuntu 与 Arch 用的是不同 AppImage，升级时注意选对包。

**仓库不小**：约 518 MB，含多平台构建产物与截图资源，clone 偏慢；只想用的话直接下 release。

**OCR 与重排质量取决于模型与原书**：扫描质量差、版式复杂的书，重排后仍要人工校对；OCR 模型首次使用需要下载。

## 不适用场景

- 需要在线书城、付费订阅内容分发的商业平台（它管本地书库）。
- 完全不联网、也不想下载任何模型的环境（OCR 模型需一次性下载）。
- 需要团队共享书库与权限管理的场景：同步走个人 WebDAV/S3。
