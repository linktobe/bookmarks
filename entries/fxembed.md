---
title: FxEmbed
repo: FxEmbed/FxEmbed
license: MIT
language: TypeScript
gh_stars: 6536
pushed: 2026-12-24
added: 2026-12-24
met: 开箱即用, 维护活跃, 文档充分, 有示例
why_runs: 公共实例改链接前缀即可用（twitter.com 前加 fx、x.com 前加 fixup、bsky.app 前加 fx）；自托管按 README 用 Docker Compose 一条命令起本地服务
why_alive: 最近一次提交于 2026-12-24
why_docs: docs.fxembed.com 提供完整文档、API 参考与自托管指南，README 附 Docker/Wrangler 部署步骤
why_release: 未通过：无正式 Release 发布
why_demo: 仓库含 test/fixtures 测试夹具与多份可直接照抄的配置模板（.env、wrangler、branding、credentials 的 .example），公共实例本身可直接粘贴链接试用
one_liner: 让 X/Twitter 与 Bluesky 链接在 Discord、Telegram 里正常嵌入：多图、视频、投票、引用与翻译，还能自托管。
tags: 嵌入, Discord, 自托管, 工具
---
## 解决的问题

X/Twitter 与 Bluesky 的原生链接粘贴到 Discord、Telegram 等聊天软件时，预览经常残缺：多图只剩一张、视频不播放、投票和引用丢失。FxEmbed（FxTwitter / FixupX / FxBluesky）的做法是改域名前缀拿到服务端的结构化元数据：twitter.com 链接前加 `fx`、x.com 前加 `fixup`、bsky.app 前加 `fx`，聊天软件抓取时就能展示多图、视频、投票、引用、翻译等完整内容。它是一个 Cloudflare Worker，有公共实例可直接用，也提供 Docker/Wrangler 镜像供自托管。

## 评分依据

- **开箱即用**：公共实例改链接前缀即可用；自托管按 README 用 Docker Compose 一条命令在本地 8787 端口起服务验证。
- **维护活跃**：最近一次提交于 2026-12-24。
- **文档充分**：docs.fxembed.com 提供完整文档、API 参考与自托管指南，README 附 Docker/Wrangler 部署步骤。
- **版本规范**：未通过。无正式 Release 发布。
- **有示例**：仓库含 test/fixtures 测试夹具与多份可直接照抄的配置模板，公共实例本身可直接粘贴链接试用。

## 注意事项

嵌入效果依赖上游 X/Bluesky 的数据与接口可用性，平台改版时可能短暂失效。自托管到生产需自备域名与凭据配置（`.env`、`wrangler.toml`、`branding.json`、credentials 均有 `.example` 模板，`CREDENTIAL_KEY` 等运行时机密经环境注入）；Docker 镜像把 `.env` 在构建期打包，改域名等构建期配置后需重建镜像。公共实例的可用性与限流受运营方约束。本项目与 X Corp、Twitter 无隶属关系。

## 不适用场景

- 需要站点内原生渲染推文卡片（应使用官方嵌入组件）的场景。
- 隐私要求高、不能让第三方服务代理访问社交链接的场景（可改自托管）。
- X/Bluesky 接口本身不可用时，任何嵌入方案都无法生成预览。
