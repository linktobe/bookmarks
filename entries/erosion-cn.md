---
title: Erosion-CN
repo: Kianuni/Erosion-CN
license: GPL-3.0
language: Swift
gh_stars: 3154
pushed: 2026-11-29
added: 2026-12-01
met: 维护活跃, 文档充分, 版本规范
why_runs: 未通过：IPA 要先有 SideStore/AltStore 这类自签环境，免费证书 7 天过期，装完还要改配置重启，15 分钟内很难走完
why_alive: 最近一次提交于 2026-11-29，v1.0.8 已于 11 月底发布
why_docs: README 覆盖兼容性、安装签名、十组排障与恢复流程，另有 USAGE_GUIDE 与 RESTORE_CHA
why_release: v1.0.8 三段式版本号，Release 附双语 IPA，并提供官方 AltSource 自动更新
why_demo: 未通过：仓库内是 Xcode 工程与文档，没有可运行或查看的示例
one_liner: 国行 iPhone 的 MobileGestalt 工具箱，解锁 Apple 智能与 eSIM，带双备份与一键恢复。
tags: iOS, 系统工具, 工具
---
## 解决的问题

国行 iPhone 有一部分功能是被地区标记关掉的：Apple 智能的入口、境外 eSIM 的添加项、FaceTime 音频、设置里「无线局域网」的显示名。这些开关不在设置里，而是落在 MobileGestalt——iOS 用来存放设备能力与地区信息的缓存。Erosion-CN 就是围绕这份缓存做的工具箱：把国行（CH/A）改成美版 LL/A 或只改 LL，让对应功能出现；同时附带文件管理、APFS 克隆暂存、Wi-Fi 局域网传输、缓存清理与电池/崩溃诊断。

安全加固写得比较细：原位 `pwrite` 加 `F_FULLFSYNC` 覆盖，保留 inode 与属主，不注入 iOS 27 的非缓存键；Plist 编辑器保留布尔与浮点类型；写入前逐项预览，写后全量读回校验，不一致自动回滚；运行时解析本机 MobileGestalt 的槽位，校验不过就禁止写入；沙盒与系统金库双份 SHA-256 备份，卸载重装不丢，可一键恢复出厂参数。

兼容范围分两档：iOS/iPadOS 27.0–27.2.1 与 27.3 beta 1 完整支持；26.0–26.7.2 只能做壁纸、拨号键盘等表层功能，不能写系统 MobileGestalt。安装靠自签——官方 AltSource 添加到 SideStore/AltStore/Feather，或下载 IPA 自行签名，必须保留 App Group 权限。

## 评分依据

- **开箱即用**：未通过。IPA 要先有 SideStore/AltStore 这类自签环境，免费证书 7 天过期，装完还要改配置重启，15 分钟内很难走完。
- **维护活跃**：最近一次提交于 2026-11-29，v1.0.8 已于 11 月底发布。
- **文档充分**：README 覆盖兼容性、安装签名、十组排障与恢复流程，另有 USAGE_GUIDE 与 RESTORE_CHA。
- **版本规范**：v1.0.8 三段式版本号，Release 附双语 IPA，并提供官方 AltSource 自动更新。
- **有示例**：未通过。仓库内是 Xcode 工程与文档，没有可运行或查看的示例。

## 注意事项

它在改系统文件。项目做了备份、校验与回滚，但「防白苹果」是降低概率，不是保证；升级 iOS、断电、签名工具异常都可能把设备留在恢复模式。动手前用电脑做完整备份，并先读一遍 `RESTORE_CHA.md`。

免费 Apple ID 自签 7 天过期，过期后要重新签名；换签名或卸载重装前先确认备份还在。项目依赖 App Group 权限，普通签名工具不保留这个权限时，功能会直接不可用。

不是所有功能都能改出来：27.3 beta 1 的国行生成式功能被系统本地策略拦截，改 MobileGestalt 也无效；eSIM 还受机型、卡槽与运营商支持限制，国行 18 Pro 双实体卡会与 eSIM 冲突，FAQ 里给了「空卡写卡」的绕法，但步骤并不短。

改地区标记会影响保修、售后与部分区域服务；Apple 条款与所在地法规要自己确认。这类工具面向本人持有的设备与安全研究，不要用在别人的机器上。

项目 2026-11-10 才创建，三周拿到三千多星，51 个未关闭的 issue，版本与兼容性还在快速变；README 的安装示例甚至仍写着 v1.0.3，文档更新落后于发布。

## 不适用场景

- 主力机、没有完整备份，或不愿承担白苹果风险。
- iOS 26.x 想改系统键——只能做表层功能。
- 没有自签环境，或不愿每 7 天重签。
- 想保留 Apple 官方支持与保修。
