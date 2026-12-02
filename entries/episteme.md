---
title: Episteme Reader
repo: Aryan-Raj3112/episteme
license: AGPL-3.0
language: Kotlin
gh_stars: 1479
pushed: 2026-11-26
added: 2026-12-02
met: 开箱即用, 维护活跃, 文档充分, 版本规范
why_runs: Android 直接装 APK，Play、F-Droid 与 Obtainium 也都能装，桌面版另有安装包
why_alive: 最近一次提交于 2026-11-26，v1.0.60-oss 于 2026-11-25 发布
why_docs: README 列清格式、阅读模式与各版本差异，官网另有功能分区与常见问题
why_release: v1.0.60-oss 三段式版本号加分发后缀，版本连续
why_demo: 未通过：仓库内只有界面截图，没有可直接查看的示例或演示实例
one_liner: 本地优先的文档与电子书阅读器，PDF、EPUB、MOBI、漫画与 Office 文档一个应用打开。
tags: 阅读器, 电子书, 本地优先
---
## 解决的问题

阅读器大多只管一类文件：PDF 一个应用、EPUB 一个、漫画又一个，标注、进度与书签各存各的，换设备就断。Episteme 用一套 Kotlin Multiplatform 核心覆盖 Android、iOS 与桌面，把这些格式收进同一个书架，阅读进度、标注与书签跟着文件走，不依赖账号。

格式覆盖 PDF、EPUB、MOBI/AZW3、FB2、DOCX、ODT、TXT、Markdown、HTML、PPTX 与 CBZ/CBR/CB7/CBT 漫画包。阅读方式有分页与纵向滚动两种，PDF 支持多标签、重排、墨迹批注、高亮、擦除与文字批注；另有自动滚动与乐谱模式。排版可换主题、字体、字号、行距与边距，字体支持本地导入。

书可以从本地导入、链接文件夹或 OPDS 目录进书库，书架能分类与搜索；系统语音可以朗读正文与 PDF，本地有声书在同一个「听」库里。开源版本不带账号，在线 AI 与云语音改用各家自己的 Key；离线版直接移除网络权限。

各平台都能装：Android 有 Play、F-Droid、Obtainium 与 GitHub APK，iOS 走 App Store，桌面版在官网分发。

## 评分依据

- **开箱即用**：Android 直接装 APK，Play、F-Droid 与 Obtainium 也都能装，桌面版另有安装包。
- **维护活跃**：最近一次提交于 2026-11-26，v1.0.60-oss 于 2026-11-25 发布。
- **文档充分**：README 列清格式、阅读模式与各版本差异，官网另有功能分区与常见问题。
- **版本规范**：v1.0.60-oss 三段式版本号加分发后缀，版本连续。
- **有示例**：未通过。仓库内只有界面截图，没有可直接查看的示例或演示实例。

## 注意事项

版本差异比想象中大。商店里的标准版带 ML Kit OCR、云同步、AI 与云语音；开源版没有账号，在线 AI 与云语音要自带供应商 Key，离线版进一步去掉网络权限，OPDS、同步与在线 AI 都不可用。装之前先想清楚要哪一版。

项目在 1.0.x，仓库有一百七十多个未关 issue，行为与界面还会变。最新一版 Release 只挂了两个 APK，桌面安装包要按官网指引到发布页里找，移动端与桌面的发布节奏并不一致。

PDF 重排是启发式处理，双栏论文、公式排版与扫描件的效果取决于具体文件，重要文档建议先用原版 PDF 对照。许可证 AGPL-3.0，分发修改版要按条款开放源码。

## 不适用场景

- 需要 Kindle 生态或 Amazon 书城账号的用法。
- 想用 AI 摘要、云同步又不愿配置 Key 或账号的场景。
- 只需要一个极简 TXT 阅读器、不在意标注与多格式的用法。
