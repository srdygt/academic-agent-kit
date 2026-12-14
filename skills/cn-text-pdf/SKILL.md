---
name: cn-text-pdf
description: Read and cache Chinese/English txt, md, csv, docx, and pdf files cleanly on Windows/macOS/Linux with automatic UTF-8/GB18030 detection and SHA-256 caching to prevent garbled text and redundant PDF parsing. (中英文文本与 PDF 防乱码一次性读取与缓存工具)
---

# Chinese Text & PDF Cached Reader / 中文文本与 PDF 防乱码缓存读取器

## When to Use / 适用场景

- Reading Chinese `.txt`, `.md`, `.csv`, `.json`, `.docx`, or `.pdf` files on Windows (where PowerShell defaults to GBK/ANSI).
- Fixing garbled output (`锟斤拷`, ``, replacement boxes).
- Preventing AI agents from repeatedly re-extracting the same large PDF across turns.

## Hard Rules / 使用铁律

1. **Always enforce UTF-8 in Windows shells**:
   ```powershell
   $env:PYTHONUTF8='1'; $env:PYTHONIOENCODING='utf-8'
   [Console]::OutputEncoding=[System.Text.Encoding]::UTF8
   ```
2. **Never use `Get-Content` directly on unknown-encoding Chinese text in PowerShell 5.1**.
3. **Extract once and hit cache thereafter**:
   ```bash
   python scripts/cnread.py "path/to/file.pdf"                # Auto-detect encoding + extract + cache
   python scripts/cnread.py "path/to/file.pdf" --pages 1-5    # Extract specific 1-based page range
   python scripts/cnread.py "path/to/file.pdf" --json         # Machine-readable metadata summary
   python scripts/cnread.py "path/to/file.txt" --force        # Bypass cache and re-extract
   ```
   - **Text**: Auto-sniffs `utf-8-sig` / `utf-8` / `gb18030` / `utf-16` / `big5` via `charset-normalizer`.
   - **PDF**: Extracts via PyMuPDF (`pymupdf`); if average `< 20 chars/page`, flags the file as a scanned PDF and instructs OCR rather than looping through other PDF libraries.
   - **DOCX**: Extracts paragraphs and tables cleanly via `python-docx`.
   - **Cache**: Writes SHA-256 keyed markdown with YAML frontmatter to `~/.cache/cnread/` (configurable via `CNREAD_CACHE`).
4. **Writing Chinese output files**: Always write UTF-8 without BOM (use `utf-8-sig` only for CSV files opened directly in Excel).
