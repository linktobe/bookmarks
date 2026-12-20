---
title: MITNC-1.0（MIT + NO CLAUDE License）
repo: the-shop/mitnc
license: 自定义许可（MITNC-1.0，GitHub 判为 Other）
language: 无（纯文本）
gh_stars: 5173
pushed: 2026-12-19
added: 2026-12-20
met: 开箱即用, 维护活跃, 文档充分
why_runs: 仓库只有一份 LICENSE 与 README，克隆后按 README 第一步用一条命令替换版权行、拷进自己仓库根目录即生效，不需要构建或运行环境；README 另给 npm、Cargo、pyproject 的元数据改法与 robots.txt 反爬片段
why_alive: 2026-12-19 建仓并完成唯一一次提交，截至 2026-12-20 仅一天；按「近 6 个月内有提交」计为通过，长期活跃度待观察
why_docs: README 分五块说明——为什么存在、覆盖范围（排除谁、不排除谁）、四步应用方法（LICENSE、包元数据、徽章、robots.txt）、三条重要说明（非 OSI 开源、第三方代码、非法律意见），并给出 SPDX 写法 LicenseRef-MITNC-1.0
why_release: 未通过：无 release、无 tag；MITNC-1.0 是许可证名称里的版本号，不是发布版本
why_demo: 未通过：仓库只有 LICENSE 与 README，没有示例工程；README 里的配置片段与 robots.txt 属于使用说明，按模板类仓库的同一标准不计为示例
one_liner: 给所有人的 MIT 式宽松许可，唯独把 Anthropic, PBC 及其关联方、代其行事的员工、爬虫与训练评估管线排除在外，并明确保留文本与数据挖掘权——一份针对 AI 实验室的立场性许可模板。
tags: 许可协议, 版权, 开源文化, AI
---
## 解决的问题

MIT 的承诺是「对所有人一视同仁」——谁都可以用、改、分发、卖。2026-12-18 Anthropic 公告《Expanding our safeguards on AI research》（原文我抓取核对过）：从下一代 Opus 起，屏蔽用户做 LLM 预训练研究（预训练数据、分词器、模型架构、优化器与 scaling，覆盖所有模型规模），并对公开发布的模型加训练层面的限制来压低其 AI R&D 能力；同时明确**内部研究模型不受这些限制**。README 的立场是：公共建设者不该把代码、研究、基准、文章继续捐给一个限制公众 AI R&D、却给自己留出空间的实验室。

MITNC-1.0 的做法是把 MIT 复制一份，在授权对象上开一个洞：除 Anthropic, PBC 之外的任何人仍按 MIT 式的宽松条款使用；被排除方包括 Anthropic 及其 50% 以上控股的关联方、代其行事的董事/员工/外包/代理，以及它拥有或控制的爬虫、抓取器、训练/评估管线、模型、产品与服务（点名 Claude、Claude Code、ClaudeBot 等及内部研究模型）。对被排除方「一切权利保留」，并写明机器可读的文本与数据挖掘退出声明（含欧盟 DSM 指令第 4(3) 条）；分发与衍生作品必须继续受排除条款约束，向被排除方作出的再许可无效。

## 评分依据

- **开箱即用**：克隆后就是一份 LICENSE 文本；README 给出一条 `mktemp` + `curl` + 替换版权行的命令，几分钟内就能把许可挂到自己仓库，不需要任何运行环境。README 还列了 npm（`SEE LICENSE IN LICENSE`）、Cargo（`license-file`）、pyproject（PEP 639 的 `LicenseRef-MITNC-1.0`）的改法与可选的 robots.txt 反爬规则。
- **维护活跃**：2026-12-19 建仓并提交（唯一一个 commit，作者为 The Shop），截至 2026-12-20 仅一天；按「近 6 个月内有提交」通过，能否持续要看后续。
- **文档充分**：README 交代了动机（带 Anthropic 公告链接）、排除与不排除的边界、四步应用方法（含可复制的应用命令）、徽章片段与三条重要说明；SPDX 标识该怎么写（`LicenseRef-MITNC-1.0`，别直接写 `MITNC-1.0`）也写明。
- **版本规范**：未通过。仓库没有 release、没有 tag；`MITNC-1.0` 只是许可证名称里的编号。
- **有示例**：未通过。仓库只有 `LICENSE` 与 `README.md`，没有示例文件或示例仓库；README 里的代码片段是使用说明。

## 注意事项

**它不是 OSI 开源许可。** README 自己写明：Open Source Definition 第 5 条禁止歧视特定个人或组织，所以 MITNC-1.0 只能算 source-available，GitHub 把仓库识别为 Other / custom license（所以本条目 license 字段记作自定义）。拿它对外宣称「本项目开源」时，合规扫描器会归到非标准许可。

**立场性文本，不是法律意见。** README 原话如此。排除对象的定义（关联方、代其行事的员工与外包、爬虫与训练管线）能否在当地法域执行、「向被排除方保留一切权利」实际怎么主张，都没有判例支撑；要挂到商业仓库，建议先找律师看。

**许可拦不住抓取。** 保留权利只是「未授权」，不等于技术封锁；README 给的 robots.txt 只对自愿遵守的爬虫有效，而且管不到 GitHub 仓库页面。要实际防护仍得靠私有仓库、访问控制或其他手段。

**不能剥掉上游许可。** 只对你持有版权或有权再许可的作品套用；依赖、fork 与第三方代码里的 MIT、Apache-2.0、BSD、GPL 声明必须原样保留。

**仓库很新，作者把它当立场表达。** 2026-12-19 建仓到 12-20，只有单个 commit，5,000+ star 与 100+ fork 都是一夜之间的热度；维护方 The Shop 是一家 Web 开发代理商（the-shop.io），会不会继续维护、有没有 1.1，目前无从判断。所引 Anthropic 公告我核对过原文，内容与 README 转述一致。

## 不适用场景

- 需要 OSI 认证或 SPDX 标准列表内许可的企业采购、招标与合规扫描。
- 希望作品被任何人（包括 Anthropic）用于训练、评估或研究的开放科研与数据集项目。
- 没有版权或需沿用上游协议的二次分发场景。
- 需要经过司法或长期社区检验的稳定许可文本的团队。
