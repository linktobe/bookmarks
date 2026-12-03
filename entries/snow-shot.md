---
title: Snow Shot
repo: mg-chao/snow-shot
license: GPL-3.0-or-later
language: C++
gh_stars: 8056
pushed: 2026-12-02
added: 2026-12-03
met: 开箱即用, 维护活跃, 文档充分, 版本规范
why_runs: 发布页直接给 Windows x64/ARM64 安装包与便携 ZIP、macOS DMG；也可 winget install --exact --id mg-chao.snow-shot 或 brew install --cask mg-chao/tap/snow-shot
why_alive: 最近一次提交于 2026-12-02，最新版 v1.7.3_snow-shot 同日发布，此前两天连着出了 1.7.1 与 1.7.0
why_docs: README 分特性、下载安装、开始使用、开发四段，三条安装命令可直接复制；docs/development.md 讲环境准备与构建，另有 macOS 与 Windows ARM64 两份构建指南
why_release: 以 v1.7.3_snow-shot 的形式把语义化版本与包名写在一起，正式版连续发布并附 SHA256 校验文件
one_liner: Windows 与 macOS 的免费开源截图录屏工具：截图标注、滚动长截图、离线 OCR、贴图与录屏一套齐。
tags: 截图, 录屏, OCR, 工具, Windows
---
## 解决的问题

截图工具常被拆成三件事：截、标、管。系统自带截图不带标注和长截图；专门的标注软件要另装；录屏又是一套。做文档、写 issue、到群里讲课，往往在几个程序之间来回倒手。

Snow Shot 把这几步串在一起：区域、焦点窗口、当前显示器、延时与滚动长截图都能截；标注工具覆盖箭头、形状、文字、序号、高亮与模糊，也能直接编辑已有图片；截完可以把图片或剪贴板内容固定在其他窗口上方当参考；本地 OCR 提取文字、识别二维码，翻译、表格识别与 AI 转换则走可选在线服务；录屏带系统音频或麦克风，导出 MP4、GIF、APNG、WebP；另外还有拼图、切图与全屏画布讲解。界面支持简体中文、繁體中文与英文，快捷键、工具栏、主题均可改。

用 C++/Qt 与 Rust 写，按 GPL-3.0-or-later 开源；官网 snowshot.top 提供站外下载入口，release 里另有带默认 OCR 资源的完整离线安装包，以及去掉在线扩展能力的 Snow Shot Mini 版本。

## 评分依据

- **开箱即用**：安装包装完即可截图、标注、贴图与录屏，OCR 与二维码本地运行，不需要注册账号或填任何 key；在线翻译等增强项才需要自备接口。
- **维护活跃**：最近一次提交于 2026-12-02，1.7.x 三天连发三版。
- **文档充分**：安装三条命令、开始使用三步、开发指南与两份平台构建文档都在仓库内。
- **版本规范**：正式发布以 `v1.7.3_snow-shot` 标注，附安装包与 SHA256。
- **有示例**（未通过）：仓库只有 docs/images 下的 README 配图，没有可运行或可查看的示例工程。

## 注意事项

许可证是复合的：应用本体 GPL-3.0-or-later，但各组件与第三方依赖各自保留许可，仓库根的 LICENSE.md 划定了范围，snow_shot/THIRD_PARTY_NOTICES.md 列第三方声明；GitHub 因此把这个仓库标成 NOASSERTION，不能当成单一 MIT/Apache 项目直接搬代码。

体积不小：仓库 141 MB，构建要 `git clone --recurse-submodules`，脚本目录里有静态编译 Qt、编 vcpkg、编 Rust 依赖的成套脚本，自己从源码出 Windows 安装包是一条长链路；只想用的话直接下 release 里的安装包。

平台门槛写在 README 里：macOS 要求 15 及以上，Windows 支持 x64 与 ARM64；Windows 完整版离线安装包内含默认 OCR 资源，Mini 版把 OCR 模型改成按需下载。Mini 不含二维码、表格、Markdown、HTML、LaTeX、翻译、扩展与 API 配置，只有 Windows 与 Apple Silicon Mac 两个平台。

在线能力不是离线的：OCR 与二维码识别本地完成，但翻译、表格识别、AI 转换要走在线接口，需要自行填 key；README 提到翻译 API 由哔哩哔哩提供。MCP 接入默认关闭，需要手动开启。

## 不适用场景

- 不能接受 GPL-3.0 传染性条款、要把截图组件嵌进闭源产品的场合。
- 需要 Linux 桌面版：目前只发 Windows 与 macOS。
- 只想在浏览器里截个网页：装一个桌面客户端反而更重。
