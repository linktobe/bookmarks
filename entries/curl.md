---
title: curl
repo: curl/curl
license: curl 许可（MIT 变体）
language: C
gh_stars: 43734
pushed: 2026-11-28
added: 2026-11-29
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 系统普遍自带 curl；从源码走 configure 与 make，几分钟就能得到可用的二进制
why_alive: 最近一次提交于 2026-11-28，8.23.0 发布于 2026-10-14
why_docs: README 指向 INSTALL 与文档站，docs/ 里有 manpage 源与 142 份 C 示例
why_release: 8.23.0 采用三段式版本号，tarball 附 GnuPG 签名与校验
why_demo: docs/examples 下有 142 个可直接编译运行的 libcurl 示例，另附 Makefile.example 与 CMakeLists
one_liner: URL 传输这一层的事实标准，同一套引擎撑起命令行与二十多种协议。
tags: 网络, 命令行, 开发工具
---
## 解决的问题

每一次「把某个 URL 的内容取回来」，底层都要重做一遍同样的事：解析 URL、建连接、TLS 握手、过代理、跟随重定向、解分块编码、处理断点续传与认证、设超时与重试。每个语言、每个项目都各自实现一遍，差异全在边角里。

curl 把这层收敛成两个东西：`libcurl` 这一套稳定的 C API，和一个命令行工具。协议覆盖 HTTP/1.1、HTTP/2、HTTP/3、FTP、SFTP、SMTP、IMAP、MQTT、WebSocket 等二十多种，TLS 后端、代理、认证、cookie、限速都在同一套选项里。命令行用来调接口、写脚本、排查「到底是服务端还是客户端的问题」；libcurl 则被嵌进语言绑定、App 与固件里，PHP 的 curl 扩展就是直接包它。

## 评分依据

- **开箱即用**：系统普遍自带 curl；从源码走 configure 与 make，几分钟就能得到可用的二进制。
- **维护活跃**：最近一次提交于 2026-11-28，8.23.0 发布于 2026-10-14。
- **文档充分**：README 指向 INSTALL 与文档站，docs/ 里有 manpage 源与 142 份 C 示例。
- **版本规范**：8.23.0 采用三段式版本号，tarball 附 GnuPG 签名与校验。
- **有示例**：docs/examples 下有 142 个可直接编译运行的 libcurl 示例，另附 Makefile.example 与 CMakeLists。

## 注意事项

许可不是标准 MIT。curl 的许可证与 MIT 几乎一致，但措辞与要求各自成篇，分发时要保留版权与许可声明；GitHub 把它识别为 Other，别顺手标成 MIT。

从源码编译要先选 TLS 后端：OpenSSL、Schannel、GnuTLS、wolfSSL、mbedTLS 各有取舍，它决定支持哪些 TLS 版本、证书从哪里来、二进制多大、能不能用 HTTP/3。Windows 上官方推荐用 curl-for-win 的预编译包，自己搭 MSVC 环境徒增麻烦。

命令行选项有几百个（`curl --help all` 才能看全），默认行为与直觉不同的地方不少：不跟随重定向，要加 `-L`；`-k` 会关掉证书校验；`-d` 会把请求标成表单编码，发 JSON 得自己写 `Content-Type`；`--data-binary @file` 与 `-d @file` 对换行的处理不一样。

每个版本都在修安全问题，发版大致每八周一次。长期不升级的容器镜像与老设备，最常见的问题就是旧 TLS 与已公开的 CVE。

仓库里没有预编译二进制：Releases 只有源码 tarball 与签名。要二进制去 curl.se 或系统包管理器取。

测试套件很大，`tests/data` 下两千多个用例，全量跑一次要等很久；改代码时按需跑子集。

GitHub 上的 docs/ 主要是 manpage 与示例的源文件，正式文档在 curl.se/docs；命令行自带的 `curl --manual` 就是完整手册。

## 不适用场景

- 想要图形化的接口调试工具，那是 Postman、Insomnia 一类。
- 需要执行页面脚本、等前端渲染后再取内容——curl 只取原始响应。
