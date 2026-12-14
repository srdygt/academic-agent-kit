# Academic Agent Kit · 中文科研 AI Agent 规范与省 Token 工具包

[English](README.md) | [简体中文](README_zh.md)

**一套从真实论文撰写、多轮严苛审稿与仿真实验踩坑中沉淀下来的 AI Agent 规范与省 Token 工程工具包。**

采用标准 `SKILL.md + scripts` 目录结构，可直接挂载到 Claude Code、Cursor、DeepSeek Harness、Codex、OpenMausBot 等主流支持 Skill 规范的 AI Agent 中使用。

---

## 为什么做这套工具包？

在用 AI 辅助做严肃科研与写论文时，最容易踩 4 个真实大坑：

1. **AI 顺从放水与统计空心化**：样本种子太少照样夸“结果很好”、为凑好看曲线暗调噪声参数、控制算法里偷偷泄漏上帝视角真值、把 `p >= 0.05` 的不显著结果藏进脚注。
2. **一眼识破的“AI 味论文”**：生造华丽术语、正文堆满“本结论并不意味着……”的防御性废话、一句话一段碎片化行文、图注看不懂、编造参考文献。
3. **PDF 排版狂烧 Token 且公式乱码**：让 AI 手写几百行 HTML/CSS 或 `python-docx` 样式代码极费额度，且中文字体与数学公式极易错位或乱码。
4. **Windows 中文乱码与重复抽 PDF**：PowerShell 默认 GBK/ANSI 导致中文文件乱码反复重试，同一篇长 PDF 每次对话被重新抽取。

本仓库把 **硬约束规范（`SKILL.md`）** 与 **可直接运行的本地脚本（`scripts/`）** 打包在一起，一次性打通「读文献 → 做审稿审计 → 按规范写作 → 毫秒级省 Token 出 PDF」全链路。

---

## 包含的 4 个核心技能

| 技能目录 | 类型 | 解决的核心痛点 |
| :--- | :--- | :--- |
| [`academic-paper-writing-rules`](skills/academic-paper-writing-rules/SKILL.md) | 论文输出规范 | **14 条学术写作硬规定 + 交稿前 5 项强制自查表**：杜绝自造术语、过度防御性写作、碎段、图注不独立、引文幻觉与章节逻辑割裂。 |
| [`rigorous-research-auditor`](skills/rigorous-research-auditor/SKILL.md) | 黑脸审稿审计 | 强制 AI 站在顶刊审稿人 + 一线工程师视角审视实验与草稿：严查上帝视角泄漏、基线公平性、小样本统计功效、尾部事件支撑与反挑拣诚实度。 |
| [`typst-pdf`](skills/typst-pdf/SKILL.md) | 省 Token PDF 编译 | 基于 [Typst](https://typst.app/) 实现内容与样式彻底解耦：AI 只需写纯正文/公式/三线表（0 行样式代码），**省 70%–85% 输出 Token**，~130 ms 编译且原生支持中文与数学公式。 |
| [`cn-text-pdf`](skills/cn-text-pdf/SKILL.md) | 中文文档/PDF 读取 | 自动识别 UTF-8 / GB18030 / UTF-16 / Big5 编码、PyMuPDF 一次抽取 PDF/DOCX 并按 SHA-256 哈希缓存（二次读取直接命中），扫描版直接识别提示走 OCR。 |

---

## 快速上手

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 体验省 Token Typst PDF 编译

```bash
python skills/typst-pdf/scripts/compile_pdf.py \
  skills/typst-pdf/examples/demo.typ \
  demo.pdf \
  --tpl academic \
  --title "省 Token 学术报告示例" \
  --author "作者名"
```

内置两套零样板模板：
- `--tpl academic`：A4 学术报告 / 论文排版（自动三线表、编号标题、`#callout` 重点框、中文与数学公式原生无乱码）。
- `--tpl note_a5`：A5 手机大字精读 / 复习笔记排版（支持 `#tip` 提示框）。

### 3. 体验中文防乱码 + 缓存读取脚本

```bash
python skills/cn-text-pdf/scripts/cnread.py README_zh.md
python skills/cn-text-pdf/scripts/cnread.py your_paper.pdf --pages 1-5 --json
```

### 4. 挂载到你的 AI Agent

直接将 `skills/` 下需要的技能目录复制到对应 Agent 的技能文件夹即可（如 `.claude/skills/`、`~/.deepseek/skills/`、`.cursor/skills/` 等）：

```text
skills/
├─ academic-paper-writing-rules/SKILL.md
├─ rigorous-research-auditor/SKILL.md
├─ typst-pdf/{SKILL.md, scripts/, templates/, examples/}
└─ cn-text-pdf/{SKILL.md, scripts/}
```

---

## 设计理念

- **规范与代码并重**：规则文件管住方法论和行文红线，确定性脚本消灭编码乱码和样式 Token 浪费。
- **反黑箱科研**：强制主张与证据对齐、阴性结果正面披露、每一步数值可追溯。

## 开源协议

[MIT](LICENSE)
