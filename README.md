# Academic Agent Kit

[English](README.md) | [简体中文](README_zh.md)

**A battle-tested AI Agent skills & token-saving engineering toolkit for rigorous academic research and Chinese/English paper production.**

Compatible with standard `SKILL.md`-based AI coding agents (Claude Code, Cursor, DeepSeek Harness, Codex, OpenMausBot, etc.).

---

## Why This Toolkit?

Using LLMs in real academic workflows repeatedly fails on four concrete failure modes:

1. **Sycophancy & Statistical Hollowness**: Agents agree that tiny simulation samples are "good enough", fabricate favorable noise parameters, leak ground-truth states into controllers, or bury non-significant results (`p >= 0.05`).
2. **Typical "AI Paper" Writing Flaws**: Invented jargon, defensive disclaimers, fragmented one-sentence paragraphs, self-unreadable figure captions, and hallucinated references.
3. **Token-Burning & Garbled PDF Generation**: Asking an agent to write 300 lines of HTML/CSS or `python-docx` styling boilerplate wastes thousands of output tokens and often breaks CJK fonts or LaTeX math symbols.
4. **Windows Encoding & Repeated PDF Parsing**: PowerShell's default GBK/ANSI decoding mangles Chinese files, and agents waste time re-extracting the same large PDFs from scratch.

This repository packages **both enforceable behavioral rules (`SKILL.md`) and runnable local utilities (`scripts/`)** to solve all four problems end-to-end.

---

## Included Skills & Tools

| Skill | Type | What It Solves |
| :--- | :--- | :--- |
| [`academic-paper-writing-rules`](skills/academic-paper-writing-rules/SKILL.md) | Writing Spec | 14 hard writing & reviewer-readability rules + 5-item pre-submission checklist (eliminates AI jargon, defensive phrasing, broken logic chains, and unverified citations). |
| [`rigorous-research-auditor`](skills/rigorous-research-auditor/SKILL.md) | Adversarial Audit | Forces the agent to act as a tough journal reviewer and field engineer: checks God's-eye leakage, baseline fairness, statistical power / sample-size gates, and anti-cherry-picking honesty. |
| [`typst-pdf`](skills/typst-pdf/SKILL.md) | Token-Saving PDF Compiler | Decouples content from layout via [Typst](https://typst.app/). Agents write pure text/math/tables (0 lines of CSS/styling), cutting output tokens by **70%–85%** with ~130 ms compilation and zero CJK/math garbling. |
| [`cn-text-pdf`](skills/cn-text-pdf/SKILL.md) | Document Ingestion CLI | Auto-detects UTF-8 / GB18030 / UTF-16 / Big5 on Windows, extracts PDF/DOCX cleanly in one pass with SHA-256 content caching, and flags scanned PDFs immediately. |

---

## Quick Start

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Test the Token-Saving Typst PDF Compiler

```bash
python skills/typst-pdf/scripts/compile_pdf.py \
  skills/typst-pdf/examples/demo.typ \
  demo.pdf \
  --tpl academic \
  --title "Minimal Token-Saving Academic Report" \
  --author "Author Name"
```

Available built-in templates:
- `--tpl academic`: A4 academic paper / technical report layout with three-line tables (`#table`), theorem/callout blocks (`#callout`), and CJK + math support.
- `--tpl note_a5`: A5 mobile-friendly study note / cheat-sheet layout.

### 3. Test the Cached Chinese / PDF Reader

```bash
python skills/cn-text-pdf/scripts/cnread.py README_zh.md
python skills/cn-text-pdf/scripts/cnread.py your_paper.pdf --pages 1-5 --json
```

### 4. Mount Skills into Your AI Agent

Copy any folder under `skills/` into your agent's skills directory (e.g., `.claude/skills/`, `~/.deepseek/skills/`, `.cursor/skills/`, or your custom `AGENTS.md` / `SKILL.md` loader):

```text
skills/
├─ academic-paper-writing-rules/SKILL.md
├─ rigorous-research-auditor/SKILL.md
├─ typst-pdf/{SKILL.md, scripts/, templates/, examples/}
└─ cn-text-pdf/{SKILL.md, scripts/}
```

---

## Design Philosophy

- **Rules + Code, Not Prompts Alone**: Behavioral constraints catch methodological flaws; deterministic local scripts eliminate encoding errors and styling token waste.
- **No Black-Box Research**: Designed to enforce human comprehension, exact numerical traceability, and honest disclosure of negative or non-significant results.

## License

[MIT](LICENSE)
