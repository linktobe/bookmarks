---
title: PixelPerch
repo: Rover1218/PixelPerch
license: MIT
language: Rust
gh_stars: 857
pushed: 2026-12-14
added: 2026-12-14
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 微软商店点一下就装，或从 Releases 下 PixelPerch-Setup.exe（另有免安装 portable zip）；装完屏幕顶部立刻出现带时间的胶囊，右键托盘图标就是设置，不需要账号
why_alive: 2026-12-07 建仓，2026-12-14 仍有提交；12-08 到 12-13 连发 v1.2.5、v1.2.6、v1.2.7、v1.2.8、v1.2.9 五个版本
why_docs: README 按安装、岛、dock、文件预览、更新、卸载、联网清单、数据落盘位置、自建步骤分节写透，另有 docs/footprint.md 与 PRIVACY.md、ACCESSIBILITY.md、CONTRIBUTING.md
why_release: 正式 release 按 v1.2.x 语义化版本推进，latest 指向 v1.2.9，资产含 Setup.exe、portable zip 与 update.json
why_demo: README 顶部嵌 film.webp 录屏（展开岛、记一条提醒、把文件甩上架、沿着 dock 滑一遍），下附 19 张程序自绘的实机截图，音乐、搜索、日历、剪贴板、dock 等每个功能都有图
one_liner: Windows 11 的灵动岛加玻璃 dock：Rust 写的约 2 MB 单文件，把音乐、搜索、剪贴板、文件架、待办提醒、快捷开关全收进屏幕顶部一颗胶囊，愿意的话连任务栏一起接管。
tags: Windows, 桌面应用, 任务栏, 工具, Rust
---
## 解决的问题

Windows 11 的任务栏和通知中心是固定布局：想看一眼在放什么歌、剪贴板里最后一条是什么、今天还剩几个日程，得挨个点开窗口或按一串快捷键；在几个文件夹之间搬文件，也要来回切窗口。macOS 用灵动岛把"系统状态 + 临时操作"收进屏幕顶部一颗胶囊，Windows 一直缺同类东西。

PixelPerch 补的就是这个位置。屏幕顶部一颗带时间的胶囊，指针悬停展开：音乐（进度条、音量、可选同步歌词）、搜索（Alt+Space，空着就列出最近打开的十项）、剪贴板历史、笔记、待办、提醒（"call mum 6pm" 直接解析成时间）、文件架（文件拖进来，切到别的文件夹再拖出去）、壁纸、截图与格式转换、任务管理器、屏幕时间、通知与快捷开关。不喜欢微软任务栏的话，可以在设置里换成它的玻璃 dock，放上、下、左、右，带托盘图标、电量、窗口预览，随时能右击切回系统任务栏。

整个东西是一个约 2 MB 的 Rust 单文件，常驻内存 15–40 MB；无账号、无追踪，数据都在本地 `data` 目录。

## 评分依据

- **开箱即用**：微软商店点 **Get** 即可，或下 `PixelPerch-Setup.exe`/portable zip；装完立刻生效并随登录自启，右键托盘图标进设置，不需要注册任何账号。
- **维护活跃**：2026-12-07 建仓，12-14 仍有提交；12-08 至 12-13 六天连发 v1.2.5 到 v1.2.9，issue 区每天在动。
- **文档充分**：README 把安装（含那个"管理员权限到底在要什么"的展开说明）、每个标签页、dock、文件预览、更新机制、卸载、联网清单、每类数据落在哪个文件、以及 `cargo test` + `cargo build --release` 的自建流程都写清楚了；另有 `docs/footprint.md`、`PRIVACY.md`、`ACCESSIBILITY.md`、`CONTRIBUTING.md`。
- **版本规范**：release 按 v1.2.x 语义化版本，latest 指向 v1.2.9（2026-12-13），资产是 Setup.exe、portable zip、update.json 三件。
- **有示例**：README 顶部是 `docs/pictures/film.webp` 录屏（展开岛 → 敲一条提醒 → 把手里的文件甩到架上 → 指针沿 dock 走一遍），下面 19 张实机截图逐个功能配图，全部由程序自绘而不是拼图。

## 注意事项

**只支持 Windows 11。** README 明说需要 Windows 11，Windows 10 及更早系统用不了；任务栏接管能力也依赖 11 的特有接口。

**安装包没买签名证书。** 首次运行会弹 SmartScreen「Windows protected your PC」，点「更多信息 → 仍要运行」；开了 **Smart App Control** 的机器可能直接被拦。要读系统通知还得装它自带的小包并信任它的自签证书（管理员确认一次），README 解释了这个包的私钥签完即销毁。

**商店版和安装包版不能共存**，两者各自一份设置和数据目录，别混着装。

**格式转换要依赖外部软件。** 文档类互转需要本机装 Office 或 LibreOffice；图片、音视频、PDF 分页不需要。加密文件、Windows 播不了的视频也转不了。

**项目很年轻，单人在推。** 2026-12-07 建仓、一周做到 v1.2.9，857 star 与 12 条 open issue 都是这一周的量；功能与配置项（`config.toml`）还会变，遇到问题先翻 README 的 Questions 一节再开 issue。

**它确实在联网。** 天气（Open-Meteo）、壁纸（Wallhaven/Picsum/Bing）、歌词（LRCLIB）、日历订阅、网页搜索各走各的服务，README 有张逐项清单说明何时发、发什么；不愿意就直接关掉对应标签页。

## 不适用场景

- Windows 10 或更早系统。
- 公司受管设备：自签证书 + 无签名安装包，且替换系统任务栏在不少 IT 策略里属于禁止项。
- 只想微调原任务栏（隐藏个别图标、改样式）的人：那类需求有更轻的工具。
- 想把它当娱乐化桌面装饰的：它是效率工具，壁纸与颜色已是附带功能。
- 需要多用户/多设备同步设置的场景：数据全部只在本机一个文件夹里。
