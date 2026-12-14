#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unified Token-Saving Typst -> PDF Compiler

Usage:
  1) Compile with built-in template (zero styling boilerplate needed in input.typ):
     python compile_pdf.py input.typ output.pdf --tpl academic --title "Title" --author "Author"
     python compile_pdf.py input.typ output.pdf --tpl note_a5 --title "Study Notes"
  2) Compile a standalone .typ file directly:
     python compile_pdf.py input.typ output.pdf
"""
import argparse
import os
import sys
import time
import typst
import pymupdf

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

TEMPLATES_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "templates")


def _escape_typst_str(val: str) -> str:
    return val.replace("\\", "\\\\").replace('"', '\\"')


def compile_typst(
    src_path: str,
    out_path: str,
    tpl: str = "",
    title: str = "",
    subtitle: str = "",
    author: str = "",
) -> None:
    t0 = time.perf_counter()
    src_abs = os.path.abspath(src_path)
    out_abs = os.path.abspath(out_path)
    os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)

    # utf-8-sig automatically strips any UTF-8 BOM introduced by Windows editors
    with open(src_abs, "r", encoding="utf-8-sig") as f:
        body = f.read()

    if tpl:
        tpl_file = os.path.join(TEMPLATES_DIR, f"{tpl}.typ")
        if not os.path.exists(tpl_file):
            raise FileNotFoundError(f"Template not found: {tpl_file}")
        with open(tpl_file, "r", encoding="utf-8") as tf:
            tpl_code = tf.read()
        fn_name = "academic" if tpl == "academic" else "note_a5"
        args = []
        if title:
            args.append(f'title: "{_escape_typst_str(title)}"')
        if subtitle:
            args.append(f'subtitle: "{_escape_typst_str(subtitle)}"')
        if author and fn_name == "academic":
            args.append(f'author: "{_escape_typst_str(author)}"')
        header = f"{tpl_code}\n#show: {fn_name}.with({', '.join(args)})\n\n"
        full_code = (header + body).encode("utf-8")
        pdf_bytes = typst.compile(full_code, root=os.path.dirname(src_abs) or ".")
        with open(out_abs, "wb") as out_f:
            out_f.write(pdf_bytes)
    else:
        typst.compile(src_abs, output=out_abs)

    dt_ms = (time.perf_counter() - t0) * 1000
    doc = pymupdf.open(out_abs)
    pages = len(doc)
    sample = doc[0].get_text("text").strip().replace("\n", " ")[:120] if pages else ""
    doc.close()
    size_kb = os.path.getsize(out_abs) / 1024
    print(f"OK | {out_abs} | {pages} pages | {size_kb:.1f} KB | {dt_ms:.0f} ms")
    print(f"SAMPLE: {sample}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Token-saving Typst -> PDF compiler with PyMuPDF verification")
    p.add_argument("input", help="Input .typ file")
    p.add_argument("output", help="Output .pdf file")
    p.add_argument("--tpl", default="", choices=["", "academic", "note_a5"], help="Built-in template")
    p.add_argument("--title", default="", help="Document title")
    p.add_argument("--subtitle", default="", help="Document subtitle")
    p.add_argument("--author", default="", help="Author name (academic template)")
    a = p.parse_args()
    compile_typst(a.input, a.output, a.tpl, a.title, a.subtitle, a.author)
