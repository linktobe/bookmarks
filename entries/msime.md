---
title: 水杉输入法
repo: metasequoiaime/msime
license: GPL-3.0-only（引擎 MPL-2.0，插件 SDK MIT）
language: Rust
gh_stars: 1516
pushed: 2026-11-30
added: 2026-11-30
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 官网按平台给 pkg、deb、rpm、APK 与 TestFlight，装完在系统里添加输入源即可打字；macOS 还能用 Homebrew 一条命令
why_alive: 最近一次提交于 2026-11-30，同日发布 macOS 0.61.0 与 Linux 0.18.0
why_docs: README 按模块与平台拆开，另附架构、隐私、第三方组件与插件作者文档，六个平台各有宿主 README
why_release: 每个平台独立 semver tag（macos-v0.61.0、linux-v0.18.0、android-v0.8.3），Release 附 SHA256SUMS
why_demo: crates/engine/examples 与 host-api 的 native_smoke.c 可直接跑，引擎也能从 crates.io 安装
one_liner: 六平台共用一套 Rust 输入内核的中文输入法，候选旁标英文释义，Ctrl+Enter 直接上屏英文。
tags: 输入法, 工具, Rust
---
## 解决的问题

中文输入法的选择一直有点两难：系统自带的够用，但只服务一个平台，也不开源；Rime 能配到顺手，代价是要自己攒方案、词库与同步；商业输入法开箱即用，却很难核对按键去了哪里。水杉输入法走的是另一条路：六个平台各写一个符合该系统规范的宿主，共用同一套 Rust 输入运行时与引擎，把「跨平台一致」落在算法层，而不是靠一个壳套住所有系统。

候选窗里直接标英文，是它最容易感知的差异。打开「显示英文释义」，能查到释义的候选旁会出现英文；在电脑上再开「候选词翻译」，Ctrl+Enter 上屏的就是高亮候选的英文，多义项时先列出来选。读音也能一起显示：英文标音标，日文与韩文标罗马字，法、西、俄、德标国际音标（德语给实际读音），全部查本机词库，不联网。另有「背单词」，内置中考到 GRE 八本词书，按间隔重复排复习。

输入方案覆盖全拼、双拼（小鹤、自然码、首道、微软、智能 ABC 与自定义）、五笔、日文、韩文、粤拼、注音、越南文、藏文与笔画。整句走词格加神经重排，带拼写纠错与按用户选择学习；引擎是独立的 Rust crate（`msime-engine`），同时提供 C ABI 与预编译库，别的输入法可以只嵌引擎。

工程上分层清楚：client-base / core / services / providers 管与宿主无关的业务，input-runtime 管会话与候选分页，engine 管组词，host-api 是一层版本化 C 接口；Android 走输入法服务、iOS 走键盘扩展、macOS 走 InputMethodKit、Linux 同时给 IBus 与 Fcitx5、Windows 走 TSF DLL 加 Server、HarmonyOS 走 InputMethodExtensionAbility。Tauri 与 React 只承载设置页，不参与打字。插件用 wasmi 沙箱跑脚本，词库与模型按锁文件校验 SHA-256 后安装，六个平台的 CI 各自跑宿主契约与冒烟。

隐私写得比多数输入法细。`PRIVACY.md` 有 90 KB，逐项列哪些数据会离开设备、落在哪里、各平台有何差异。默认配置下没有功能会把输入内容发出去；云联想、云候选、AI、语音都要自己打开或填凭据。另有一条不携带输入内容的匿名统计——每日活跃、会话、崩溃摘要与去掉目录的调用栈——默认开启，可在设置里关，仓库不接第三方统计 SDK。

## 评分依据

- **开箱即用**：官网按平台给 pkg、deb、rpm、APK 与 TestFlight，装完在系统里添加输入源即可打字；macOS 还能用 Homebrew 一条命令。
- **维护活跃**：最近一次提交于 2026-11-30，同日发布 macOS 0.61.0 与 Linux 0.18.0。
- **文档充分**：README 按模块与平台拆开，另附架构、隐私、第三方组件与插件作者文档，六个平台各有宿主 README。
- **版本规范**：每个平台独立 semver tag（macos-v0.61.0、linux-v0.18.0、android-v0.8.3），Release 附 SHA256SUMS。
- **有示例**：crates/engine/examples 与 host-api 的 native_smoke.c 可直接跑，引擎也能从 crates.io 安装。

## 注意事项

版本按平台各走各的：macOS 0.61、Linux 0.18、Android 0.8.3、HarmonyOS 0.5、Windows 预览 0.6.1，功能与成熟度不在一条线上。手机版仍标测试版，iOS 17+ 只能走 TestFlight，HarmonyOS 还是早期版本。别按 macOS 的完成度预期 Android。

Windows 有两条线。本仓库发的是 Rust 重写版预览，安装包尚未接入 SignPath 签名；日常使用应去 `msime-windows` 装正式版 0.14.1（C++ 与 TSF 那条线）。两者安装目录与配置彼此独立，可以同时装，但不要指望配置互通。

体积不小：macOS 包 171 MB，Linux deb 约 72 MB；日文、粤拼、注音、藏文、五笔与本地语音运行库按需下载，固定词库首次准备约 320 MB。装之前留够空间。

输入法天生能看到所有按键。代码是 GPL，可以自己审；默认不外发输入内容，但匿名使用统计默认开着，介意就在设置里关。云候选、云剪贴板、AI 与语音都要自己选服务或填 key，选哪家云，对应的内容就由哪家经手。

许可证分三层：产品 GPL-3.0-only，改完分发必须继续 GPL；输入引擎与 path-trust 是 MPL-2.0，可以嵌进闭源应用甚至上架 App Store；脚本插件 SDK 是 MIT。词库与模型不跟代码走，默认中文词库含 GPL-3.0 的 rime-ice 数据，n-gram 计数是 CC-BY-SA-4.0，重新打包要逐项看。

项目很年轻：2026 年 9 月创建，三个月做到六个平台，0.x 阶段的配置键、ABI 与界面都还会变，仓库里九十来个 open issue 不少是平台差异。升级前看 Release 说明；用 host-api 的话，新增接口要求适配器与宿主库成套更新。

名字容易误会：MSIME 是 Metasequoia IME 的缩写，与微软无关；设置里的 `microsoft` 只是「微软双拼」键位方案的名称。

## 不适用场景

- 只想要 App Store 正式版的 iOS 输入法——现在只有 TestFlight。
- 不想碰词库、模型与按需下载，要求装完即用且体积很小。
- 需要闭源分发自己的修改版。
- 只用一种输入方案，且不想为大包与多平台适配买单。
