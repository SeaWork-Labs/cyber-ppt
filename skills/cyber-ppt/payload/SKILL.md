---
name: cyber-ppt
display_name: '咨询风PPT'
display_name_en: 'Consulting-Style PPT Generator'
description: '基于源文档生成 MBB 麦肯锡风格高密度咨询汇报 PPT，采用 SCR 叙事与证据溯源，输出可编辑 pptx。适用于高管汇报、项目评审、行业研究、项目复盘。'
description_zh: '基于源文档生成 MBB 麦肯锡风格高密度咨询汇报 PPT，采用 SCR 叙事与证据溯源，输出可编辑 pptx。适用于高管汇报、项目评审、行业研究、项目复盘。'
description_en: 'Generate MBB/McKinsey-style high-density consulting PPTs from source documents, using SCR narrative and evidence tracing, outputting editable pptx files. For executive briefings, project reviews, industry research, and project retrospectives.'
version: '1.0.0'
author: crazyykhllc-bit
agent_created: true
tags:
- PPT
- 咨询汇报
- 行业研究
- 项目复盘
---

# 咨询风PPT

## Overview

本技能将用户上传的源文档（Word / PDF / Excel / CSV 等）转化为 MBB（麦肯锡 / 波士顿 / 贝恩）风格的**高密度咨询汇报 PPT**。核心方法是 SCR 故事线（Situation 现状 → Complication 矛盾 → Resolution 结论/方案）与**证据溯源**——每一个上屏论点都必须能回溯到原始材料，杜绝 AI 凭空编造数据。产出为可编辑的 .pptx 文件，适合高管汇报、项目评审、行业研究、项目复盘。

## When to use

在以下场景触发本技能：
- 用户上传 Word/PDF/Excel/CSV 等文档，要求「做一份咨询风 / 麦肯锡风 PPT」「把这份报告做成汇报」「高管汇报材料」「项目复盘 PPT」。
- 用户明确要求 SCR 叙事、结论先行、证据溯源、高密度排版。
- 用户希望 PPT 可编辑（输出 .pptx，而非图片或只读 PDF）。

**不触发**：纯极简图片型 PPT、需要大量原创插画 / 配图的场景（本技能优先文字 + 图表 + 论证结构）。

## 核心原则

1. **结论先行（Action Title）**：每页顶部用一句话给出该页核心结论，正文只支撑这一个点。每页只传递 1 个核心观点。
2. **证据可溯源**：所有数据、事实、观点必须来自源文档。每条论点标注 `[来源: 文件名/页码/段落]`。禁绝虚构数字。
3. **三段式强制确认**：证据清单 → 故事线大纲 → 版式蓝图，三者全部经用户确认后，才生成最终 PPT。任一段未确认不得进入下一段。
4. **高密度**：在单位页面内最大化信息密度（多栏、矩阵、图表、小注脚），但通过留白与层级保持可读性。

## 执行流程

### 阶段 1 · 证据分析（Evidence Extraction）

1. 读取用户上传的源文档。Word/PDF 用读取工具提取正文与表格；Excel/CSV 提取结构化数据。
2. 提取**事实、数据、观点**三类素材，整理为【证据清单】。每条记录固定字段：
   - `编号`（E1, E2 ...）
   - `类型`（事实 / 数据 / 观点）
   - `内容`（原文要点，数据保留原始数值与单位）
   - `来源`（文件名 + 页码 / 工作表 + 段落，例如 `年报.pdf p.12`、`data.xlsx Sheet1`）
3. **禁止编造**：源文档没有的数据不得补全或估算，缺口在清单中显式标注「缺失」。
4. 输出证据清单，**等待用户确认**后再继续。

参考：`references/scr-framework.md`（含证据清单模板与溯源格式细则）。

### 阶段 2 · 构建 SCR 故事线（Storyline）

1. 基于已确认的证据，搭建完整 SCR 故事线：
   - **S（Situation 现状）**：行业 / 业务当前状态、规模、趋势。
   - **C（Complication 矛盾）**：现状中暴露的缺口、风险、未达预期之处。
   - **R（Resolution 结论 / 方案）**：应对矛盾的建议、结论、行动。
2. 输出**完整页面大纲**：每页含 `页序、Action Title（结论句）、支撑证据编号、拟用图表类型`。
3. 输出大纲后，**等待用户确认大纲**，不进入下一阶段。

### 阶段 3 · 视觉蓝图（Visual Blueprint）

1. 提供 **8 套商务配色方案**供用户选定（深蓝 / 黑金 / 勃艮第红 / 深灰 / 藏青 / 墨绿 / 紫灰 / 暖棕）。
2. 用户选定配色后，输出每一页的**布局蓝图**：`页面标题、核心结论句、图表位置与类型、文字分区（几栏、各栏内容）、页脚备注`。
3. 输出蓝图后，**等待用户确认蓝图**，不生成 PPT。

参考：`references/color-schemes.md`（8 套配色精确 HEX 与适用场景）、`references/self-check.md`（版式自检标准，用于蓝图阶段预判问题）。

### 阶段 4 · 生成 PPT 并自检（Generate & Self-check）

1. 蓝图确认后，使用 `python-pptx`（或 workbuddy-pptx 能力）逐页生成 **16:9** 可编辑 .pptx。
   - 每页版式：顶部 Action Title 文本框 + 左侧 / 主体论证区 + 右侧或底部图表区 + 页脚来源标注。
   - 图表优先用原生可编辑图表（柱状 / 条形 / 折线 / 矩阵），避免位图。
2. 生成后运行自检脚本 `scripts/check_pptx.py` 检测：
   - 文字溢出（文本框内容超出形状边界）
   - 元素重叠（形状包围盒相交）
   - 排版对齐（关键元素未对齐网格）
3. 依据自检报告**自动修正**问题（压缩字号、扩高文本框、重排元素、对齐基线），直至通过。
4. 交付最终 .pptx，并附一页「证据-页面」溯源索引（哪些证据落在哪页）。

自检标准详见 `references/self-check.md`；脚本用法见文件内 docstring。

## 约束规则（硬约束）

1. 所有论点必须能溯源原始材料，严禁 AI 虚构数据或「合理的估算」（除非用户明确授权并标注）。
2. 必须分段确认：证据清单 → 大纲 → 版式蓝图，全部确认后再生成最终 PPT。
3. 不生成以图片为主的极简 PPT；优先文字 + 图表 + 论证结构。
4. 产出必须为可编辑 .pptx（矢量图表 + 可编辑文本框），不得输出扁平化图片。

## Resources

### references/
- `scr-framework.md` — SCR 叙事方法论、证据清单模板、溯源标注格式。
- `color-schemes.md` — 8 套商务配色精确 HEX 与适用场景。
- `self-check.md` — 版式自检标准（溢出 / 重叠 / 对齐阈值与修正策略）。

### scripts/
- `check_pptx.py` — 生成后自检脚本：检测文字溢出、元素重叠、对齐偏差，输出可机读报告。
