#!/usr/bin/env python3
"""
Paso 3 del pipeline Medallón (raw -> bronze):
Aplica filtros técnicos objetivos sobre registros-enriquecidos.csv y genera:
  - literatura/bronze/registros-bronze.csv
  - literatura/bronze/descartados-bronze.csv (incluye duplicados de paso 1 + descartes técnicos)

Criterios objetivos aplicados (en orden de prioridad):
  1. Revisión por pares (descarta repositorios/preprints, editoriales, erratas, resúmenes de congreso).
  2. Acceso Abierto (Open Access / Green OA arXiv / Gold / Hybrid / Bronze OA / Diamond OA).
  3. Cuartil Q1, Q2 o Q3 verificado en SCImago SJR / JCR (descarta Q4, conferencias/revistas sin cuartil SJR
     y registros sin revista verificable). Se conserva explícitamente etiquetada la documentación técnica
     peer-reviewed de software de Zoobot (JOSS -> DOC_TECNICA_PR).
  4. Ventana temporal: 2021-2026 para cohortes antecedente_2021_2026 / ambos; sin límite para fundacional.
  5. Idioma: inglés o español.
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENRICHED_CSV = ROOT / "bronze" / "registros-enriquecidos.csv"
DUP_CSV = ROOT / "bronze" / "duplicados-eliminados.csv"
QUARTILES_JSON = ROOT / "scripts" / "journal_quartiles_sjr.json"
OUT_BRONZE = ROOT / "bronze" / "registros-bronze.csv"
OUT_REJECTED = ROOT / "bronze" / "descartados-bronze.csv"


def normalize_venue_key(v: str) -> str:
    return " ".join((v or "").strip().lower().split())


def determine_oa(r: dict) -> tuple[bool, str, str]:
    """Devuelve (is_oa, oa_status_label, best_pdf_url)."""
    pdf_url = r.get("oa_pdf_url") or r.get("pdf_url_raw") or ""
    if not pdf_url and r.get("arxiv_id"):
        pdf_url = f"https://arxiv.org/pdf/{r['arxiv_id']}.pdf"

    status_parts = []
    api_st = (r.get("oa_status_api") or "").strip().lower()
    if api_st in ("gold", "green", "hybrid", "bronze", "diamond", "green_ads"):
        status_parts.append(api_st)
    if r.get("arxiv_id"):
        status_parts.append("green_arxiv")
    if "Open Access" in (r.get("oa_raw") or "") and not status_parts:
        status_parts.append("open_access_openalex")

    is_oa = bool(status_parts) or (r.get("oa_is_oa") == "True") or bool(pdf_url)
    if is_oa:
        label = ";".join(dict.fromkeys(status_parts)) if status_parts else "open_access"
        return True, label, pdf_url
    closed_label = api_st or r.get("oa_raw") or "unknown_closed"
    return False, closed_label, ""


def main() -> None:
    qdata = json.loads(QUARTILES_JSON.read_text(encoding="utf-8"))
    venues_map: dict[str, dict] = qdata["venues"]
    patches: dict[str, dict] = qdata.get("verified_record_patches", {})

    with open(ENRICHED_CSV, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    with open(DUP_CSV, encoding="utf-8") as f:
        dups = list(csv.DictReader(f))

    bronze_rows = []
    rejected_rows = []
    reasons = Counter()

    # 1. Incorporar duplicados eliminados en paso 1 al log maestro de descartes Bronze
    for idx, d in enumerate(dups, 1):
        rejected_rows.append(
            {
                "record_id": f"DUP-{idx:04d} (->{d['merged_into_record_id']})",
                "source_db": d["source_db"],
                "doi": d["doi"],
                "title": d["title"],
                "year": d["year"],
                "venue": d["venue"],
                "rejection_reason": f"duplicado_{d['match_reason']}",
                "quartile": "",
                "oa_status": "",
                "notes": f"Fusionado en {d['merged_into_record_id']} desde {d['raw_file']}",
            }
        )
        reasons["duplicado"] += 1

    # 2. Evaluar los 555 registros únicos
    for r in rows:
        rec_id = r["record_id"]
        notes_list = []

        # Aplicar parches verificados externamente (si aplica)
        if rec_id in patches:
            patch = patches[rec_id]
            for k in ("doi", "venue", "issn", "oa_source_type", "oa_work_type", "oa_is_oa", "oa_status_api", "oa_pdf_url"):
                if k in patch:
                    r[k] = patch[k]
            if patch.get("note"):
                notes_list.append(patch["note"])

        venue_raw = (r.get("venue") or "").strip()
        vkey = normalize_venue_key(venue_raw)
        vinfo = venues_map.get(vkey)

        is_oa, oa_label, pdf_url = determine_oa(r)
        src_type = (r.get("oa_source_type") or "").strip().lower()
        work_type = (r.get("oa_work_type") or r.get("document_type") or "").strip().lower()
        lang = (r.get("language") or r.get("oa_language_api") or "en").strip().lower()
        year_str = (r.get("year") or "").strip()
        year_int = int(year_str) if year_str.isdigit() else None
        cohort = r.get("cohort", "")

        quartile = vinfo["quartile"] if vinfo else ""
        q_source = vinfo["source"] if vinfo else ""

        def reject(reason_code: str, detail: str = "") -> None:
            reasons[reason_code] += 1
            all_notes = "; ".join([x for x in notes_list + ([detail] if detail else []) if x])
            rejected_rows.append(
                {
                    "record_id": rec_id,
                    "source_db": r["source_dbs"],
                    "doi": r["doi"],
                    "title": r["title"],
                    "year": year_str,
                    "venue": venue_raw,
                    "rejection_reason": reason_code,
                    "quartile": quartile,
                    "oa_status": oa_label,
                    "notes": all_notes,
                }
            )

        # Filtro A: Revisión por pares
        if src_type == "repository" or work_type in (
            "preprint",
            "conference-abstract",
            "erratum",
            "editorial",
            "paratext",
            "reference-entry",
        ):
            reject("no_revisado_por_pares", f"source_type={src_type}; work_type={work_type}")
            continue

        # Filtro B: Idioma
        if lang and lang not in ("en", "es", "english", "spanish"):
            reject("idioma_fuera_de_protocolo", f"language={lang}")
            continue

        # Filtro C: Ventana temporal (solo estricta para antecedentes 2021-2026)
        if cohort in ("antecedente_2021_2026", "ambos") and year_int is not None:
            if not (2021 <= year_int <= 2026):
                reject("fuera_de_ventana_temporal", f"cohort={cohort}; year={year_int}")
                continue

        # Filtro D: Open Access obligatorio
        if not is_oa:
            reject("no_open_access", f"oa_status={oa_label}")
            continue

        # Filtro E: Cuartil Q1-Q3 (SCImago SJR / JCR) + excepción explícita DOC_TECNICA_PR (JOSS Zoobot)
        if not venue_raw:
            reject("sin_revista_verificable", "Exportación OpenAlex sin venue coincidente en API")
            continue

        if quartile in ("Q1", "Q2", "Q3"):
            peer_rev = "Yes"
        elif quartile == "DOC_TECNICA_PR":
            peer_rev = "Yes (Software Journal)"
            notes_list.append("Excepción documentada: documentación técnica revisada por pares de Zoobot en JOSS")
        elif quartile == "Q4":
            reject("fuera_de_cuartil_Q4", f"{venue_raw} ({q_source})")
            continue
        elif quartile in ("NO_SJR", "NO_SJR_CONF") or src_type == "conference":
            reject("sin_cuartil_SJR_Q1_Q3", f"{venue_raw} (type={src_type or work_type}; {q_source or 'congreso/sin SJR'})")
            continue
        else:
            reject("cuartil_no_verificado", f"Venue no mapeado en registro SJR: {venue_raw}")
            continue

        # APROBADO EN BRONZE
        bronze_rows.append(
            {
                "record_id": rec_id,
                "source_dbs": r["source_dbs"],
                "query_ids": r["query_ids"],
                "blocks": r["blocks"],
                "cohort": cohort,
                "doi": r["doi"],
                "title": r["title"],
                "authors": r["authors"],
                "year": year_str,
                "venue": venue_raw,
                "issn": r["issn"],
                "document_type": work_type or "article",
                "peer_reviewed": peer_rev,
                "quartile_source": q_source,
                "quartile": quartile,
                "oa_status": oa_label,
                "pdf_url": pdf_url,
                "citation_count": r["citation_count"],
                "language": "es" if lang.startswith("es") else "en",
                "abstract": r["abstract"],
                "notes": "; ".join(notes_list),
            }
        )

    bronze_fields = [
        "record_id",
        "source_dbs",
        "query_ids",
        "blocks",
        "cohort",
        "doi",
        "title",
        "authors",
        "year",
        "venue",
        "issn",
        "document_type",
        "peer_reviewed",
        "quartile_source",
        "quartile",
        "oa_status",
        "pdf_url",
        "citation_count",
        "language",
        "abstract",
        "notes",
    ]
    with open(OUT_BRONZE, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=bronze_fields)
        w.writeheader()
        w.writerows(bronze_rows)

    rej_fields = [
        "record_id",
        "source_db",
        "doi",
        "title",
        "year",
        "venue",
        "rejection_reason",
        "quartile",
        "oa_status",
        "notes",
    ]
    with open(OUT_REJECTED, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rej_fields)
        w.writeheader()
        w.writerows(rejected_rows)

    print("=== BRONZE FILTERING SUMMARY ===")
    print(f"Input unique deduplicated records: {len(rows)}")
    print(f"Passed to BRONZE:                  {len(bronze_rows)}")
    print(f"Rejected post-dedup:               {len(rows) - len(bronze_rows)}")
    print(f"Duplicates logged from step 1:     {len(dups)}")
    print(f"Total rows in descartados-bronze:  {len(rejected_rows)}")
    print("\nBreakdown of BRONZE by cohort:")
    print(" ", dict(Counter(r["cohort"] for r in bronze_rows)))
    print("Breakdown of BRONZE by quartile:")
    print(" ", dict(Counter(r["quartile"] for r in bronze_rows)))
    print("BRONZE missing abstract:", sum(1 for r in bronze_rows if not r["abstract"]))
    print("\nRejection reasons breakdown:")
    for k, v in reasons.most_common():
        print(f"  {k:32s}: {v}")


if __name__ == "__main__":
    main()
