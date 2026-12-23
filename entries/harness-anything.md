---
title: Harness Anything
repo: yb2460/harness-anything
license: MIT
language: Python
gh_stars: 3657
pushed: 2026-10-09
added: 2026-12-23
met: 开箱即用, 维护活跃, 文档充分, 有示例
why_runs: pptengine 子项目路径无关、克隆即可运行，pip install -r requirements 后跑 examples/build_demo.py 直接生成 PPTX
why_alive: 最近一次提交于 2026-10-09
why_docs: README_CN 分模块给出安装、前置条件与可直接照抄的命令，WPS 与 ppt-engine 另有子目录 README
why_release: 未通过：无正式 Release 发布（Releases 页为空）
why_demo: ppt-engine examples/ 有 build_demo.py 与 build_from_json.py 两种生成路径，WPS/ 下另有 5 校招生数据的成套脚本、模板与 JSON 可直接跑
one_liner: AI 智能体操控中枢：用 CLI 与 COM 操控 WPS/Office、Zotero、Photoshop 与 Illustrator，附学术技能与 PPT 生成引擎。
tags: Agent, 自动化, 办公, 学术
---
## 解决的问题

让智能体直接操作本地桌面软件，而不是隔着桥接层写文件：Harness Anything 把办公、设计与学术三类工作收进一套 CLI + COM 自动化。WPS/Microsoft Office 一侧有 47 个 CLI 命令操控 Word/Excel/PowerPoint（段落、表格、公式、幻灯片、PPT 设计系统与全格式导出）；Zotero 一侧集成 27 个学术 Skill（检索、综述与论文写作、审稿、图表与完整流水线）；Illustrator 与 Photoshop 各有一套 agent-harness，通过 Windows COM 让智能体创建和编辑矢量图与位图；另有 pptengine 通用 PPT 生成引擎（代码驱动与 JSON 驱动两种方式）置于 WPS/ 下，并附 5 校招生数据全景 PPT 的成套案例。

## 评分依据

- **开箱即用**：pptengine 子项目路径无关、克隆即可运行，`pip install -r requirements` 后跑 `examples/build_demo.py` 直接生成 PPTX。
- **维护活跃**：最近一次提交于 2026-10-09。
- **文档充分**：README_CN 分模块给出安装、前置条件与可直接照抄的命令，WPS 与 ppt-engine 另有子目录 README。
- **版本规范**：未通过。无正式 Release 发布。
- **有示例**：ppt-engine examples/ 有两种生成路径，WPS/ 下 5 校案例的模板、JSON 与脚本齐全可直接跑。

## 注意事项

仅 Windows 10/11，需要 Python 3.10+ 与 pywin32；实际操控依赖本机已安装并授权的对应桌面应用（WPS 2019+ 或 Microsoft Office 2016+、Zotero 7+，Illustrator/Photoshop 2023+ 为可选），COM 自动化与本机 Office VBA 兼容、改 ProgID 即可切换 WPS/MS Office。仓库是伞状合集：部分子项目以独立 pip/git 方式安装（如 cli-anything-wps），使用前按各子模块 README 核对。商业桌面软件的许可证与本仓库 MIT 许可证相互独立。

## 不适用场景

- macOS / Linux（COM 自动化仅 Windows）。
- 没有对应桌面应用、纯无头服务端环境。
- 不希望智能体直接改动本地 Office 文档与设计稿的场景。
