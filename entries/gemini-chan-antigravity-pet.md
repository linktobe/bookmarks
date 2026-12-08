---
title: Gemini-chan（Antigravity 桌宠）
repo: OrangeOrcaDraws/gemini-chan-antigravity-pet
license: NOASSERTION（代码 MIT；角色美术与预览图仅限非商业、需署名 @OrangeOrcaDraws）
language: JavaScript
gh_stars: 53
pushed: 2026-12-08
added: 2026-12-08
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: macOS/Linux 一条 agy plugin install 就装进 Antigravity 侧栏，Windows 克隆后跑 install.ps1 即可；主界面零依赖，桌面漂浮宠物按需再装 Electron
why_alive: 2026-12-07 建仓，2026-12-08 仍在提交并发布 v1.0.1
why_docs: README 覆盖三种安装方式、桌面端安装与快捷键、双环绑定、29 个动画状态触发条件表、气泡与音效、自定义台词与自定义状态，配预览 GIF 与 29 状态展示图
why_release: v1.0.1 正式 release，语义化版本
why_demo: README 内嵌侧栏与桌宠的 GIF 实机预览，docs/images 有 29 个状态的键帧合集与各状态说明表，仓库本身即可直接装上看效果
one_liner: 给 Google Antigravity 装一只会跟着 build 状态变化的二次元桌宠：29 个透明 WebM 动画、实时额度与上下文双环、中英日三语，且不占一个 prompt token。
tags: 桌宠, Antigravity, 插件, Electron, 动画
---
## 解决的问题

在 Antigravity 里跑 agent 时，屏幕上只有代码在滚，你看不出它是在思考、读文件还是被工具卡住；额度快用完、上下文快撑满，也没有任何提示，只能自己去翻面板。人对着这样的界面写一下午，注意力只能靠意志力撑。

Gemini-chan 用 Antigravity 官方的插件格式（`plugin.json` + `hooks.json` 六个生命周期钩子 + 一个辅助面板 sidecar）把这些状态接出来：agent 开始思考、写文件、读目录、跑终端命令、搜索、完成、报错，都会切成对应的动画；侧栏和可选桌面漂浮宠物共用 29 个透明 VP9 WebM 动画（PNG 帧兜底）。侧栏实时显示 Model Quota 与 Context 两个环：前者跟 Antigravity 后台每 30 秒刷新的账号额度（Gemini 与 Claude/GPT 的周配额、5 小时配额），后者是当前会话的上下文占用、分类明细与缓存命中率；点任意额度行或环就能把它绑到桌面环上。所有钩子与统计都在本地，不写进模型 prompt，所以是零上下文开销。

## 评分依据

- **开箱即用**：macOS/Linux 用 `agy plugin install <repo>` 一条命令，或在 Antigravity 会话里让 agent 装；Windows 克隆后跑 `.\scripts\install.ps1`（CLI 装的 hook 是 POSIX 脚本，Windows 必须走这个）。装完重启 Antigravity，在 Overview 的 Plugins 里打开即可。前置条件只有 Antigravity 桌面版与 Node 22+。
- **维护活跃**：2026-12-07 建仓，2026-12-08 仍有提交，同一天发布 v1.0.1。
- **文档充分**：README 写清三种安装法、Electron 桌面端的安装与快捷键、双环的绑定与显示模式、29 个动画状态的触发条件表、气泡与音效规则、自定义台词与新增状态的完整步骤，并附预览 GIF 与 29 状态展示图。
- **版本规范**：v1.0.1 正式 release，语义化版本。
- **有示例**：README 内嵌侧栏 + 桌宠的实机 GIF，`docs/images/states-showcase.png` 是 29 个动画的键帧合集，状态表逐条说明何时触发；装上就能看到全部效果。

## 注意事项

**代码与美术不是同一个许可。** 代码 MIT，但角色美术、预览图只允许非商业使用并署名 @OrangeOrcaDraws，`LICENSE` 里有细则。想拿角色形象做商用周边、直播打赏位或产品内置形象，需要另行授权；改代码二次开发可以，但要保留署名。

**只在 Antigravity 里活着。** 额度环读的是 Antigravity 自己的账号配额与本地 transcript，离开这个客户端就没有数据源；纯终端、VS Code、Cursor 都用不上。同作者另有 dsh-pet（DeepSeek Harness）与 GPT-chan（Codex Desktop）两个兄弟项目。

**非官方插件，跟着 Antigravity 的插件格式走。** 它依赖官方的 `plugin.json`、六钩子 `hooks.json` 与 sidecar 约定，Antigravity 改格式就可能失效；建仓才一天、版本 1.0.1，成熟度还低，出问题先看 Issues 里有没有同款。

**Windows 有专门的坑。** 用 CLI 的 `agy plugin install` 会保留 POSIX 的 `run-hook.sh`，在 Windows 上钩子跑不起来；必须用 `install.ps1` 把 `hooks.json` 改成 node 调用。执行策略拦脚本时用 `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\install.ps1`。

**桌面漂浮宠物要额外装 Electron。** 侧栏本身零依赖，但想让它浮在桌面上，得让 Electron 装到 `~/.antigravity-gemini-chan/desktop-runtime/`（体积不小，首次安装要联网）；Linux 还需要合成式 X11 或带托盘支持的 XWayland。

**动画重度依赖 WebM 解码。** 29 个状态是透明 VP9，显卡/驱动不支持时会回落到 PNG 帧序列，观感会掉一档。

## 不适用场景

- 不用 Antigravity 的开发者（这条桌宠没有独立用途）。
- 需要把角色形象用于商业产品、广告或线下物料的人（美术许可只到非商业）。
- 追求稳定长期可用的生产工具：这是个人作品、刚发布一天，随时可能因上游插件格式变化中断。
- 机器上没有 Node 22+ 或无法安装 Electron 的环境。
