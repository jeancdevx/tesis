#!/usr/bin/env python3
"""
Buscador y lector exacto de páginas para:
Hernández-Sampieri, R., & Mendoza Torres, C. P. (2018).
Metodología de la investigación: Las rutas cuantitativa, cualitativa y mixta.
McGraw-Hill Interamericana Editores. ISBN 978-1-4562-6096-5.

Usa `pdftotext` vía subprocess (sin dependencias externas de Python ni archivos temporales).
Relación exacta verificada entre numeración del libro y PDF:
    pagina_pdf = pagina_libro + 39   (para pagina_libro en 1..714)
    pagina_libro = pagina_pdf - 39   (para pagina_pdf en 40..753)
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

BOOK_TO_PDF_OFFSET = 39
FIRST_BOOK_PDF_PAGE = 40
TOTAL_PDF_PAGES_DEFAULT = 753


def default_pdf_path() -> Path:
    """Resuelve la ruta del PDF fuente relativa a la raíz del repositorio."""
    # scripts/ -> metodologia-sampieri-2018/ -> skills/ -> .agents/ -> <repo_root>
    script_dir = Path(__file__).resolve().parent
    repo_root = script_dir.parents[3]
    candidate = repo_root / "docs" / "sources" / "METODOLOGIA-DE-LA-INVESTIGACION-Sampieri-Mendoza-2018.pdf"
    if candidate.exists():
        return candidate
    cwd_candidate = Path.cwd() / "docs" / "sources" / "METODOLOGIA-DE-LA-INVESTIGACION-Sampieri-Mendoza-2018.pdf"
    return cwd_candidate


def normalize_text(text: str, accent_sensitive: bool = False) -> str:
    """Normaliza texto para búsqueda (insensible a mayúsculas y, por defecto, a acentos)."""
    lowered = text.lower()
    if accent_sensitive:
        return lowered
    decomposed = unicodedata.normalize("NFD", lowered)
    return "".join(ch for ch in decomposed if unicodedata.category(ch) != "Mn")


def format_page_label(pdf_page: int) -> str:
    """Devuelve etiqueta dual [Libro p. X | PDF p. Y] o [Preliminares | PDF p. Y]."""
    if pdf_page >= FIRST_BOOK_PDF_PAGE:
        book_page = pdf_page - BOOK_TO_PDF_OFFSET
        return f"Libro p. {book_page} | PDF p. {pdf_page}"
    return f"Preliminares | PDF p. {pdf_page}"


def to_pdf_page(page_num: int, mode: str) -> int:
    """Convierte número de página según el modo ('libro' o 'pdf') a página PDF (base 1)."""
    if mode == "pdf":
        return page_num
    return page_num + BOOK_TO_PDF_OFFSET


def run_pdftotext(pdf_path: Path, first_pdf_page: int | None = None, last_pdf_page: int | None = None) -> str:
    """Invoca pdftotext hacia stdout y retorna el texto UTF-8."""
    if not shutil.which("pdftotext"):
        print("Error: no se encontró el binario 'pdftotext' en el PATH.", file=sys.stderr)
        sys.exit(2)
    if not pdf_path.exists():
        print(f"Error: no se encontró el archivo PDF en: {pdf_path}", file=sys.stderr)
        sys.exit(2)

    cmd = ["pdftotext"]
    if first_pdf_page is not None:
        cmd.extend(["-f", str(first_pdf_page)])
    if last_pdf_page is not None:
        cmd.extend(["-l", str(last_pdf_page)])
    cmd.extend([str(pdf_path), "-"])

    proc = subprocess.run(cmd, capture_output=True, check=False)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        print(f"Error al ejecutar pdftotext (código {proc.returncode}): {err}", file=sys.stderr)
        sys.exit(proc.returncode)

    return proc.stdout.decode("utf-8", errors="replace")


def read_pages(pdf_path: Path, start: int, end: int, mode: str) -> None:
    """Extrae e imprime un rango de páginas (inclusive)."""
    if start > end:
        print(f"Error: inicio ({start}) no puede ser mayor que fin ({end}).", file=sys.stderr)
        sys.exit(1)

    pdf_start = to_pdf_page(start, mode)
    pdf_end = to_pdf_page(end, mode)
    if pdf_start < 1:
        print(f"Error: página PDF resultante inválida ({pdf_start}).", file=sys.stderr)
        sys.exit(1)

    raw = run_pdftotext(pdf_path, first_pdf_page=pdf_start, last_pdf_page=pdf_end)
    segments = raw.split("\x0c")
    # pdftotext agrega un \x0c final tras la última página extraída
    if segments and segments[-1] == "":
        segments = segments[:-1]

    if not segments:
        print(f"No se obtuvo texto para el rango solicitado ({mode}: {start}–{end}).", file=sys.stderr)
        sys.exit(1)

    for offset, page_text in enumerate(segments):
        pdf_p = pdf_start + offset
        print(f"==================== [{format_page_label(pdf_p)}] ====================")
        cleaned = page_text.strip()
        print(cleaned if cleaned else "(Página sin texto extraíble)")
        print()


def search_term(
    pdf_path: Path,
    query: str,
    context_lines: int,
    max_results: int,
    accent_sensitive: bool,
    use_regex: bool,
) -> None:
    """Busca un término o patrón en todo el libro mostrando contexto y páginas exactas."""
    raw = run_pdftotext(pdf_path)
    pages = raw.split("\x0c")
    if pages and pages[-1] == "":
        pages = pages[:-1]

    norm_query = query if use_regex else normalize_text(query, accent_sensitive=accent_sensitive)
    pattern = re.compile(query, re.IGNORECASE) if use_regex else None

    total_hits = 0
    pages_with_hits: list[int] = []

    for pdf_p, page_text in enumerate(pages, start=1):
        lines = [line.rstrip() for line in page_text.splitlines()]
        matched_indices: list[int] = []

        for idx, line in enumerate(lines):
            if not line.strip():
                continue
            if use_regex:
                assert pattern is not None
                if pattern.search(line):
                    matched_indices.append(idx)
            else:
                if norm_query in normalize_text(line, accent_sensitive=accent_sensitive):
                    matched_indices.append(idx)

        if not matched_indices:
            continue

        pages_with_hits.append(pdf_p)
        # Fusionar ventanas de contexto superpuestas dentro de la misma página
        windows: list[tuple[int, int]] = []
        for idx in matched_indices:
            lo = max(0, idx - context_lines)
            hi = min(len(lines) - 1, idx + context_lines)
            if windows and lo <= windows[-1][1] + 1:
                windows[-1] = (windows[-1][0], max(windows[-1][1], hi))
            else:
                windows.append((lo, hi))

        for lo, hi in windows:
            total_hits += 1
            if total_hits <= max_results:
                print(f"--- [{format_page_label(pdf_p)}] ---")
                for li in range(lo, hi + 1):
                    marker = ">>" if li in matched_indices else "  "
                    print(f"{marker} {lines[li]}")
                print()

    if total_hits == 0:
        print(f"Sin coincidencias para: {query!r}")
        return

    shown = min(total_hits, max_results)
    book_pages_summary = [
        f"p.{p - BOOK_TO_PDF_OFFSET}" if p >= FIRST_BOOK_PDF_PAGE else f"PDF {p}"
        for p in pages_with_hits[:20]
    ]
    extra = " ..." if len(pages_with_hits) > 20 else ""
    print(
        f"Resumen: {total_hits} bloque(s) de coincidencia en {len(pages_with_hits)} página(s) "
        f"(mostrando {shown}). Páginas: {', '.join(book_pages_summary)}{extra}"
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Busca términos o lee páginas exactas de Hernández-Sampieri & Mendoza (2018) "
            "reportando tanto la página del libro como la página del PDF."
        )
    )
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument(
        "--buscar",
        metavar="TERMINO",
        help="Término o frase a buscar en todo el libro (insensible a mayúsculas y acentos por defecto).",
    )
    action.add_argument(
        "--pagina",
        type=int,
        metavar="N",
        help="Leer una página exacta (según --modo-pagina; por defecto numeración del libro).",
    )
    action.add_argument(
        "--rango",
        nargs=2,
        type=int,
        metavar=("INICIO", "FIN"),
        help="Leer un rango inclusivo de páginas (según --modo-pagina; por defecto numeración del libro).",
    )

    parser.add_argument(
        "--modo-pagina",
        choices=("libro", "pdf"),
        default="libro",
        help="Sistema de numeración para --pagina y --rango: 'libro' (default, offset +39) o 'pdf'.",
    )
    parser.add_argument(
        "--contexto",
        type=int,
        default=2,
        metavar="N",
        help="Líneas de contexto antes y después de cada coincidencia en --buscar (default: 2).",
    )
    parser.add_argument(
        "--max-resultados",
        type=int,
        default=25,
        metavar="M",
        help="Máximo de bloques de coincidencia a imprimir en --buscar (default: 25).",
    )
    parser.add_argument(
        "--sensible-acentos",
        action="store_true",
        help="Distinguir tildes/acentos al usar --buscar.",
    )
    parser.add_argument(
        "--regex",
        action="store_true",
        help="Interpretar --buscar como expresión regular (insensible a mayúsculas).",
    )
    parser.add_argument(
        "--pdf",
        type=Path,
        default=None,
        help="Ruta personalizada al PDF fuente (por defecto resuelve docs/sources/METODOLOGIA-DE-LA-INVESTIGACION-Sampieri-Mendoza-2018.pdf).",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    pdf_path = args.pdf if args.pdf is not None else default_pdf_path()

    if args.buscar is not None:
        search_term(
            pdf_path=pdf_path,
            query=args.buscar,
            context_lines=max(0, args.contexto),
            max_results=max(1, args.max_resultados),
            accent_sensitive=args.sensible_acentos,
            use_regex=args.regex,
        )
    elif args.pagina is not None:
        read_pages(pdf_path=pdf_path, start=args.pagina, end=args.pagina, mode=args.modo_pagina)
    elif args.rango is not None:
        read_pages(pdf_path=pdf_path, start=args.rango[0], end=args.rango[1], mode=args.modo_pagina)


if __name__ == "__main__":
    main()
