---
title: Shizuku-Next
repo: rushiranpise/Shizuku-Next
license: Apache-2.0
language: Kotlin
gh_stars: 3423
pushed: 2026-12-09
added: 2026-12-09
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: Releases 下 APK 装上就行，保持 Shizuku 的包名与 API，原有 Shizuku 应用无需改动即可直接接管；启动向导覆盖无线调试、USB、root 与三星 FOTA 四种途径
why_alive: 2026-09-26 建仓，2026-12-09 仍在提交，11-24 到 12-05 连发 v14.0.39 到 v14.0.43
why_docs: README 逐项功能说明，配 docs/adb-modules.md 与 docs/translations.md，另指向上游 wiki 的安装与排错指南
why_release: 持续发布 v14.0.x-next 语义化版本，latest 指向 v14.0.43-next
why_demo: README 有 Home、Apps、Settings 三张实机截图，装上后所有功能都在管理器内可直接操作
one_liner: 基于 Shizuku 的增强分支：无线调试自动配对、开机自启与看门狗、内置防火墙、ADB 模块、Material 3 管理器，保留包名与 API 的免 root 系统 API 桥。
tags: Android, Shizuku, root, 系统工具, 防火墙
---
## 解决的问题

Shizuku 的思路是让普通应用通过 ADB 或 root 借用系统权限，不必给每个应用单独提权；但官方版在启动方式、稳定性与可视化上留了不少空白：无线调试要手动配对、没有开机自启、进程挂了不会自己拉起来、权限与网络管理得靠别的应用。

Shizuku-Next 是 thedjchi 分支的延续（上游仍是 RikkaApps/Shizuku），把这些补上：无线调试与 USB 之外还支持 root 与三星 FOTA agent 的系统 UID 路径，自动完成无线配对（部分机型还能自动读配对码），可选的开机自启、看门狗重启、自动恢复与重试节奏；TCP 模式、USB 端口恢复、Android 11–16 上不依赖 Wi-Fi 的实验性启动，以及隐藏开发者选项与 ADB 设置的模式。管理器重做成 Material 3 的五个标签页，把应用权限、AppOps、电池、网络访问、内置 shell、日志、文件浏览器、安装器、Wi-Fi 凭据、强制深色、批量权限、Tasker 意图与状态广播都收进来，还带一套基于 Android OEM deny chain 3 的防火墙和实验性的 ADB 模块（含 `module.prop` 与 WebUI 桥）。

## 评分依据

- **开箱即用**：Releases 直接下 APK 安装，启动向导按设备能力给无线调试 / USB / root / 三星 FOTA 四条路径，配对过程自动化；兼容性上保留 Shizuku 包名与 API，兼容应用无需改代码。
- **维护活跃**：2026-09-26 建仓，2026-12-09 仍有提交；11-24 到 12-05 十天内连发 v14.0.39 至 v14.0.43。
- **文档充分**：README 分启动可靠性、管理器工具、防火墙、模块与兼容性四块讲清，配 `docs/adb-modules.md`（模块格式与环境）、`docs/translations.md`，并链接上游 wiki 的安装与排错。
- **版本规范**：持续发布 v14.0.x-next，语义化版本，latest 指向 v14.0.43-next。
- **有示例**：README 附 Home、Apps、Settings 三张实机截图，装上即在管理器内看到全部功能。

## 注意事项

**签名不同，装之前必须先卸原版。** 这个分支换了签名密钥，设备上已有官方 Shizuku 或 thedjchi 的分支时，要先卸载再装；旧应用启动的 server 进程可能还活着，直到手动停止或重启设备才会消失。

**启动方式与机型强绑定。** root 启动要有可用的 root；三星 FOTA agent 路径只对带 `com.sdet.fotaagent` 的三星设备有效；无 Wi-Fi 启动是 Android 11–16 上的实验特性。官方也写明这些不保证每台设备都能用。

**防火墙有 ROM 前提。** 它走 OEM deny chain 3，Android 11 起可能出现，但部分 11/12 的 ROM 不暴露；只有设备回答该链可用时，Firewall 入口才会出现。**Smart Foreground** 需要 Android 14+ 且 ROM 的规则可读；动态模式不会替你启动 Shizuku 或打开 ADB，Android 挂起监视服务时临时放行可能残留，直到管理器重新连上 Shizuku 才恢复。同一 UID 上别同时跑两个规则管理器，Android 只存一条规则，无法区分策略。

**ADB 模块仍是实验特性。** 支持 module actions、services 与 WebUI，但 README 明确提醒只装信任的模块与脚本——它能以系统权限执行内容。

**最低 Android 7.0。** 无线调试与自动配对要求 Android 11 以上，USB 启动需要一台装有 ADB 的电脑。

**隐私边界清楚。** 无跟踪、无遥测、无专有库、不依赖 GMS，代码开源且可复现构建；联网只用于无线调试连接、检查并下载 GitHub 更新、从 GitHub 读模块列表。

## 不适用场景

- iOS 或非 Android 设备。
- 不愿意先卸载官方 Shizuku 的人（签名冲突）。
- 想完全脱离 ADB 与电脑、在所有机型上零配置启动的人（启动路径受设备能力限制）。
- 对防火墙有强合规要求、需要厂商级策略下发能力的环境（它是基于公开链的本地实现）。
