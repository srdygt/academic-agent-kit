#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cnread.py — One-pass Chinese/English Text, PDF, and DOCX reader with SHA-256 cache.

Usage:
    python cnread.py <file>                 # Read, cache, and print summary
    python cnread.py <file> --pages 1-5     # Extract specific 1-based page range
    python cnread.py <file> --force         # Ignore cache and re-extract
    python cnread.py <file> --json          # Output machine-readable JSON summary
    python cnread.py <file> --out out.md    # Write extracted markdown to a custom path

Key design points:
1) Forces UTF-8 stdout/stderr to eliminate Windows GBK mojibake retries.
2) Auto-sniffs text encodings (UTF-8 / GB18030 / UTF-16 / Big5).
3) Extracts PDFs in one pass via PyMuPDF; flags scanned PDFs (< 20 chars/page) immediately.
4) Caches results by SHA-256 content hash under ~/.cache/cnread/ (or $CNREAD_CACHE).
"""
import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from datetime import datetime
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def _cache_dir() -> Path:
    """Resolve cache directory: $CNREAD_CACHE > ~/.cache/cnread > system temp fallback."""
    if os.environ.get("CNREAD_CACHE"):
        return Path(os.environ["CNREAD_CACHE"]).expanduser()
    preferred = Path.home() / ".cache" / "cnread"
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        fallback = Path(tempfile.gettempdir()) / "cnread-cache"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


CACHE_DIR = _cache_dir()
TEXT_EXT = {".txt", ".md", ".markdown", ".csv", ".tsv", ".log", ".json", ".xml", ".html", ".htm"}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sniff_text(raw: bytes) -> tuple[str, str]:
    """Return (encoding, decoded_text). Prefers charset_normalizer with fallback table."""
    if raw.startswith(b"\xef\xbb\xbf"):
        return "utf-8-sig", raw.decode("utf-8-sig", "replace")
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return "utf-16", raw.decode("utf-16", "replace")
    try:
        from charset_normalizer import from_bytes

        best = from_bytes(raw).best()
        if best is not None and best.encoding:
            enc = best.encoding.lower()
            text = str(best)
            if enc in ("gb2312", "gbk", "gb18030"):
                enc = "gb18030"
                text = raw.decode("gb18030", "replace")
            return enc, text
    except Exception:
        pass
    for enc in ("utf-8", "gb18030", "big5", "utf-16"):
        try:
            return enc, raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return "utf-8", raw.decode("utf-8", "replace")


def parse_pages(spec: str | None, total: int) -> list[int]:
    """Return sorted 1-based page numbers within [1, total]."""
    if not spec:
        return list(range(1, total + 1))
    out: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            out.extend(range(max(1, int(a)), min(total, int(b)) + 1))
        elif part:
            n = int(part)
            if 1 <= n <= total:
                out.append(n)
    return sorted(set(out))


def read_text(path: Path) -> dict:
    raw = path.read_bytes()
    enc, text = sniff_text(raw)
    return {
        "kind": "text",
        "encoding": enc,
        "pages": 1,
        "chars": len(text),
        "body": text,
        "scanned": False,
    }


def read_pdf(path: Path, pages_spec: str | None) -> dict:
    try:
        import pymupdf as fitz
    except ImportError:
        import fitz  # legacy alias
    doc = fitz.open(path)
    total = doc.page_count
    picked = parse_pages(pages_spec, total)
    parts, chars = [], 0
    for i in picked:
        page = doc.load_page(i - 1)  # 1-based page index
        t = page.get_text("text")
        chars += len(t)
        parts.append(f"\n\n<!-- page {i} / {total} -->\n\n{t}")
    meta = {k: v for k, v in (doc.metadata or {}).items() if v}
    doc.close()
    n = max(1, len(picked))
    scanned = (chars / n) < 20
    return {
        "kind": "pdf",
        "encoding": "unicode",
        "pages": total,
        "picked": picked,
        "chars": chars,
        "body": "".join(parts),
        "scanned": scanned,
        "meta": meta,
        "chars_per_page": round(chars / n, 1),
    }


def read_docx(path: Path) -> dict:
    import docx

    d = docx.Document(str(path))
    parts = [p.text for p in d.paragraphs]
    for ti, table in enumerate(d.tables, 1):
        parts.append(f"\n\n<!-- table {ti} -->")
        for row in table.rows:
            parts.append(" | ".join(c.text.strip() for c in row.cells))
    body = "\n".join(parts)
    return {
        "kind": "docx",
        "encoding": "unicode",
        "pages": 1,
        "chars": len(body),
        "body": body,
        "scanned": False,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="One-pass Chinese/English text, PDF, and DOCX reader with cache")
    ap.add_argument("path", help="Input file path")
    ap.add_argument("--pages", default=None, help="1-based page range, e.g. 1-5 or 1,3,7")
    ap.add_argument("--force", action="store_true", help="Ignore existing cache")
    ap.add_argument("--json", action="store_true", help="Print JSON summary")
    ap.add_argument("--out", default=None, help="Custom markdown output path")
    args = ap.parse_args()

    path = Path(args.path).expanduser().resolve()
    if not path.exists():
        print(f"File not found: {path}", file=sys.stderr)
        return 2

    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    digest = sha256_file(path)
    key = digest[:12]
    page_tag = ""
    if args.pages:
        page_tag = ".p" + re.sub(r"[^0-9,\-]", "", args.pages)
    if args.out:
        out_path = Path(args.out).expanduser().resolve()
    else:
        out_path = CACHE_DIR / f"{path.stem}.{key}{page_tag}.md"

    cached = out_path.exists() and not args.force
    if cached:
        body = out_path.read_text(encoding="utf-8")
        parts = body.split("---\n", 2)
        preview = (parts[2] if len(parts) == 3 else body)[:600]
        summary = {"cache": "hit", "output": str(out_path), "source": str(path)}
    else:
        ext = path.suffix.lower()
        try:
            if ext == ".pdf":
                data = read_pdf(path, args.pages)
            elif ext == ".docx":
                data = read_docx(path)
            elif ext in TEXT_EXT or ext == "":
                data = read_text(path)
            else:
                print(f"Unsupported file type: {ext} (supported: pdf/docx/txt/md/csv/json)", file=sys.stderr)
                return 2
        except Exception as e:
            print(f"Read failed: {type(e).__name__}: {e}", file=sys.stderr)
            return 1

        fm = {
            "source": str(path),
            "sha256": digest,
            "size": path.stat().st_size,
            "mtime": datetime.fromtimestamp(path.stat().st_mtime).isoformat(timespec="seconds"),
            "kind": data["kind"],
            "encoding": data["encoding"],
            "pages": data["pages"],
            "chars": data["chars"],
            "scanned": data["scanned"],
            "extracted_at": datetime.now().isoformat(timespec="seconds"),
        }
        if data["kind"] == "pdf":
            fm["picked_pages"] = data["picked"]
            fm["chars_per_page"] = data["chars_per_page"]
            if data.get("meta"):
                fm["pdf_meta"] = data["meta"]
        front = "---\n" + "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fm.items()) + "\n---\n\n"
        out_path.write_text(front + data["body"], encoding="utf-8")
        summary = {"cache": "miss", **fm, "output": str(out_path)}
        preview = data["body"][:600]

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print(f"[{summary.get('cache', 'hit')}] {path.name}")
        for k in ("kind", "encoding", "pages", "chars", "scanned", "chars_per_page"):
            if k in summary:
                print(f"  {k}: {summary[k]}")
        print(f"  output: {out_path}")
        if summary.get("scanned"):
            print("  Warning: too few characters per page (likely scanned PDF); run OCR instead of retrying PDF libraries.")
        print("\n--- Preview ---")
        print(preview)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
