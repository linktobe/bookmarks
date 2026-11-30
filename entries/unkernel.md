---
title: unkernel
repo: pithings/unkernel
license: GPL-2.0（内核）+ MIT（SDK 与页面）
language: TypeScript
gh_stars: 4252
pushed: 2026-11-29
added: 2026-11-30
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: npx unkernel 一条命令，内核约 70 ms 起到 /init，0.3 秒出现 Alpine 提示符
why_alive: 最近一次提交与 v0.3.0 发布都在 2026-11-29，由 CI 自动出包
why_docs: README 四万多字节，按「试一下、跑起来、嵌进应用、怎么实现」分段，每段都有可直接复制的代码
why_release: v0.3.0 三段式版本号，Tag 带日期与提交前缀，Release 附 wasm、发行版镜像、distros.json 与 SHA-256
why_demo: 仓库内 web/ 就是 unkernel.dev 那套桌面，pnpm dev 本地起；gl/ 与 vk/ 各带后端说明与协议文档
one_liner: 一个真的 Linux 内核，编译成 wasm，一秒内跑到 shell。
tags: 系统, CLI, 开发工具
---
## 解决的问题

在浏览器里跑完整的 Linux，过去有三条路，各有缺口。整机模拟（v86、JSLinux、QEMU 的 wasm 构建）把包括内核在内的整台机器都模拟一遍，忠实但慢，每次系统调用与缺页都要穿过模拟硬件；系统调用模拟器（WebContainers、BrowserPod 一类）跑得快，可内核根本不存在，运行时实现到哪一步，Linux 就只到哪一步；把程序编译成 wasm 的方案（linux-wasm、WasmLinux/LKL）快，但要重编程序，凡是要 MMU 的能力都被绕过或近似。

unkernel 走第四条：Linux 7.3.4 内核直接编译成单个 wasm 模块，带真的 MMU（`arch/wasm`，Sv48 页表）；用户程序交给 kwemu——一个用 Zig 写、链接进内核的 aarch64 CPU 模拟器——执行未改动的 arm64 二进制，Alpine 与 Debian 的官方包直接能装能跑。程序发起系统调用时，kwemu 回到内核，由内核按原生 wasm 处理，中间没有模拟的 trap 与模拟的内核态；任务切换借 JSPI（`WebAssembly.Suspending`），内核拿到可挂起、可恢复的真栈。

内核跑在原生 wasm，差别主要体现在系统调用这条路上：`getppid` 约 170 ns（原生 110 ns，qemu-system 1.7 µs），64 字节 `read` 约 170 ns，fork + exit + wait 约 60 µs（原生约 70 µs）；纯计算仍落后原生，热点用户代码有第二层 JIT 把 aarch64 块编成 wasm，shell 循环快 1.6 倍、`sort` 快 2.3 倍，客居里的 OpenSSL AES-128-GCM 约 100 MB/s、SHA-256 约 160 MB/s。启动到 `/init` 约 70 ms，`node` 起到 Alpine 提示符 0.3 秒，页面下载约 10 MB。

能用的东西不少：ext4、overlayfs、tmpfs、FUSE、9p；Linux 自己的 TCP/IP，含 DHCP 与 DNS；cgroups、namespaces、userfaultfd、fanotify，够 systemd 把 Ubuntu 26.10 起到 multi-user.target；framebuffer、evdev、ALSA、vsock、零拷贝共享内存；Debian 下 Mesa 的 virgl 驱动经 WebGL2 出图，Vulkan 经 WebGPU；Web Serial、Web Bluetooth、Web USB 都能透传。嵌入方式是零依赖 TypeScript SDK：`createKernel` 起来后可以 `exec`、`spawn`（真 pty）、挂载宿主目录、走 vsock 字节流、在 worker 里跑，退出码与 Linux 约定一致。

## 评分依据

- **开箱即用**：`npx unkernel` 一条命令，内核约 70 ms 起到 /init，0.3 秒出现 Alpine 提示符。
- **维护活跃**：最近一次提交与 v0.3.0 发布都在 2026-11-29，由 CI 自动出包。
- **文档充分**：README 四万多字节，按「试一下、跑起来、嵌进应用、怎么实现」分段，每段都有可直接复制的代码。
- **版本规范**：v0.3.0 三段式版本号，Tag 带日期与提交前缀，Release 附 wasm、发行版镜像、distros.json 与 SHA-256。
- **有示例**：仓库内 web/ 就是 unkernel.dev 那套桌面，`pnpm dev` 本地起；gl/ 与 vk/ 各带后端说明与协议文档。

## 注意事项

浏览器门槛是 JSPI：Chrome / Edge 137+、Firefox 153+、Safari 27+ 与 iOS 27+，更老的引擎会直接提示缺什么。没有 JSPI 就没有可挂起的内核栈，这是设计前提，不是能绕过的兼容问题。

网络是代理不是直连。浏览器开不了原始 TCP，页面里的客机默认经 Wisp 代理出网，代理看得见连接地址与明文字节（HTTPS 内容对它不透明，明文不是）。默认代理只放行已知来源，自己托管页面要用 `KW_WISP=wss://...` 构建，或用 `?wisp=` 指自己的代理。已知缺口：没有 IPv6，没有网关以外的 ICMP，页面上的 UDP 只有 DHCP 与 DNS，没有入站连接；需要入站时改走 vsock、`--forward` 或 Tailscale 出口节点。

名字解析会落到 198.18.0.0/15 的占位地址：任何域名都「解析成功」，坏域名在连接时才失败，多个名字共用一个占位地址；要真实地址得自己传 `lookup`。Wisp 后端不传半关闭（`shutdown(SHUT_WR)`），等服务端 EOF 的协议会挂住。

其余限制写在 README 的 Known limits：SMP 快照只能在同样多 CPU 的环境恢复；没有硬件断点与观察点，gdb 的 watchpoint 退化成单步；只跑几次的代码（大程序的启动）留在解释器上，浮点与 AdvSIMD 即便在编译代码里也走解释器；内核里一次 wasm trap 直接结束会话。

自己构建不轻松：要 Linux x86-64 或 arm64、Zig 0.16、Node 24、clang 21+，首次构建约 12 分钟、占 5 GiB 磁盘，大头在打了补丁的 wasm-ld。

许可分层要看清楚：内核、kwemu、链接器补丁是 GPL-2.0（可升级到更高版本），SDK 与页面是 MIT；npm 包同时含两者，标记为 `MIT AND GPL-2.0-only`。把 SDK 嵌进闭源产品没问题，但分发出去的包里带着 GPL 的内核，义务跟着走。

发行版镜像不在 npm 包里，`fetchDistro` 首次从对应版本的 GitHub Release 下载，按 `distros.json` 校验大小与 SHA-256；浏览器里得自己托管镜像。`stop()` 不是干净关机，要关机用 `poweroff`；一个线程只能跑一个内核；类型声明用的是 DOM 的 `WebAssembly` 类型，纯 Node 的 TypeScript 项目要加 `"lib": ["dom"]` 或 `skipLibCheck`。

## 不适用场景

- 要在浏览器里跑 x86_64 发行版或 Docker 镜像——这里的用户态是 aarch64。
- 需要内核模块、内核调试、eBPF 这类真正碰内核的东西。
- 想找一个免运维的云端开发环境，看重多人协作与预览地址。
