---
name: typst-pdf
description: Generate clean Chinese/English academic and study-note PDFs via Typst with pre-built templates to cut AI output tokens by 70%-85% and eliminate CJK/math garbling. (基于 Typst 的省 Token 学术与笔记 PDF 编译工具包)
---

# Typst Token-Saving PDF Toolkit / Typst 极速省 Token PDF 生成工具包

## Core Principles (Save 70%–85% Output Tokens / 核心原则)

1. **Zero Styling Boilerplate (禁止手写样式样板)**: Never ask an AI agent to generate hundreds of lines of HTML/CSS or `python-docx` formatting code just to produce a clean PDF.
2. **Decouple Content from Layout (内容与排版解耦)**: The AI writes only pure content, math (`$ ... $`), and tables (`#table(...)`) to a minimal `.typ` file (0 lines of layout boilerplate). `scripts/compile_pdf.py` automatically strips UTF-8 BOM, wraps the chosen built-in template, compiles via Typst, and verifies output integrity with PyMuPDF.
   - **Academic Paper / Technical Report / Three-Line Tables (`--tpl academic`)**:
     ```bash
     python scripts/compile_pdf.py input.typ output.pdf --tpl academic --title "Report Title" --author "Author Name"
     ```
   - **A5 Mobile Study Notes / Cheat Sheet (`--tpl note_a5`)**:
     ```bash
     python scripts/compile_pdf.py input.typ output.pdf --tpl note_a5 --title "Study Notes"
     ```
   - **Custom Standalone `.typ` File (omit `--tpl`)**:
     ```bash
     python scripts/compile_pdf.py input.typ output.pdf
     ```
3. **Millisecond Compilation & Built-In Verification (毫秒级编译 + 自动校验)**: Compiles in ~100–200 ms and automatically inspects page count, file size, and extracted sample text to guarantee zero garbled glyphs.
4. **Cleanup Hygiene (清理临时文件)**: If only the final PDF is needed, delete temporary `.typ` files after verification passes.

## Helper Macros Provided by Built-In Templates

- In `--tpl academic`: `#callout("Key Takeaway")[...]` renders a highlighted callout box with zero boilerplate.
- In `--tpl note_a5`: `#tip[...]` renders an amber study-tip card.
