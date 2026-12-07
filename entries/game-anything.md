---
title: Game-Anything
repo: HKUDS/Game-Anything
license: MIT
language: JavaScript
gh_stars: 1361
pushed: 2026-12-07
added: 2026-12-07
met: 开箱即用, 维护活跃, 文档充分, 有示例
why_runs: Node 20.10+ 下 npm install 后 node harness/cli/ga.mjs --help 就能出帮助，ga init 选模板、ga serve 起本地预览，三五条命令出可玩的浏览器游戏
why_alive: 2026-12-06 建仓，2026-12-07 当天仍有提交，处于密集开发期
why_docs: README 覆盖五层架构、CLI 全表、九步制作流程与六项校验、Agent 训练 API、16 个游戏的领域对照表，另有 harness/README、CONTRIBUTING、gamehub/README、RL_STANDARD、HOSTS 等分册
why_release: 仓库无任何 release、无 tag，只有 README 的 News 与 CHANGELOG 式更新
why_demo: games/ 下 16 个游戏各自带 store/play.gif 实操录屏，assets/readme 有封面墙与学习曲线图，模板库可 ga init 后直接玩
one_liner: 香港大学数据智能实验室把「学知识」做成浏览器小游戏：给 AI 编程助手一句话，它按模板造游戏，人玩着学，agent 用同一套规则训练。
tags: 教育, 游戏生成, Agent, 强化学习, 浏览器游戏
---
## 解决的问题

背概念和做题都太慢：知识点在课本里是陈述，进了游戏才是规则。Game-Anything 把学习目标翻译成决策环境——排序算法变成仓库机器人挑拣方式，乐理变成给旋律配和弦，药代动力学变成给陈阿姨排服药时间。玩的人每次选择都立刻看到后果，想赢就必须用到那条知识。

同一套游戏同时是 agent 的训练场：`reset` / `step` 走 seeded 任务，动作有合法掩码，奖励由规则给出，浏览器里玩的和无头训练跑的是同一个模拟。

## 评分依据

- **开箱即用**：Node 20.10+，`npm install` 后 `node harness/cli/ga.mjs --help` 可用；`ga init` 选模板、`ga serve` 起本地地址，第一次跑通不需要写代码。自动化校验要另装 Playwright 的 Chromium。
- **维护活跃**：2026-12-06 建仓，次日仍有提交，README 的 News 标注 12-06 首发，正处密集迭代。
- **文档充分**：README 把五层（Skills / ga CLI / Kits / Agent API / GameHub）、九步制作流程、六项 `ga verify` 检查、CLI 命令表、Python 训练片段都写全了；`harness/README`、`CONTRIBUTING`、`gamehub/README`、`agent-api/docs/RL_STANDARD.md`、`integrations/HOSTS.md` 各自成册。
- **版本规范**（未通过）：没有任何 release 或 tag，只有 README 里的 News 与版本说明。
- **有示例**：16 个首发游戏覆盖 10 个领域，每个都带 `store/play.gif` 实机录屏，README 有封面墙；`games/` 之外的 market 示例用来复现 Q-learning 胜率曲线（3 局后 0%，1536 局后 89%）。

## 注意事项

仓库很大：约 310 MB，`npm install` 与拉取素材偏慢，装在机械盘上要有耐心。

16 个游戏是给 `agx.cool` 的 GameHub 上线用的，README 里的「Play」链接指向在线站点；本地只有骨架、模板与源码，想离线玩要自己 `ga serve`。

游戏素材与知识源大量来自第三方（Kenney、KayKit、Poly Haven、Federal Rules of Evidence、FHWA 信号配时手册等），MIT 覆盖的是代码，素材条款见 `THIRD_PARTY_NOTICES.md`，商用前要逐个核对。

`ga verify` 的六项检查会调用浏览器与规则校验，机器上没有 Chromium 时部分项会失败，需要先 `npx playwright install chromium`。

## 不适用场景

- 想直接打开就玩完整游戏、不愿装 Node 环境的人。
- 需要移动端原生包体或上架审核的项目。
- 想学历史、地理、文学、哲学、概率与几何：roadmap 写明这些领域尚未覆盖，现有 16 个游戏里 12 个偏理工医。
