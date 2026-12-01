---
title: Karakeep
repo: karakeep-app/karakeep
license: AGPL-3.0
language: TypeScript
gh_stars: 30973
pushed: 2026-11-29
added: 2026-12-01
met: 开箱即用, 维护活跃, 文档充分, 版本规范
why_runs: docker compose 起 app、Meilisearch 与抓取用的 Chrome，填四个环境变量，打开 3000 端口就能收第一条书签
why_alive: 最近一次提交于 2026-11-29，v0.35.0 于 2026-11-15 发布
why_docs: 文档站覆盖 Docker、Unraid、Kubernetes 安装与配置、API、集成
why_release: v0.35.0 三段式版本号，移动端另有独立发布线
why_demo: 未通过：演示是 try.karakeep.com 的只读实例，仓库内没有示例
one_liner: 链接、笔记、图片与 PDF 一起收的自托管书签库，带 AI 打标与全文检索。
tags: 书签, 自托管, 知识管理
---
## 解决的问题

浏览器书签解决不了「收进来之后怎么找」：链接、截图、PDF、随手记分散在不同地方，标题与描述要手工补，搜的时候只能靠记忆。Karakeep（原 Hoarder）把这些收进一个自托管库：贴链接自动抓标题、描述与预览图，图片与 PDF 一并存，按列表整理，多人协作，全文与语义检索，LLM 自动打标与摘要，规则引擎做自动归类，图片 OCR 出文字。

周边的钩子也齐：Chrome、Firefox、Safari 扩展，iOS 与 Android 客户端，移动端离线阅读，RSS 自动收集，浏览器书签经 floccus 同步，整页归档防链接失效，yt-dlp 归档视频，支持从 Chrome、Pocket、Linkwarden、Omnivore 等导入。

技术上 Next.js + Drizzle + Better Auth + tRPC，抓取用 Puppeteer，搜索用 Meilisearch。自托管按官方 compose 文件起 app、Meilisearch 与抓取用的 Chrome，填版本、密钥、Meili key 与站点 URL 四个变量，`docker compose up -d` 后打开 3000 端口就是登录页。AI 打标可选：配 OpenAI key，或改接 Ollama 跑本地模型。

不想自己搭，也有托管版 Karakeep Cloud，以及一个只读演示实例可以先用。

## 评分依据

- **开箱即用**：docker compose 起 app、Meilisearch 与抓取用的 Chrome，填四个环境变量，打开 3000 端口就能收第一条书签。
- **维护活跃**：最近一次提交于 2026-11-29，v0.35.0 于 2026-11-15 发布。
- **文档充分**：文档站覆盖 Docker、Unraid、Kubernetes 安装与配置、API、集成。
- **版本规范**：v0.35.0 三段式版本号，移动端另有独立发布线。
- **有示例**：未通过。演示是 try.karakeep.com 的只读实例，仓库内没有示例。

## 注意事项

许可证是 AGPL-3.0。自己用没问题；改完对外提供网络服务，要按许可证向使用者提供对应源码。商用或做二次分发前先读条款。

自托管是一套栈，不是一个二进制：app、Meilisearch、抓取用的 Chrome 三个容器，加上持久化卷与定期备份。资源占用随归档量涨，装之前留好磁盘；升级前备份数据库，0.x 版本的迁移不保证回退。

AI 功能默认把内容发给所配的服务商。要用本地模型就接 Ollama，否则标题、正文与图片会离开你的服务器；不配 AI 也能用，只是没有自动打标与摘要。

版本还在 0.x，配置项与接口会变，仓库有七百多个 open issue；遇到问题先搜 issue 与 release notes。移动端与浏览器扩展都要填服务器地址，离线阅读只缓存已经抓取的内容。

仓库里的演示是外部只读实例，不是可运行的示例工程。

## 不适用场景

- 不想维护服务器、容器与备份。
- 需要开箱即用的托管服务，且数据必须留在本地。
- 完全不想用 AI，也不想配任何外部 API。
