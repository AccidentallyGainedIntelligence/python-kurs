#!/usr/bin/env python3
"""Erzeugt aus allen kommentierten Kursdateien (01_.. bis 13_..) eine saubere
Slim-Kompaktversion im Spiegel-Ordner Slim/ — 100 % identischer Code und Doctests,
aber ohne lange Kommentarbloecke, Skizzen oder Glossare.
"""

from __future__ import annotations

import ast
import io
from pathlib import Path
import re
import tokenize

ROOT = Path(__file__).resolve().parent.parent
SLIM_ROOT = ROOT / "Slim"


def extract_slim_docstring(src: str, fallback_title: str) -> str | None:
    """Extrahiert genau 1 knappe Titelzeile plus eventuelle >>> Doctests aus dem Modul-Docstring."""
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return None
    doc = ast.get_docstring(tree, clean=True)
    if not doc:
        return f'"""{fallback_title} (Slim)."""'

    lines = [ln.rstrip() for ln in doc.splitlines()]
    # Erste sinnvolle Titelzeile finden (keine reinen Trennlinien wie ═══)
    title = fallback_title
    for ln in lines:
        s = ln.strip()
        if s and not set(s) <= set("═─-=#*· "):
            title = s.replace('"""', "'''")
            break

    # Eventuelle Doctest-Bloecke (>>> ... + erwartete Ausgaben) behalten
    dt_lines: list[str] = []
    in_dt = False
    for ln in lines:
        s = ln.strip()
        if s.startswith(">>>"):
            in_dt = True
            dt_lines.append(ln)
        elif in_dt:
            if s == "" or s.startswith(("═", "─")):
                in_dt = False
            else:
                dt_lines.append(ln)

    if dt_lines:
        body = "\n".join([f"{title} (Slim)", "", *dt_lines])
        prefix = "r" if "\\" in body else ""
        return f'{prefix}"""{body}\n"""'
    return f'"""{title} (Slim)."""'


def strip_comments_safely(src: str, fallback_title: str) -> str:
    """Entfernt alle # Kommentare und ersetzt den langen Modul-Docstring durch die Slim-Fassung."""
    tree = ast.parse(src)
    mod_doc_span: tuple[int, int] | None = None
    if (
        tree.body
        and isinstance(tree.body[0], ast.Expr)
        and isinstance(tree.body[0].value, ast.Constant)
        and isinstance(tree.body[0].value.value, str)
    ):
        node = tree.body[0]
        mod_doc_span = (node.lineno, node.end_lineno or node.lineno)

    slim_doc = extract_slim_docstring(src, fallback_title)

    # Alle Kommentar-Tokens ueber Pythons echten Tokenizer sicher identifizieren
    comment_spans: dict[int, int] = {}
    for tok in tokenize.generate_tokens(io.StringIO(src).readline):
        if tok.type == tokenize.COMMENT:
            ln = tok.start[0]
            col = tok.start[1]
            if ln not in comment_spans or col < comment_spans[ln]:
                comment_spans[ln] = col

    out_lines: list[str] = []
    if slim_doc:
        out_lines.append(slim_doc)
        out_lines.append("")

    raw_lines = src.splitlines()
    for idx, line in enumerate(raw_lines, start=1):
        # Alten Modul-Docstring ueberspringen (wurde oben durch slim_doc ersetzt)
        if mod_doc_span and mod_doc_span[0] <= idx <= mod_doc_span[1]:
            continue
        if idx in comment_spans:
            line = line[:comment_spans[idx]].rstrip()
            # Wenn die ganze Zeile nur ein Kommentar war, ueberspringen
            if not line.strip():
                continue
        out_lines.append(line.rstrip())

    # Mehrfache Leerzeilen auf hoechstens 2 (Top-Level) bzw. 1 (innerhalb) glaetten
    cleaned: list[str] = []
    blank_run = 0
    for ln in out_lines:
        if not ln.strip():
            blank_run += 1
            if blank_run <= 2:
                cleaned.append("")
        else:
            blank_run = 0
            cleaned.append(ln)

    result = "\n".join(cleaned).strip() + "\n"
    # Syntax-Selbstpruefung
    ast.parse(result)
    return result


def main() -> None:
    chapter_dirs = sorted(
        p for p in ROOT.iterdir()
        if p.is_dir() and re.match(r"^\d{2}_", p.name)
    )
    count = 0
    for ch in chapter_dirs:
        for py_file in sorted(ch.rglob("*.py")):
            if "__pycache__" in py_file.parts:
                continue
            rel = py_file.relative_to(ROOT)
            dst = SLIM_ROOT / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            src = py_file.read_text(encoding="utf-8")
            slim = strip_comments_safely(src, py_file.stem.replace("_", " "))
            dst.write_text(slim, encoding="utf-8")
            count += 1
    print(f"SLIM_GENERATED: {count} files in {SLIM_ROOT}")


if __name__ == "__main__":
    main()
