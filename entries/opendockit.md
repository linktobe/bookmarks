---
title: OpenDocKit
repo: hyeonsang010716/OpenDocKit
license: MIT
language: Python
gh_stars: 130
pushed: 2026-12-20
added: 2026-12-20
met: 开箱即用, 维护活跃, 文档充分, 版本规范, 有示例
why_runs: pip install opendockit 后一行 convert_file("report.pdf") 或命令行 opendockit report.pdf 就出 Markdown，纯离线、不要 GPU 也不用下模型，Python 3.11.5+；不想装可先开 Hugging Face Space 在浏览器试
why_alive: 2026-11-11 建仓，2026-12-20 仍在提交；11-30 到 12-20 从 v0.4.0 连发到 v0.4.5，此前 v0.3.13 起基本两三天一版
why_docs: README 近五百行，覆盖安装、Quick start（转换、分块、看图的视觉模型、PDF 表格标题修正、服务化、CLI、各框架集成）、支持格式表、与七个同类工具的对比及自曝短板；docs/ 下有 formats、options、images、refine、server、integrations、integration-guide、design、limitations 与 decisions，另有英韩中日四版 README 和 benchmarks/README
why_release: 正式 release 按 v0.4.x 语义化版本推进，latest 指向 v0.4.5（2026-12-20）
why_demo: examples/ 下每种格式都有样例文档、对应的输出 Markdown（含与不含视觉模型两种）以及 run_examples.py、make_samples.py 可直接跑；README 顶部嵌演示 GIF，另有 HF Space 在线试与 benchmarks/ 可复现脚本
one_liner: 一个 Python 函数把 PDF、Office、韩文 HWP/HWPX、ODF、RTF、EPUB、HTML、邮件与图片转成干净的 LLM-ready Markdown：保结构、按页分节、可接视觉模型读图，自带 CLI、MCP 与主流 RAG 框架接入。
tags: 文档, 文档转换, Markdown, RAG, Agent
---
## 解决的问题

把文档喂给 LLM 或 RAG，第一步通常是转成 Markdown，但通用转换器只处理理想情况：合并单元格被拆散、多栏 PDF 读成串行、边线表格变不成表、扫描件直接空内容、韩文 HWP 干脆读不了；转完还得自己按页切块、给表格补表头、把图注接回原位。走 OCR 或大模型方案又往往要 GPU、下模型或按页付费。

OpenDocKit 是一套纯 Python、离线、确定性的解析器。`pip install opendockit` 后 `convert_file("report.pdf")` 返回三样东西：`result.text`（Markdown，含标题、表格、列表、脚注与 LaTeX 公式）、`result.sections`（按页/幻灯片/表切好，方便引用「第 3 页」）与 `result.warnings`（跳过了什么、哪里做了近似）；`result.chunks(1000)` 与 `outline()` 直接给出带标题路径的搜索块。它按内容而不是扩展名判断真实格式（`.xls` 里的 HTML 表、`.doc` 里的 MHTML 各归其位）；从零写了 HWP 5.x 解析器，把 HWPX、CP949、NFC 这些韩国办公文档当一等公民；对不可信上传有防护（zip 炸弹、合并单元格爆炸、递归 PDF、多 GB 图片），`IsolatedConverter` 用一次性子进程限时限内存，坏文件只崩一个 worker。

需要读图或扫描件时再按需接 OpenAI、Claude 或 Gemini：图片/图表/扫描页被描述或转写后放回原位，装饰图被过滤；也能让视觉模型修正 PDF 的无框表格与标题（删改字词的修正会被丢弃）。生态侧提供 LangChain、LlamaIndex、LightRAG 加载器，Langflow 组件，MCP 服务器，Open WebUI 文档加载器，Dify、Hermes Agent、Claude Code 插件与 OpenClaw skill，外加独立 CLI。

## 评分依据

- **开箱即用**：`pip install opendockit` 后一行 `convert_file("report.pdf")`，或 `opendockit report.pdf` 直接输出 Markdown（`--json` 给分节/元数据/告警）；不需 GPU、不下模型、转换全程不联网，Python 3.11.5+ 即可，另有 Hugging Face Space 免安装试。
- **维护活跃**：2026-11-11 建仓，2026-12-20 仍有提交；11-30 至 12-20 从 v0.4.0 连发到 v0.4.5，再往前 v0.3.13 起基本两三天一版。
- **文档充分**：README 交代安装（含各 optional extra 与平台注意事项）、Quick start 全链路、支持格式表、对比数据与短板、贡献与测试命令；`docs/` 下有 formats、options、images、refine、server、integrations、integration-guide、design、limitations 与 decisions 记录；另有英、韩、中、日四版 README，`benchmarks/` 公布方法与原始结果。
- **版本规范**：release 按 v0.4.x 语义化版本推进，latest 指向 v0.4.5（2026-12-20）。
- **有示例**：`examples/` 下每种格式一份样例文档、对应的 Markdown 输出（含与不含视觉模型两种）与 `run_examples.py`、`make_samples.py`；README 顶部嵌转换演示 GIF，另有 HF Space 演示与可复跑的 benchmark 脚本。

## 注意事项

**不自带 OCR 与模型。** 默认安装只做规则解析与内嵌图提取；扫描件、图片文字与图表理解要接视觉模型（OpenAI/Claude/Gemini），页面会发到对应服务商并按调用计费，`refine` 的表格/标题修正也是每页一次调用。想完全离线就只吃文本与内嵌图。

**README 的对比数据是作者口径。** 26/31 格式、结构检查 49/49、PDF 分数与耗时都来自仓库里的 `benchmarks/` harness，其中 49 项结构检查是作者自己写的，「新轮」的评分规则也是作者发布；作者同时把落后项列了出来——公开 PDF 基准 0.891 vs kordoc 0.965、表格 0.831、321 份 PDF 用时 406 秒 vs kordoc 96 秒。独立复现前，把这些当作者自测而非定论。

**表格与速度是弱项。** 作者直说表格是最弱的一项，长文档也慢于几位对手；吞吐优先或表格特别复杂时，值得对比 kordoc、DocVortex、Docling。

**旧版 .doc/.ppt 的图片要 LibreOffice。** 不装只读文本、表格、标题、列表、备注与强调；装了才带图片、页眉页脚与图表。其余格式都由它自己读。

**平台小坑。** Windows 上畸形 HTML、超 256K 字符或深度嵌套的邮件会退回旧解析器、可能丢内容（有警告）；Windows on Arm、32 位 Python 与 Intel Mac 上装加密依赖要用 `pip install --prefer-binary opendockit`；HEIC 支持放在可选 extra 里，会拉入 GPL/LGPL 编解码库（默认依赖作者称只有 MIT/BSD/Apache 风格，不含 PyMuPDF、pyhwp）。

**很年轻、基本单人维护。** 2026-11-11 建仓到 12-20 才一个多月，贡献者里作者本人 1798 次提交、另两人合计 9 次（含 dependabot）；130 star、3 条 open issue。0.4.x 的 API 与选项仍可能变，接生产前锁版本。

**接批处理注意预算开关。** 默认 `max_chars` 超限会中途停止而不是截断后返回，要看 `result.exceeded`；LangChain/LlamaIndex 按文档给的 `mode` 选 `sections` 或 `chunks`。

## 不适用场景

- 要离线 OCR 识别扫描件、又不愿调云端视觉模型的。
- 表格结构特别复杂或要求极高吞吐的批量 PDF 解析（同轮 kordoc 更强）。
- 需要长期稳定 API、成熟商业支持的生产管线（0.4.x，几乎单人维护）。
- 想要现成网页应用或图形界面：它是 Python 库 + CLI，浏览器端只有 HF Space 演示。
