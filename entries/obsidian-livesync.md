---
title: Self-hosted LiveSync
repo: vrtmrz/obsidian-livesync
license: MIT
language: TypeScript
gh_stars: 13228
pushed: 2026-12-15
added: 2026-12-16
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 在 Obsidian 社区插件里装 Self-hosted LiveSync，再用仓库 docker/ 的 compose 起一个 CouchDB（或走 P2P 加公共信令中继），填好连接信息点 Quick Setup 即开始同步；docker/README 写明在 Windows Docker Desktop 上实测通过
why_alive: 2021-10-12 建仓，2026-12-15 仍在提交；12-14 同日发 1.0.55 与 1.0.56，12-04 发 1.0.54
why_docs: README 按选后端、准备后端、连设备、验证四步写，附三种后端成本与维护量对比表；docs/ 下有 quick_setup、setup_own_server、setup_flyio、setup_cloudant、setup_object_storage、setup_p2p、settings、recovery、troubleshooting 与多篇 design_docs，README 另有中/日文版
why_release: 正式 release 按 1.0.x 语义化版本推进，latest 指向 1.0.56（2026-12-14）；旧版 Obsidian 由社区插件市场自动回退到兼容版本
why_demo: README 顶部嵌多设备同步演示 GIF；docker/ 下是可运行的完整 CouchDB 栈（compose + couchdb-init.sh + Caddy/Tailscale/Cloudflare Tunnel 三种反代配置），另有 test/fixtures、WebPeer 浏览器工具与 Fly.io 部署 notebook
one_liner: 给 Obsidian 用的自托管同步插件：数据放自己的 CouchDB 或 S3/R2 桶，或直接 WebRTC 点对点，可选端到端加密，按块增量同步，1.0 起还能同步设置、主题、插件与隐藏文件。
tags: 笔记, 同步, 自托管, 隐私, Obsidian
---
## 解决的问题

Obsidian 用户的同步选项一直不太舒服：官方 Obsidian Sync 是订阅制、数据在对方服务器；iCloud、OneDrive 这类网盘各端并发编辑时容易打架，移动端还会遇到后台限制；自建 Syncthing 则要在手机上折腾常驻进程。

Self-hosted LiveSync 把同步做成「自己的后端 + 开源插件」。后端三选一——CouchDB（自建 VPS/NAS/Docker，或 Fly.io、IBM Cloudant）、对象存储（Cloudflare R2、AWS S3、MinIO）、纯 WebRTC 点对点（只借公共信令中继做发现，内容走加密点对点连接）。实现上把文件切成块、按修订记录块顺序（Journal Sync）：改一段只传变化的块，未变块复用；能自动合并简单冲突，可选端到端加密；1.0 支持自定义同步（设置、主题、插件、snippets）与隐藏文件同步。库始终是本地普通文件，停用插件也照常读写；出问题有恢复文档，另有 CLI 可不经 Obsidian 访问同步数据。

## 评分依据

- **开箱即用**：Obsidian 社区插件市场装插件，后端按 `docker/README.md` 四步（`cp .env.example .env`、填 CouchDB 账号密码、`docker compose up -d`、`curl` 验证）即可；不想起服务器就走 P2P + 公共信令中继，或按 Fly.io 脚本化部署。docker 栈在 Windows Docker Desktop 上实测过初始化、CORS 与重启。
- **维护活跃**：2021-10-12 建仓，2026-12-15 仍有提交；12-14 同日发 1.0.55、1.0.56，12-04 发 1.0.54。
- **文档充分**：README 给出四步流程与三种后端对比表（实时性、移动端、维护量、月成本）；`docs/` 有 quick_setup、setup_own_server、setup_flyio、setup_cloudant、setup_object_storage、setup_object_storage_costs、setup_p2p、p2p、settings、recovery、troubleshooting 及多篇 design_docs；README 有中、日文版，快速上手可照做。
- **版本规范**：release 按 1.0.x 语义化版本，latest 1.0.56（2026-12-14），旧版 Obsidian 自动回退到兼容版本。
- **有示例**：README 内嵌多设备同步演示 GIF；`docker/` 是可运行的完整 CouchDB 栈（compose、`couchdb-init.sh`、Caddy/Tailscale/Cloudflare Tunnel 配置），另有 `test/fixtures`、WebPeer 浏览器工具与 `setup-flyio-on-the-fly-v2.ipynb`。

## 注意事项

**装完还得有后端。** 插件本身只负责同步逻辑：CouchDB 要自己维护容器/机器、HTTPS 与备份；对象存储模式是「周期或保存时」同步而非实时；P2P 要两端同时在线，移动端受系统后台限制；公共信令中继只做发现、不存数据。README 给的价格（Fly.io 约 $2.34/月起、R2 免费额度内零成本）是 2026-11 的估算，会变。

**别叠用同步。** 官方明确与 Obsidian Sync 不兼容，并要求不要与 iCloud、Obsidian Sync 等其它同步方案同时开；安装或升级前先备份库。

**移动端要能连到 HTTPS 端点。** 桌面用 localhost 可以，iOS/Android 需要公网域名或 Tailscale 这类私有入口；没做过 HTTPS 的 CouchDB 在手机上连不上。

**恢复材料要留好。** 开了端到端加密，口令/恢复材料丢了就解不开；设置同步、隐藏文件同步都属于进阶项，README 建议普通笔记同步跑通后再开。删改文件后要等挂起的操作跑完再关 Obsidian。

**版本门槛与迭代节奏。** 1.0 需要 Obsidian 1.7.2+；1.0.56 仍在快速迭代（12 月已连发多版），迁移或恢复前先读 `docs/recovery.md`。

**服务端成本与维护归你。** 自建 CouchDB 的升级、证书、备份、防公网裸奔都要自己扛；Fly.io/Cloudant/R2 则把数据交给第三方（README 列社区托管商时明确不背书）。

## 不适用场景

- 不想养服务器、也不想折腾 P2P 的人：官方 Obsidian Sync 更省事（付费、数据在对方服务器）。
- 需要多人同时实时编辑同一文档的协同场景：它做的是文件同步与简单冲突自动合并。
- 已在用 iCloud/网盘同步、又不想改习惯的。
- 需要团队集中管理与审计、或不能自担服务器安全责任的组织。

