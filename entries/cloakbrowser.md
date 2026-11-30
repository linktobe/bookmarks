---
title: CloakBrowser
repo: CloakHQ/CloakBrowser
license: MIT（封装层）+ 二进制单独授权
language: Python
gh_stars: 34256
pushed: 2026-11-29
added: 2026-11-30
met: 维护活跃, 文档充分, 版本规范, 有示例
why_runs: 未通过：第一次 launch 要邮箱领许可证 key，再下约 200 MB 的 Chromium，不是装完即用
why_alive: 最近一次提交于 2026-11-29，Chromium 156 构建于 2026-11-21 发布
why_docs: README 覆盖安装、代理、地理匹配、CDP、Docker 与逐站点排错，CHANGELOG 记到每个构建
why_release: 按 Chromium 版本发 Tag 并附 SHA256SUMS 与 GPG 签名，封装层 0.7.3 走三段式版本号
why_demo: 仓库内 examples/ 有可直接运行的脚本，tests/ 有检测用例
one_liner: 指纹改在 C++ 源码层的 Chromium，三行代码替掉 Playwright。
tags: 抓取, 自动化, 隐私
---
## 解决的问题

自动化抓取与回归测试碰到反爬，常规做法是在 JavaScript 注入或启动参数上打补丁：playwright-stealth、undetected-chromedriver、puppeteer-extra。这些补丁本身可被识别，Chrome 一升级还容易失效，维护成本落在使用方。

CloakBrowser 换了一层：直接改 Chromium 的 C++ 源码，把 87 处指纹相关行为编进二进制——canvas、WebGL、音频、字体、GPU、屏幕、WebRTC、网络时序、自动化信号、CDP 输入行为。对外是 Playwright 与 Puppeteer 的 drop-in：`from cloakbrowser import launch`，之后的 `new_page()`、`goto()` 全部照旧，原有自动化代码不用改。第一次启动会下载对应平台的构建（约 200 MB），之后从缓存起。

作者公布的自测数据（2026 年 11 月，Chromium 156）：reCAPTCHA v3 得分 0.9，原生 Playwright 0.1；Cloudflare Turnstile 通过；FingerprintJS 通过；BrowserScan 4/4；deviceandbrowserinfo 24/24；`navigator.webdriver` 为 false；TLS 指纹与 Chrome 一致；CDP 检测未命中；自称对 50 多个检测站测过。除指纹外还有两件事帮忙：`humanize=True` 让鼠标走贝塞尔曲线、按键带节奏、滚动像人；`geoip=True` 让时区与语言跟代理出口 IP 对齐，否则 UTC 加 en-US 本身就是机器人信号。

工程配套齐全：持久化 profile（cookie、localStorage 与指纹 seed 跨会话保留）、SOCKS5 与带认证的 HTTP 代理、`cloakserve` 按 seed 派生多个浏览器身份、Docker 镜像与 Compose 示例、.NET 客户端、Nix flake。二进制下载走 Ed25519 签名校验，镜像被换也装不进假包。

## 评分依据

- **开箱即用**：未通过。第一次 launch 要邮箱领许可证 key，再下约 200 MB 的 Chromium，不是装完即用。
- **维护活跃**：最近一次提交于 2026-11-29，Chromium 156 构建于 2026-11-21 发布。
- **文档充分**：README 覆盖安装、代理、地理匹配、CDP、Docker 与逐站点排错，CHANGELOG 记到每个构建。
- **版本规范**：按 Chromium 版本发 Tag 并附 SHA256SUMS 与 GPG 签名，封装层 0.7.3 走三段式版本号。
- **有示例**：仓库内 examples/ 有可直接运行的脚本，tests/ 有检测用例。

## 注意事项

不是纯开源。封装层（Python、JS、.NET）是 MIT，Chromium 二进制要许可证：免费 key 一个邮箱、一路并发、最新构建；多并发与提前拿到新构建要 Pro。二进制另有 `BINARY-LICENSE.md`，不允许再分发，给第三方做 OEM 或 SaaS 要单独授权。只取 MIT 那部分，等于只有一层壳。

免 key 的旧路还在：`pip install "cloakbrowser<0.7"` 能拿到 v146 构建，但它不再更新，检测一升级就废，只适合临时对照。

体积与门槛：二进制约 200 MB，首次启动要下载；无终端环境（CI、Docker）要设 `CLOAKBROWSER_LICENSE_KEY`，否则起不来。macOS 上二进制是 ad-hoc 签名，首次可能被 Gatekeeper 拦住，要 `xattr -cr` 清隔离属性。

它不解验证码，只是让验证码不出现；也不带代理池，住宅代理要自己买。按 README 的说法，多数拦截来自三件事：数据中心 IP 的信誉、时区语言与出口 IP 不匹配、headless 被识别——不是指纹本身。所以花在代理上的钱通常比花在工具上更值。

这是持续的猫鼠游戏。作者在 FAQ 里承认「迟早可能被检测到」，卖点正是每天在改；免费 key 永远拿最新构建、不能 pin 版本，要 pin 老版本只有付费 key。把生产抓取压在这上面，要有随时换方案的心理准备。

合规边界要自己划。FAQ 明确禁止未授权自动化、撞库与批量注册；工具本身不判断目标站点条款与当地法律。拿它绕开别人站点的风控之前，先看对方条款与所在地的计算机相关法规。

两个技术坑：Python 同步 API 里 `page.wait_for_timeout()` 会发 CDP 命令，reCAPTCHA 看得见，要等就分段 sleep；SOCKS5 或带认证的 HTTP 代理设置在浏览器上，Playwright 自己的 `context.request`、`route.fetch()` 不走代理，会暴露真实 IP，要在页面里 fetch。

## 不适用场景

- 想解验证码，或者要现成的代理池。
- 目标站点没有反爬，普通 Playwright 就够。
- 需要完全开源、能自己编译的浏览器。
