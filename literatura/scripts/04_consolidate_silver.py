#!/usr/bin/env python3
"""
Paso 4 del pipeline Medallón (bronze -> silver):
Consolida las decisiones de cribado por título y abstract de los lotes en:
  - literatura/silver/decisiones-silver.json   (archivo maestro auditable de decisiones)
  - literatura/silver/registros-silver.csv     (123 candidatos seleccionados)
  - literatura/silver/descartados-silver.csv   (200 registros excluidos con código y motivo)
  - literatura/silver/resumen-silver.md        (guía ejecutiva agrupada por eje y prioridad para preparar Gold)
"""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BRONZE_CSV = ROOT / "bronze" / "registros-bronze.csv"
BATCH_DIR = ROOT / "silver" / "_batches"
MASTER_DECISIONS = ROOT / "silver" / "decisiones-silver.json"
OUT_SILVER = ROOT / "silver" / "registros-silver.csv"
OUT_REJECTED = ROOT / "silver" / "descartados-silver.csv"
OUT_SUMMARY_MD = ROOT / "silver" / "resumen-silver.md"


def load_decisions() -> dict[str, dict]:
    decisions_list = []
    if BATCH_DIR.exists() and list(BATCH_DIR.glob("decisions_batch_*.json")):
        for p in sorted(BATCH_DIR.glob("decisions_batch_*.json")):
            batch_items = json.loads(p.read_text(encoding="utf-8"))
            decisions_list.extend(batch_items)
        # Guardar copia maestra consolidada para reproducibilidad tras limpiar _batches/
        MASTER_DECISIONS.write_text(
            json.dumps(decisions_list, ensure_ascii=False, indent=2), encoding="utf-8"
        )
    elif MASTER_DECISIONS.exists():
        decisions_list = json.loads(MASTER_DECISIONS.read_text(encoding="utf-8"))
    else:
        raise FileNotFoundError("No se encontraron decisiones Silver en _batches/ ni decisiones-silver.json")

    by_id: dict[str, dict] = {}
    for item in decisions_list:
        rid = item["record_id"]
        if rid in by_id:
            raise ValueError(f"record_id duplicado en decisiones Silver: {rid}")
        by_id[rid] = item
    return by_id


def normalize_sections(val) -> str:
    if isinstance(val, list):
        return "; ".join(str(x).strip() for x in val if str(x).strip())
    return str(val or "").strip()


def main() -> None:
    with open(BRONZE_CSV, encoding="utf-8") as f:
        bronze_rows = list(csv.DictReader(f))

    decisions = load_decisions()
    bronze_ids = {r["record_id"] for r in bronze_rows}
    dec_ids = set(decisions.keys())
    assert bronze_ids == dec_ids, (
        f"Desajuste Bronze vs Silver: faltan={bronze_ids - dec_ids}, sobran={dec_ids - bronze_ids}"
    )

    silver_rows = []
    rejected_rows = []

    for r in bronze_rows:
        d = decisions[r["record_id"]]
        dec = d["decision"].strip().upper()
        if dec == "INCLUDE":
            silver_rows.append(
                {
                    "record_id": r["record_id"],
                    "cohort": r["cohort"],
                    "doi": r["doi"],
                    "title": r["title"],
                    "authors": r["authors"],
                    "year": r["year"],
                    "venue": r["venue"],
                    "quartile": r["quartile"],
                    "oa_status": r["oa_status"],
                    "pdf_url": r["pdf_url"],
                    "thematic_axis": d["thematic_axis"].strip(),
                    "priority": d["priority"].strip().lower(),
                    "target_sections": normalize_sections(d.get("target_sections")),
                    "screening_notes": d["rationale"].strip(),
                }
            )
        elif dec == "EXCLUDE":
            rejected_rows.append(
                {
                    "record_id": r["record_id"],
                    "cohort": r["cohort"],
                    "doi": r["doi"],
                    "title": r["title"],
                    "year": r["year"],
                    "venue": r["venue"],
                    "exclusion_code": d["exclusion_code"].strip(),
                    "exclusion_reason": d["rationale"].strip(),
                }
            )
        else:
            raise ValueError(f"Decisión inválida en {r['record_id']}: {dec}")

    prio_rank = {"alta": 0, "media": 1}
    cohort_rank = {"ambos": 0, "antecedente_2021_2026": 1, "fundacional": 2}
    axis_rank = {
        "eje_3_domain_shift": 0,
        "eje_2_zoobot_dl": 1,
        "eje_1_taxonomia": 2,
        "eje_4_metricas_catalogos": 3,
        "fundacional": 4,
    }
    silver_rows.sort(
        key=lambda x: (
            prio_rank.get(x["priority"], 9),
            axis_rank.get(x["thematic_axis"], 9),
            cohort_rank.get(x["cohort"], 9),
            -(int(x["year"]) if x["year"].isdigit() else 0),
            x["record_id"],
        )
    )
    rejected_rows.sort(key=lambda x: (x["exclusion_code"], x["record_id"]))

    silver_fields = [
        "record_id",
        "cohort",
        "doi",
        "title",
        "authors",
        "year",
        "venue",
        "quartile",
        "oa_status",
        "pdf_url",
        "thematic_axis",
        "priority",
        "target_sections",
        "screening_notes",
    ]
    with open(OUT_SILVER, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=silver_fields)
        w.writeheader()
        w.writerows(silver_rows)

    rej_fields = [
        "record_id",
        "cohort",
        "doi",
        "title",
        "year",
        "venue",
        "exclusion_code",
        "exclusion_reason",
    ]
    with open(OUT_REJECTED, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rej_fields)
        w.writeheader()
        w.writerows(rejected_rows)

    # Generar resumen ejecutivo Markdown para selección hacia Gold
    by_axis = Counter(r["thematic_axis"] for r in silver_rows)
    by_prio = Counter(r["priority"] for r in silver_rows)
    by_cohort = Counter(r["cohort"] for r in silver_rows)
    by_q = Counter(r["quartile"] for r in silver_rows)
    by_exc = Counter(r["exclusion_code"] for r in rejected_rows)

    alta_rows = [r for r in silver_rows if r["priority"] == "alta"]
    media_rows = [r for r in silver_rows if r["priority"] == "media"]
    pdf_direct = sum(1 for r in silver_rows if r["pdf_url"])

    lines = [
        "# Resumen Ejecutivo — Capa SILVER (Preselección por Título y Abstract)",
        "",
        "Candidatos resultantes del cribado intelectual de los **323 registros Bronze** (Q1–Q3 + Open Access + revisados por pares). **Todavía no se han descargado PDFs ni procesado la capa `gold/`.**",
        "",
        "## 1. Estadísticas Globales de Silver",
        "",
        f"- **Evaluados desde Bronze:** `323`",
        f"- **Incluidos en Silver:** **`{len(silver_rows)}`** (`{len(alta_rows)}` prioridad **alta**, `{len(media_rows)}` prioridad **media**)",
        f"- **Excluidos en Silver:** **`{len(rejected_rows)}`**",
        f"- **Con URL directa a PDF ya detectada:** `{pdf_direct}/{len(silver_rows)}`",
        "",
        "### Distribución de Incluidos (`N = " + str(len(silver_rows)) + "`)",
        "",
        "| Dimensión | Categoría | Conteo |",
        "| :--- | :--- | :---: |",
    ]
    for axis, cnt in by_axis.most_common():
        lines.append(f"| Eje temático | `{axis}` | `{cnt}` |")
    for coh, cnt in by_cohort.most_common():
        lines.append(f"| Cohorte | `{coh}` | `{cnt}` |")
    for q, cnt in by_q.most_common():
        lines.append(f"| Cuartil | `{q}` | `{cnt}` |")

    lines += [
        "",
        "### Motivos de Exclusión en Silver (`N = " + str(len(rejected_rows)) + "`)",
        "",
        "| Código de Exclusión | Conteo |",
        "| :--- | :---: |",
    ]
    for code, cnt in by_exc.most_common():
        lines.append(f"| `{code}` | `{cnt}` |")

    lines += [
        "",
        f"## 2. Candidatos de Prioridad ALTA (`N = {len(alta_rows)}` — Núcleo Recomendado para Descarga a `gold/`)",
        "",
    ]

    grouped_alta = defaultdict(list)
    for r in alta_rows:
        grouped_alta[r["thematic_axis"]].append(r)

    axis_titles = {
        "eje_3_domain_shift": "Eje 3 — Cambio de Dominio (Domain Shift) y Generalización Cross-Survey",
        "eje_2_zoobot_dl": "Eje 2 — Zoobot, Modelos Fundacionales y Deep Learning Morfológico",
        "eje_1_taxonomia": "Eje 1 — Taxonomía Hubble / Hubble–de Vaucouleurs / T-Type y Catálogos Base",
        "eje_4_metricas_catalogos": "Eje 4 — Métricas Cuantitativas, Calibración y Benchmarks de Evaluación",
        "fundacional": "Obras Fundacionales y Clásicas (Marco Histórico / Bases Teóricas)",
    }

    for ax in ["eje_3_domain_shift", "eje_2_zoobot_dl", "eje_1_taxonomia", "eje_4_metricas_catalogos", "fundacional"]:
        items = grouped_alta.get(ax, [])
        if not items:
            continue
        lines.append(f"### {axis_titles[ax]} (`{len(items)}`)")
        lines.append("")
        lines.append("| ID | Año | Cohorte | Cuartil | Revista | Título y DOI | Aporte clave |")
        lines.append("| :---: | :---: | :--- | :---: | :--- | :--- | :--- |")
        for r in items:
            doi_str = f" (`{r['doi']}`)" if r["doi"] else ""
            title_clean = r["title"].replace("|", "/")
            venue_clean = r["venue"].replace("|", "/")
            note_clean = r["screening_notes"].replace("|", "/")
            lines.append(
                f"| `{r['record_id']}` | {r['year']} | `{r['cohort']}` | `{r['quartile']}` | {venue_clean} | {title_clean}{doi_str} | {note_clean} |"
            )
        lines.append("")

    lines += [
        f"## 3. Candidatos de Prioridad MEDIA (`N = {len(media_rows)}`)",
        "",
        "El listado completo de los 60 candidatos de prioridad `media` (complementarios para ampliar antecedentes o bases técnicas según se requiera) se encuentra en [`registros-silver.csv`](registros-silver.csv) filtrando por `priority = media`.",
        "",
    ]

    OUT_SUMMARY_MD.write_text("\n".join(lines), encoding="utf-8")

    print("=== SILVER CONSOLIDATION SUMMARY ===")
    print(f"Bronze input:     {len(bronze_rows)}")
    print(f"Silver INCLUDED:  {len(silver_rows)} (alta={by_prio['alta']}, media={by_prio['media']})")
    print(f"Silver EXCLUDED:  {len(rejected_rows)}")
    print(f"Direct PDF URLs:  {pdf_direct}/{len(silver_rows)}")
    print("By axis:", dict(by_axis))
    print("By cohort:", dict(by_cohort))
    print("By quartile:", dict(by_q))
    print("Exclusions:", dict(by_exc))


if __name__ == "__main__":
    main()
