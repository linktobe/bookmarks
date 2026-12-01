---
title: Netch
repo: netchx/netch
license: GPL-3.0
language: C#
gh_stars: 17954
pushed: 2026-11-30
added: 2026-12-01
met: 开箱即用, 维护活跃, 文档充分, 版本规范
why_runs: 下载自带框架版 7z，完整解压后右键 Netch.App.exe 以管理员身份运行即可；节点要自己导入
why_alive: 最近一次提交于 2026-11-30，同日发布 2.1.4；2.0.0 于 2026-11-26 发布
why_docs: README 写清四种模式、19 种协议、多核心分流与依赖，另有英文版、NOTICE 与发行说明
why_release: 2.1.4 三段式版本号，Release 附两种包与 SHA-256，四天内从 2.1.1 连发到 2.1.4
why_demo: 未通过：仓库里只有单元测试与模式规则，没有可直接运行或查看的演示
one_liner: 停更四年后重写的 Windows 游戏加速代理客户端，四种捕获模式、19 种协议、三套内核自动分流。
tags: 网络, 代理, Windows
---
## 解决的问题

Netch 不是新项目。2019 年出现，靠按进程接管流量在 Windows 上做游戏加速，1.9.7 停在 2022 年 6 月，仓库沉了四年多。2026 年 11 月 26 日突然发出 2.0.0：界面换成 WinUI 3，运行时换到 .NET 10，内核从 v2ray-core 单打改成 Mihomo、sing-box、Xray 三套按协议调度。现在它是一个只服务 Windows x64 的代理客户端，卖点是游戏与主机加速，而不是又一个浏览器插件式的翻墙工具。

四种工作模式对应四类流量捕获方式。进程模式用 NetFilter 驱动按进程与目标 IP 拦截，是 PC 游戏的首选，能看实时连接、热改规则；TUN 模式走 WinTUN 加 tun2socks，自带 AioDNS（UDP/TCP/DoT/DoH），处理难捕获的游戏、UWP 与全局分流，但要求 CPU 支持 AVX2；共享模式用 pcap2socks 抓包，把 PS、Xbox、Switch 与局域网设备一起带出去，需要 Npcap 与 VC++ 运行库；网页代理模式不碰驱动，用 WinINet 与 PAC 做浏览器分流，另有本地混合 HTTP/SOCKS5 端口。

协议覆盖 19 种：VLESS、VMess、Trojan、Shadowsocks、SSR、ShadowTLS、Hysteria2、TUIC、AnyTLS、TrustTunnel、Mieru、ShadowQUIC、WireGuard、AmneziaWG、NaiveProxy、MASQUE、SOCKS5、HTTP/HTTPS、SSH，外加 External CLI 与按协议自定义核心。分流不是简单的一个内核打天下：VLESS 的 XHTTP 交给 Xray，Hysteria2 的自定义 PEM 交给 sing-box，默认走 Mihomo，解析顺序是「节点 → 订阅 → 协议默认 → 内置核心」。

面向游戏的部分写得很具体：内置百余套模式规则，进程匹配支持六级父进程链回溯与 PID 复用保护，可按目标 IPv4/IPv6/CIDR 过滤；转发用长连接 SOCKS5 UDP、TCP_NODELAY、1 MiB UDP 缓冲与提高线程优先级，另有 GameProcessBoost 把游戏进程提到 AboveNormal 并关掉 EcoQoS。诊断侧有 Hybrid / URLTest / TCPing / ICMPing 测速、GeoIP 出口国家、RFC 5780 NAT 类型检测；下载页统一管理核心、规则与 PAC 列表，带 SHA-256 校验与回滚。

## 评分依据

- **开箱即用**：下载自带框架版 7z，完整解压后右键 Netch.App.exe 以管理员身份运行即可；节点要自己导入。
- **维护活跃**：最近一次提交于 2026-11-30，同日发布 2.1.4；2.0.0 于 2026-11-26 发布。
- **文档充分**：README 写清四种模式、19 种协议、多核心分流与依赖，另有英文版、NOTICE 与发行说明。
- **版本规范**：2.1.4 三段式版本号，Release 附两种包与 SHA-256，四天内从 2.1.1 连发到 2.1.4。
- **有示例**：未通过。仓库里只有单元测试与模式规则，没有可直接运行或查看的演示。

## 注意事项

2.x 还很新：2.0.0 发布于 2026-11-26，四天内连发 2.1.1 到 2.1.4。从 1.9.x 升级不能覆盖安装——入口从 Netch.exe 换成 Netch.App.exe，旧目录要留着回退；2.0.0 用户要先装 2.1.1 才能走应用内更新，或者直接手动解压新版。旧安装的 mode/ 与 data/ 要复制到新目录替换。

权限与驱动是门槛。程序必须以管理员身份运行；进程模式依赖 NetFilter 的 nfdriver.sys，TUN 模式加载 wintun.dll，共享模式还要 Npcap。杀软把 nfdriver.sys、Redirector.bin、wintun.dll 当可疑文件隔离是常见故障，报「缺少 bin/ 文件」时先看隔离区。TUN 要求 CPU 支持 AVX2（x86-64-v3），虚拟机要开 AVX2 透传；ARM64 Windows 只能跑主界面与网页代理，加载不了 x64 驱动。

包体不小。自带框架版 120 MB，内置 .NET 10 与 Windows App SDK；系统框架版 77 MB，要先装 .NET 10 Runtime。两个都是便携包，必须完整解压并保留 bin/、mode/、logging/、data/、licenses/ 的目录结构，只把 exe 拎出来会缺文件。

它只提供客户端。节点、订阅、服务端都要自己准备，仓库不带任何线路；测速与 NAT 检测也要先有可用节点。协议选择直接影响游戏加速：HTTP/HTTPS、SSH、NaiveProxy 不支持 UDP，ShadowTLS 要开 UoT，MASQUE 还得手动把 sing-box 换到 1.15.0-alpha.7 以上。用这些无 UDP 的协议，进程模式与 TUN 模式基本发挥不出来。

许可证是 GPL-3.0，改后分发要继续开源；进程模式用的 NetFilter 驱动由第三方 SDK 提供，源码不在这个仓库里。另外，在受限网络里用代理工具绕过管控，合规风险由使用者承担，使用前先看所在地法律与目标服务条款。

## 不适用场景

- 用 macOS 或 Linux，或者 ARM64 Windows 想用进程、TUN 模式。
- 不想给管理员权限，也不想碰内核驱动与 Npcap。
- 期待装完就有线路——它不提供节点。
- 要求从界面到驱动全部开源可审计。
