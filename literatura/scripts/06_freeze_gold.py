#!/usr/bin/env python3
"""
Paso 6 del pipeline Medallón (silver -> gold):
Congela el corpus definitivo de literatura blanca en literatura/gold/:
  - Copia únicamente los PDFs aprobados (FREEZE_GOLD) a gold/pdfs/<doc_category>/<filename_stem>.pdf
  - Calcula hashes SHA-256 y genera gold/corpus-congelado.csv
  - Genera gold/descartados-gold.csv (rechazos a texto completo + PDFs no obtenibles automáticamente)
  - Genera las fichas bibliográficas individuales en gold/fichas-bibliograficas/<filename_stem>.md
  - Genera gold/matriz-estado-del-arte.md y gold/referencias.bib (1:1 con corpus-congelado.csv)
  - Archiva gold/decisiones-gold.json para trazabilidad y reproducibilidad completa
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import shutil
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SILVER_CSV = ROOT / "silver" / "registros-silver.csv"
BRONZE_CSV = ROOT / "bronze" / "registros-bronze.csv"
MANIFEST_CSV = ROOT / "silver" / "_pdfs_staging" / "download_manifest.csv"
BATCH_DIR = ROOT / "silver" / "_gold_batches"
GOLD_DIR = ROOT / "gold"
FROZEN_DATE = "2026-12-09"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def split_authors(authors_raw: str) -> list[str]:
    if not authors_raw:
        return []
    parts = [p.strip() for p in re.split(r"\s*;\s*|\s*\|\s*", authors_raw) if p.strip()]
    return parts


def format_one_author_apa(name: str) -> str:
    """Formatea un nombre de autor a 'Apellido, I. I.' respetando autores corporativos."""
    name = " ".join(name.replace("\n", " ").split()).strip()
    if not name:
        return ""
    if "collaboration" in name.lower() or "consortium" in name.lower() or "team" in name.lower():
        return name
    if "," in name:
        surname, given = [x.strip() for x in name.split(",", 1)]
        initials = []
        for tok in re.split(r"[\s\-]+", given):
            tok = tok.strip(".")
            if tok:
                initials.append(f"{tok[0].upper()}.")
        return f"{surname}, {' '.join(initials)}" if initials else surname
    tokens = name.split()
    if len(tokens) == 1:
        return tokens[0]
    # Detectar partículas de apellido frecuentes
    particles = {"de", "del", "la", "las", "van", "von", "da", "dos", "do", "el", "di"}
    surname_tokens = [tokens[-1]]
    idx = len(tokens) - 2
    while idx > 0 and tokens[idx].lower() in particles:
        surname_tokens.insert(0, tokens[idx])
        idx -= 1
    given_tokens = tokens[: idx + 1]
    initials = []
    for tok in given_tokens:
        for sub in tok.split("-"):
            sub = sub.strip(".")
            if sub:
                initials.append(f"{sub[0].upper()}.")
    surname = " ".join(surname_tokens)
    return f"{surname}, {' '.join(initials)}" if initials else surname


def format_apa7_authors(authors_raw: str) -> str:
    """Regla APA 7 en español: hasta 20 autores con 'y'; 21+ autores = primeros 19, ... y último sin 'y'."""
    authors = [format_one_author_apa(a) for a in split_authors(authors_raw)]
    authors = [a for a in authors if a]
    if not authors:
        return "Autor desconocido"
    if len(authors) == 1:
        return authors[0]
    if len(authors) <= 20:
        return ", ".join(authors[:-1]) + " y " + authors[-1]
    return ", ".join(authors[:19]) + ", ... " + authors[-1]


def format_apa7_reference(r: dict) -> str:
    authors_apa = format_apa7_authors(r["authors"])
    year = r["year"] or "s. f."
    title = r["title"].rstrip(".")
    venue = r["venue"].rstrip(".")
    doi = (r["doi"] or "").strip()
    doi_part = f" https://doi.org/{doi}" if doi else ""
    return f"{authors_apa} ({year}). {title}. *{venue}*.{doi_part}"


def bibtex_escape(s: str) -> str:
    return (s or "").replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}").replace("&", "\\&")


def format_bibtex_authors(authors_raw: str) -> str:
    parts = split_authors(authors_raw)
    if not parts:
        return "Unknown"
    return " and ".join(parts)


def md_cell(s: str, max_len: int = 240) -> str:
    clean = " ".join((s or "").replace("|", "/").replace("\n", " ").split())
    if len(clean) > max_len:
        clean = clean[: max_len - 1].rstrip() + "…"
    return clean


def main() -> None:
    silver_rows = list(csv.DictReader(open(SILVER_CSV, encoding="utf-8")))
    silver_by_id = {r["record_id"]: r for r in silver_rows}
    bronze_by_id = {r["record_id"]: r for r in csv.DictReader(open(BRONZE_CSV, encoding="utf-8"))}
    manifest_by_id = {r["record_id"]: r for r in csv.DictReader(open(MANIFEST_CSV, encoding="utf-8"))}

    # Cargar y consolidar decisiones de los 4 lotes
    decisions_list = []
    for p in sorted(BATCH_DIR.glob("gold_decisions_batch_*.json")):
        decisions_list.extend(json.loads(p.read_text(encoding="utf-8")))

    (GOLD_DIR / "decisiones-gold.json").write_text(
        json.dumps(decisions_list, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    decisions_by_id: dict[str, dict] = {}
    for item in decisions_list:
        rid = item["record_id"]
        assert rid not in decisions_by_id, f"Duplicate record_id in gold batches: {rid}"
        decisions_by_id[rid] = item

    # Validar cobertura 100% de Silver (descargados + fallidos)
    ok_ids = {rid for rid, m in manifest_by_id.items() if m["status"].startswith("OK")}
    fail_ids = {rid for rid, m in manifest_by_id.items() if m["status"] == "FAILED"}
    assert set(decisions_by_id.keys()) == ok_ids, (
        f"Desajuste decisiones vs OK PDFs: faltan={ok_ids - set(decisions_by_id)}, sobran={set(decisions_by_id) - ok_ids}"
    )

    # Verificar unicidad global de filename_stem y bibtex_key entre los FREEZE_GOLD
    freeze_items = [d for d in decisions_list if d["decision"] == "FREEZE_GOLD"]
    seen_stems: set[str] = set()
    seen_keys: set[str] = set()
    for d in freeze_items:
        stem = d["filename_stem"].strip()
        bkey = d["bibtex_key"].strip()
        if stem in seen_stems:
            stem = f"{stem}_{d['record_id']}"
            d["filename_stem"] = stem
        if bkey in seen_keys:
            bkey = f"{bkey}_{d['record_id'].lower().replace('-', '')}"
            d["bibtex_key"] = bkey
        seen_stems.add(stem)
        seen_keys.add(bkey)

    # Orden lógico para asignar GOLD-001..GOLD-0NN
    axis_order = {
        "eje_3_domain_shift": 0,
        "eje_2_zoobot_dl": 1,
        "eje_1_taxonomia": 2,
        "eje_4_metricas_catalogos": 3,
        "fundacional": 4,
    }
    cat_order = {"documentacion-tecnica": 0, "articulos": 1, "libros-y-fundamentos": 2}

    freeze_items.sort(
        key=lambda d: (
            axis_order.get(silver_by_id[d["record_id"]]["thematic_axis"], 9),
            cat_order.get(d["doc_category"], 9),
            -(int(silver_by_id[d["record_id"]]["year"]) if silver_by_id[d["record_id"]]["year"].isdigit() else 0),
            d["filename_stem"],
        )
    )

    corpus_rows = []
    rejected_gold_rows = []
    bibtex_entries = []
    matrix_rows = []

    fichas_dir = GOLD_DIR / "fichas-bibliograficas"
    fichas_dir.mkdir(parents=True, exist_ok=True)

    # 1. Procesar FREEZE_GOLD
    for idx, d in enumerate(freeze_items, 1):
        rid = d["record_id"]
        s = silver_by_id[rid]
        b = bronze_by_id[rid]
        m = manifest_by_id[rid]
        gold_id = f"GOLD-{idx:03d}"

        doc_cat = d["doc_category"].strip()
        if doc_cat not in ("articulos", "conferencias", "libros-y-fundamentos", "documentacion-tecnica"):
            doc_cat = "articulos"

        stem = d["filename_stem"].strip()
        bkey = d["bibtex_key"].strip()

        src_pdf = ROOT / m["local_path"]
        assert src_pdf.exists(), f"Missing staging PDF for {rid}: {src_pdf}"
        dest_pdf = GOLD_DIR / "pdfs" / doc_cat / f"{stem}.pdf"
        dest_pdf.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_pdf, dest_pdf)
        digest = sha256_file(dest_pdf)

        rel_pdf_from_gold = f"pdfs/{doc_cat}/{stem}.pdf"
        rel_ficha_from_gold = f"fichas-bibliograficas/{stem}.md"
        apa7_ref = format_apa7_reference(s)

        # Escribir ficha bibliográfica individual
        ficha_md = f"""# Ficha Bibliográfica: `{bkey}`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `{gold_id}` / `{rid}`
- **Clave BibTeX:** `{bkey}`
- **Cohorte:** `{s['cohort']}`
- **Categoría en Gold:** `{doc_cat}`
- **Autor(es):** {s['authors']}
- **Año:** {s['year']}
- **Título:** {s['title']}
- **Revista / Publicación:** {s['venue']}
- **DOI:** {f"https://doi.org/{s['doi']}" if s['doi'] else 'N/A'}
- **Cuartil verificado ({b['quartile_source']}):** `{s['quartile']}`
- **Estado Open Access:** `{s['oa_status']}`
- **Archivo PDF en Gold:** [`{stem}.pdf`](../{rel_pdf_from_gold}) (`{m['pages']}` págs., `{m['size_kb']}` KB)
- **SHA-256:** `{digest}`
- **Referencia APA 7.ª edición:**
  > {apa7_ref}

## 2. Propósito y Problema Abordado

{d['objetivo']}

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** {d['dominios_catalogos']}
- **Taxonomía / Variables:** {d['taxonomia_variables']}
- **Modelo / Metodología:** {d['modelo_metodologia']}

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

{d['resultados_metricas']}

## 5. Limitaciones y Brechas Identificadas

{d['limitaciones_brecha']}

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `{s['thematic_axis']}`
- **Sección(es) destino:** {d['target_sections']}
- **Justificación de congelación Gold:** {d['rationale']}
- **Citas / datos clave verificados (con sección/página):** {d['citas_utiles']}
"""
        (fichas_dir / f"{stem}.md").write_text(ficha_md, encoding="utf-8")

        corpus_rows.append(
            {
                "gold_id": gold_id,
                "bibtex_key": bkey,
                "record_id": rid,
                "doi": s["doi"],
                "title": s["title"],
                "authors": s["authors"],
                "year": s["year"],
                "venue": s["venue"],
                "doc_category": doc_cat,
                "peer_reviewed": b["peer_reviewed"],
                "quartile_source": b["quartile_source"],
                "quartile": s["quartile"],
                "oa_status": s["oa_status"],
                "pdf_path": rel_pdf_from_gold,
                "sha256": digest,
                "thematic_axis": s["thematic_axis"],
                "target_sections": d["target_sections"],
                "ficha_path": rel_ficha_from_gold,
                "frozen_date": FROZEN_DATE,
            }
        )

        # Entrada BibTeX limpia
        bib_type = "article"
        bib = [
            f"@{bib_type}{{{bkey},",
            f"  author = {{{bibtex_escape(format_bibtex_authors(s['authors']))}}},",
            f"  title = {{{{{bibtex_escape(s['title'])}}}}},",
            f"  journal = {{{bibtex_escape(s['venue'])}}},",
            f"  year = {{{s['year']}}},",
        ]
        if s["doi"]:
            bib.append(f"  doi = {{{s['doi']}}},")
        bib.append(f"  note = {{Gold ID: {gold_id}; Quartile: {s['quartile']}; Axis: {s['thematic_axis']}; File: {rel_pdf_from_gold}}}")
        bib.append("}")
        bibtex_entries.append((bkey, "\n".join(bib)))

        # Fila para matriz de estado del arte
        short_auth = format_one_author_apa(split_authors(s["authors"])[0]) if split_authors(s["authors"]) else "Autor"
        if len(split_authors(s["authors"])) >= 3:
            auth_yr = f"{short_auth.split(',')[0]} et al. ({s['year']})"
        elif len(split_authors(s["authors"])) == 2:
            a2 = format_one_author_apa(split_authors(s["authors"])[1]).split(",")[0]
            auth_yr = f"{short_auth.split(',')[0]} y {a2} ({s['year']})"
        else:
            auth_yr = f"{short_auth.split(',')[0]} ({s['year']})"

        matrix_rows.append(
            f"| `{gold_id}` | [`{bkey}`]({rel_ficha_from_gold}) | {auth_yr} | `{s['quartile']}` | {d.get('ambito', 'Internacional')} | {md_cell(d['objetivo'], 170)} | {md_cell(d['dominios_catalogos'], 140)} | {md_cell(d['taxonomia_variables'], 140)} | {md_cell(d['modelo_metodologia'], 160)} | {md_cell(d['resultados_metricas'], 200)} | {md_cell(d['limitaciones_brecha'], 160)} | {md_cell(d['target_sections'], 100)} |"
        )

    # 2. Registrar rechazos a texto completo (51) + PDFs no obtenibles automáticamente (10)
    for d in decisions_list:
        if d["decision"] == "REJECT_FULLTEXT":
            rid = d["record_id"]
            s = silver_by_id[rid]
            rejected_gold_rows.append(
                {
                    "record_id": rid,
                    "cohort": s["cohort"],
                    "priority_silver": s["priority"],
                    "doi": s["doi"],
                    "title": s["title"],
                    "year": s["year"],
                    "venue": s["venue"],
                    "quartile": s["quartile"],
                    "exclusion_stage": "fulltext_review",
                    "exclusion_code": d["exclusion_code"],
                    "exclusion_reason": d["rationale"],
                }
            )
    for rid in sorted(fail_ids):
        s = silver_by_id[rid]
        m = manifest_by_id[rid]
        rejected_gold_rows.append(
            {
                "record_id": rid,
                "cohort": s["cohort"],
                "priority_silver": s["priority"],
                "doi": s["doi"],
                "title": s["title"],
                "year": s["year"],
                "venue": s["venue"],
                "quartile": s["quartile"],
                "exclusion_stage": "pdf_download",
                "exclusion_code": "EXC_PDF_NO_DISPONIBLE_AUTO",
                "exclusion_reason": f"PDF no descargable automáticamente vía repositorios OA abiertos ({m['attempts']}).",
            }
        )

    # 3. Escribir corpus-congelado.csv
    corpus_fields = [
        "gold_id",
        "bibtex_key",
        "record_id",
        "doi",
        "title",
        "authors",
        "year",
        "venue",
        "doc_category",
        "peer_reviewed",
        "quartile_source",
        "quartile",
        "oa_status",
        "pdf_path",
        "sha256",
        "thematic_axis",
        "target_sections",
        "ficha_path",
        "frozen_date",
    ]
    with open(GOLD_DIR / "corpus-congelado.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=corpus_fields)
        w.writeheader()
        w.writerows(corpus_rows)

    # 4. Escribir descartados-gold.csv
    rej_fields = [
        "record_id",
        "cohort",
        "priority_silver",
        "doi",
        "title",
        "year",
        "venue",
        "quartile",
        "exclusion_stage",
        "exclusion_code",
        "exclusion_reason",
    ]
    rejected_gold_rows.sort(key=lambda x: (x["exclusion_stage"], x["exclusion_code"], x["record_id"]))
    with open(GOLD_DIR / "descartados-gold.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rej_fields)
        w.writeheader()
        w.writerows(rejected_gold_rows)

    # 5. Escribir referencias.bib ordenado alfabéticamente por bibtex_key
    bibtex_entries.sort(key=lambda x: x[0])
    bib_header = (
        "% ==============================================================================\n"
        f"% Base bibliográfica congelada (Capa GOLD) — N = {len(bibtex_entries)} fuentes verificadas\n"
        "% Proyecto de Investigación (UPAO · Ingeniería de Computación y Sistemas)\n"
        "% Norma de citación y referencias: Normas APA 7.ª edición (skill: normas-apa-7)\n"
        f"% Fecha de congelación: {FROZEN_DATE}\n"
        "% ==============================================================================\n\n"
    )
    (GOLD_DIR / "referencias.bib").write_text(
        bib_header + "\n\n".join(entry for _, entry in bibtex_entries) + "\n", encoding="utf-8"
    )

    # 6. Escribir matriz-estado-del-arte.md
    by_axis = Counter(r["thematic_axis"] for r in corpus_rows)
    by_cat = Counter(r["doc_category"] for r in corpus_rows)
    by_q = Counter(r["quartile"] for r in corpus_rows)
    by_coh = Counter(silver_by_id[r["record_id"]]["cohort"] for r in corpus_rows)

    matrix_md = [
        f"# Matriz de Estado del Arte y Antecedentes — Corpus Gold Congelado (`N = {len(corpus_rows)}`)",
        "",
        f"> **Fecha de congelación:** `{FROZEN_DATE}` · **Trazabilidad:** `775 raw → 555 únicos → 323 bronze → 123 silver → 113 PDFs leídos a texto completo → {len(corpus_rows)} PDFs congelados en gold/`.",
        "",
        "## Resumen del Corpus Congelado",
        "",
        f"- **Por cuartil:** `Q1 = {by_q['Q1']}`, `Q2 = {by_q['Q2']}`, `DOC_TECNICA_PR (JOSS Zoobot) = {by_q['DOC_TECNICA_PR']}` (0 artículos Q4 o no arbitrados).",
        f"- **Por cohorte:** `2021–2026 (antecedentes + ambos) = {by_coh['antecedente_2021_2026'] + by_coh['ambos']}` (`{by_coh['antecedente_2021_2026']}` recientes + `{by_coh['ambos']}` ambos) · `fundacional (sin límite de año) = {by_coh['fundacional']}`.",
        f"- **Por categoría en `gold/pdfs/`:** `articulos = {by_cat['articulos']}`, `libros-y-fundamentos = {by_cat['libros-y-fundamentos']}`, `documentacion-tecnica = {by_cat['documentacion-tecnica']}`.",
        f"- **Por eje temático:** `eje_3_domain_shift = {by_axis['eje_3_domain_shift']}`, `eje_2_zoobot_dl = {by_axis['eje_2_zoobot_dl']}`, `eje_1_taxonomia = {by_axis['eje_1_taxonomia']}`, `eje_4_metricas_catalogos = {by_axis['eje_4_metricas_catalogos']}`, `fundacional = {by_axis['fundacional']}`.",
        "",
        "## Matriz Consolidada (`GOLD-001` a `GOLD-" + f"{len(corpus_rows):03d}" + "`)",
        "",
        "| Gold ID | Ficha / Clave BibTeX | Autor(es) y Año | Cuartil | Ámbito | Objetivo del Estudio | Dominios / Catálogo(s) | Taxonomía / Variables | Modelo / Metodología | Métricas y Resultados Verificados | Limitaciones / Brecha | Sección Destino |",
        "| :---: | :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ] + matrix_rows + [""]

    (GOLD_DIR / "matriz-estado-del-arte.md").write_text("\n".join(matrix_md), encoding="utf-8")

    print("=== GOLD FREEZING COMPLETE ===")
    print(f"Frozen in GOLD:     {len(corpus_rows)} PDFs + 62 fichas + 62 BibTeX + matriz")
    print(f"Rejected from Silver: {len(rejected_gold_rows)} (fulltext={sum(1 for r in rejected_gold_rows if r['exclusion_stage']=='fulltext_review')}, download_fail={len(fail_ids)})")
    print("By quartile:", dict(by_q))
    print("By category:", dict(by_cat))
    print("By axis:", dict(by_axis))
    print("By cohort:", dict(by_coh))
    print("Exclusion codes:", dict(Counter(r["exclusion_code"] for r in rejected_gold_rows)))


if __name__ == "__main__":
    main()
