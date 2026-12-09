#!/usr/bin/env python3
"""
Paso 7 del pipeline Medallón (reconciliación PRISMA 2020 — Obras Fundacionales Clásicas):
Integra de forma 100 % trazable y sin romper el balance PRISMA:
  - Vía Principal (Track A — artículos Q1 con PDF legal de NASA ADS rescatados tras corregir
    dos falsos negativos de OpenAlex en Bronze):
      * GOLD-063: REC-0555 — Hubble (1926, ApJ Q1) -> gold/pdfs/libros-y-fundamentos/1926_Hubble_Extragalactic_Nebulae.pdf
      * GOLD-064: REC-0534 — de Vaucouleurs (1963, ApJS Q1) -> gold/pdfs/libros-y-fundamentos/1963_deVaucouleurs_Revised_Classification_1500.pdf
  - Vía Complementaria PRISMA 2020 (Track B — libros y capítulos clásicos de referencia presentes
    en raw/nasa-ads/Q13, excluidos de Track A únicamente por formato libro/sin PDF OA editorial):
      * CLAS-001: REC-0544 — Hubble (1936), The Realm of the Nebulae (Yale University Press)
      * CLAS-002: REC-0541 — de Vaucouleurs (1959), Handbuch der Physik Vol. 53, pp. 275–310 (Springer)
      * CLAS-003: REC-0494 — de Vaucouleurs et al. (1991), Third Reference Catalogue of Bright Galaxies (RC3) (Springer-Verlag)

Actualiza: corpus-congelado.csv (64), decisiones-gold.json (115), obras-clasicas-referencia.csv (3),
5 nuevas fichas bibliográficas (67 fichas totales), referencias.bib (67 entradas) y matriz-estado-del-arte.md.
"""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GOLD_DIR = ROOT / "gold"
FICHAS_DIR = GOLD_DIR / "fichas-bibliograficas"
FROZEN_DATE = "2026-12-09"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def pdf_pages(path: Path) -> int:
    out = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True, check=True).stdout
    for line in out.splitlines():
        if line.startswith("Pages:"):
            return int(line.split(":", 1)[1].strip())
    return 0


def main() -> None:
    # -------------------------------------------------------------------------
    # 1. TRACK A: Incorporar GOLD-063 (Hubble 1926) y GOLD-064 (de Vaucouleurs 1963)
    # -------------------------------------------------------------------------
    track_a_additions = [
        {
            "gold_id": "GOLD-063",
            "record_id": "REC-0555",
            "bibtex_key": "hubble1926extragalactic",
            "filename_stem": "1926_Hubble_Extragalactic_Nebulae",
            "doc_category": "libros-y-fundamentos",
            "doi": "10.1086/143018",
            "title": "Extra-galactic Nebulae",
            "authors": "Hubble, E. P.",
            "year": "1926",
            "venue": "The Astrophysical Journal",
            "volume": "64",
            "pages_bib": "321--369",
            "quartile": "Q1",
            "quartile_source": "SCImago SJR / JCR",
            "peer_reviewed": "Yes",
            "oa_status": "green_ads",
            "thematic_axis": "fundacional",
            "target_sections": "2.1 Marco histórico; 2.3 Base teórica",
            "apa7": "Hubble, E. P. (1926). Extra-galactic nebulae. *The Astrophysical Journal*, *64*, 321–369. https://doi.org/10.1086/143018",
            "objetivo": "Establecer un sistema empírico y descriptivo de clasificación morfológica para nebulosas extragalácticas (galaxias) basado en la forma estructural de sus imágenes fotográficas, y analizar estadísticamente sus relaciones de luminosidad, diámetros y distribución espacial.",
            "dominios_catalogos": "400 nebulosas extragalácticas brillantes del hemisferio norte con magnitudes visuales de Holetschek (completitud hasta ~12.5 mag) y placas fotográficas del reflector de 60 y 100 pulgadas de Mount Wilson (hasta ~16.7 mag).",
            "taxonomia_variables": "Secuencia morfológica original de Hubble (pp. 323–326): Nebulosas regulares divididas en Elípticas (E0–E7, según elipticidad aparente sin punto decimal) y Espirales —Normales (Sa, Sb, Sc) y Barradas (SBa, SBb, SBc)— más clase Irregular (~3 % de la muestra).",
            "modelo_metodologia": "Inspección fotográfica cualitativa-empírica sobre placas ópticas y modelado estadístico de la relación magnitud total–diámetro máximo (m_T = C − 5 log d), variando la constante C progresivamente a lo largo de la secuencia de tipos.",
            "resultados_metricas": "Muestra de 400 galaxias (~97 % regulares en una secuencia continua de simetría rotacional y ~3 % irregulares, p. 321); fórmula estadística de distancia log D = 4.04 + 0.2 m_T con M_v = −15.2 (p. 321); distribución de tipos (elípticas ~17 %, espirales normales y barradas ~80 %, irregulares ~3 %) y continuidad estructural entre elípticas y espirales tempranas (pp. 323–329).",
            "limitaciones_brecha": "Esquema visual cualitativo sobre placas fotográficas azules de los años 1920; carece aún de la clase lenticular intermedia S0 (incorporada posteriormente en Hubble 1936) y de subdivisiones por anillos/barras intermedias (de Vaucouleurs 1959, 1963), además de reconocer la dependencia frente a la inclinación y profundidad fotográfica.",
            "rationale": "Artículo fundacional Q1 en ApJ que origina la taxonomía morfológica de Hubble, rescatado tras corregir el falso negativo de Open Access en OpenAlex gracias al PDF legal alojado en NASA ADS Article Service.",
            "citas_utiles": "1) Define explícitamente que el sistema se basa 'en las formas estructurales de las imágenes fotográficas' y busca ser 'puramente descriptivo, libre de términos que sugieran orden de desarrollo físico' (p. 323 y nota al pie 2). 2) Introduce la notación E0–E7, Sa–Sc, SBa–SBc e Irregulares que constituye el núcleo del sistema de clasificación de nuestra tesis (pp. 323–326).",
        },
        {
            "gold_id": "GOLD-064",
            "record_id": "REC-0534",
            "bibtex_key": "devaucouleurs1963revised",
            "filename_stem": "1963_deVaucouleurs_Revised_Classification_1500",
            "doc_category": "libros-y-fundamentos",
            "doi": "10.1086/190084",
            "title": "Revised Classification of 1500 Bright Galaxies",
            "authors": "de Vaucouleurs, G.",
            "year": "1963",
            "venue": "The Astrophysical Journal Supplement Series",
            "volume": "8",
            "pages_bib": "31--97",
            "quartile": "Q1",
            "quartile_source": "SCImago SJR / JCR",
            "peer_reviewed": "Yes",
            "oa_status": "green_ads",
            "thematic_axis": "fundacional",
            "target_sections": "2.1 Marco histórico; 2.3 Base teórica; 1.1 Planteamiento",
            "apa7": "de Vaucouleurs, G. (1963). Revised classification of 1500 bright galaxies. *The Astrophysical Journal Supplement Series*, *8*, 31–97. https://doi.org/10.1086/190084",
            "objetivo": "Aplicar sistemáticamente y validar el sistema morfológico revisado Hubble–de Vaucouleurs (descrito en Handbuch der Physik, 1959) sobre ~1 500 galaxias brillantes de ambos hemisferios, presentando frecuencias de tipos y correlaciones con otros esquemas.",
            "dominios_catalogos": "Catálogo de ~1 500 galaxias brillantes (m < 14) seleccionadas entre >2 000 inspeccionadas en placas de múltiples observatorios/telescopios: Mount Wilson–Palomar (norte), Mount Stromlo y Radcliffe 74\" (sur), Lick 36\" Crossley y Harvard 60\" Boyden (p. 31).",
            "taxonomia_variables": "Sistema tridimensional revisado Hubble–de Vaucouleurs: Clases (E, S0, S, I), Familias por barra (SA sin barra, SAB transición, SB barrada), Variedades por estructura interna (r anillo, rs mixto, s espiral), Etapas a lo largo de la secuencia (S0-, S0°, S0+, Sa, Sab, Sb, Sbc, Sc, Scd, Sd, Sdm, Sm, Im) y anillos externos (R).",
            "modelo_metodologia": "Reclasificación visual sistemática sobre placas fotográficas de distintas escalas e instrumentos, tabulando frecuencias morfológicas, matrices de correspondencia inter-sistema (Hubble–Sandage, Morgan, van den Bergh) y notas de certeza según escala de placa, diámetro aparente y orientación.",
            "resultados_metricas": "Clasificación homogénea de ~1 500 galaxias brillantes de ambos hemisferios con referencias fotográficas para 365 objetos típicos (Resumen, p. 31); evidencia empírica de la necesidad de ampliar las 3 etapas espirales de Hubble a una gradación más fina incluyendo lenticulares S0, tipos intermedios (SAB, rs) y espirales magallánicas tardías (Sd–Sm–Im).",
            "limitaciones_brecha": "Reconoce explícitamente la subjetividad inherente a las estimaciones cualitativas visuales y la variación de certeza según escala de placa, diámetro aparente e inclinación (pp. 31–32), planteando como meta la sustitución por medidas cuantitativas objetivas.",
            "rationale": "Artículo fundacional Q1 en ApJS que consolida operativamente la taxonomía Hubble–de Vaucouleurs sobre 1 500 galaxias de múltiples observatorios, rescatado tras corregir el falso negativo de tipo/OA en OpenAlex gracias al PDF legal de NASA ADS.",
            "citas_utiles": "1) 'In all cases it is very desirable to substitute quantitative measures of objective parameters to subjective estimates of qualitative classification criteria' (Sec. I, p. 32) — fundamento histórico directo para el uso de aprendizaje profundo cuantitativo. 2) Documenta ya en 1963 que la certeza de la clasificación depende de la 'escala de placa, diámetro aparente y orientación' entre distintos telescopios (Sec. I, p. 31), precursor directo del problema de cambio de dominio observacional.",
        },
    ]

    # Leer corpus-congelado.csv existente y evitar duplicados si se re-ejecuta
    corpus_path = GOLD_DIR / "corpus-congelado.csv"
    with open(corpus_path, encoding="utf-8") as f:
        corpus_reader = csv.DictReader(f)
        corpus_fields = list(corpus_reader.fieldnames or [])
        corpus_rows = list(corpus_reader)
    existing_corpus_ids = {r["record_id"] for r in corpus_rows}

    dec_path = GOLD_DIR / "decisiones-gold.json"
    decisions = json.loads(dec_path.read_text(encoding="utf-8"))
    existing_dec_ids = {d["record_id"] for d in decisions}

    for item in track_a_additions:
        pdf_rel = f"pdfs/{item['doc_category']}/{item['filename_stem']}.pdf"
        pdf_abs = GOLD_DIR / pdf_rel
        assert pdf_abs.exists(), f"Missing PDF: {pdf_abs}"
        digest = sha256_file(pdf_abs)
        pages = pdf_pages(pdf_abs)
        size_kb = pdf_abs.stat().st_size // 1024
        ficha_rel = f"fichas-bibliograficas/{item['filename_stem']}.md"

        # Crear ficha bibliográfica
        ficha_md = f"""# Ficha Bibliográfica: `{item['bibtex_key']}`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `{item['gold_id']}` / `{item['record_id']}`
- **Clave BibTeX:** `{item['bibtex_key']}`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `{item['doc_category']}`
- **Autor(es):** {item['authors']}
- **Año:** {item['year']}
- **Título:** {item['title']}
- **Revista / Publicación:** {item['venue']}
- **DOI:** https://doi.org/{item['doi']}
- **Cuartil verificado ({item['quartile_source']}):** `{item['quartile']}`
- **Estado Open Access:** `{item['oa_status']}` (NASA ADS Article Service)
- **Archivo PDF en Gold:** [`{item['filename_stem']}.pdf`](../{pdf_rel}) (`{pages}` págs., `{size_kb}` KB)
- **SHA-256:** `{digest}`
- **Referencia APA 7.ª edición:**
  > {item['apa7']}

## 2. Propósito y Problema Abordado

{item['objetivo']}

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** {item['dominios_catalogos']}
- **Taxonomía / Variables:** {item['taxonomia_variables']}
- **Modelo / Metodología:** {item['modelo_metodologia']}

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

{item['resultados_metricas']}

## 5. Limitaciones y Brechas Identificadas

{item['limitaciones_brecha']}

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `{item['thematic_axis']}`
- **Sección(es) destino:** {item['target_sections']}
- **Justificación de congelación Gold:** {item['rationale']}
- **Citas / datos clave verificados (con sección/página):** {item['citas_utiles']}
"""
        (GOLD_DIR / ficha_rel).write_text(ficha_md, encoding="utf-8")

        if item["record_id"] not in existing_corpus_ids:
            corpus_rows.append(
                {
                    "gold_id": item["gold_id"],
                    "bibtex_key": item["bibtex_key"],
                    "record_id": item["record_id"],
                    "doi": item["doi"],
                    "title": item["title"],
                    "authors": item["authors"],
                    "year": item["year"],
                    "venue": item["venue"],
                    "doc_category": item["doc_category"],
                    "peer_reviewed": item["peer_reviewed"],
                    "quartile_source": item["quartile_source"],
                    "quartile": item["quartile"],
                    "oa_status": item["oa_status"],
                    "pdf_path": pdf_rel,
                    "sha256": digest,
                    "thematic_axis": item["thematic_axis"],
                    "target_sections": item["target_sections"],
                    "ficha_path": ficha_rel,
                    "frozen_date": FROZEN_DATE,
                }
            )

        if item["record_id"] not in existing_dec_ids:
            decisions.append(
                {
                    "record_id": item["record_id"],
                    "decision": "FREEZE_GOLD",
                    "exclusion_code": "",
                    "rationale": item["rationale"],
                    "doc_category": item["doc_category"],
                    "filename_stem": item["filename_stem"],
                    "bibtex_key": item["bibtex_key"],
                    "target_sections": item["target_sections"],
                    "ambito": "Internacional",
                    "objetivo": item["objetivo"],
                    "dominios_catalogos": item["dominios_catalogos"],
                    "taxonomia_variables": item["taxonomia_variables"],
                    "modelo_metodologia": item["modelo_metodologia"],
                    "resultados_metricas": item["resultados_metricas"],
                    "limitaciones_brecha": item["limitaciones_brecha"],
                    "citas_utiles": item["citas_utiles"],
                }
            )

    with open(corpus_path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=corpus_fields)
        w.writeheader()
        w.writerows(corpus_rows)

    dec_path.write_text(json.dumps(decisions, ensure_ascii=False, indent=2), encoding="utf-8")

    # -------------------------------------------------------------------------
    # 2. TRACK B (PRISMA 2020 Vía Complementaria): 3 Obras Clásicas en Libro / Capítulo
    # -------------------------------------------------------------------------
    track_b_classics = [
        {
            "classic_id": "CLAS-001",
            "record_id": "REC-0544",
            "bibtex_key": "hubble1936realm",
            "filename_stem": "1936_Hubble_Realm_of_the_Nebulae",
            "entry_type": "book",
            "authors": "Hubble, E. P.",
            "year": "1936",
            "title": "The Realm of the Nebulae",
            "publisher_or_container": "Yale University Press",
            "volume_pages": "",
            "doi": "",
            "institutional_url": "https://ui.adsabs.harvard.edu/abs/1936rene.book.....H/abstract",
            "target_sections": "2.1 Marco histórico; 2.3 Base teórica",
            "apa7": "Hubble, E. P. (1936). *The realm of the nebulae*. Yale University Press.",
            "objetivo": "Sistematizar la investigación extragaláctica de Mount Wilson y presentar formalmente la secuencia morfológica de galaxias mediante el célebre diagrama de diapasón (*tuning-fork diagram*), incorporando la clase hipotética de transición S0 (lenticulares).",
            "dominios_catalogos": "Observaciones fotográficas de galaxias cercanas y cúmulos en Mount Wilson (reflectores de 60 y 100 pulgadas).",
            "taxonomia_variables": "Secuencia de Hubble consolidada en formato de diapasón: Elípticas (E0–E7) → clase de transición S0 → bifurcación en Espirales Normales (Sa, Sb, Sc) y Espirales Barradas (SBa, SBb, SBc), más Irregulares (Irr).",
            "modelo_metodologia": "Monografía científica histórica basada en las Conferencias Silliman (Yale, 1935); síntesis visual y estadística de morfología, distancias y distribución extragaláctica.",
            "resultados_metricas": "Consagra el diagrama de diapasón de Hubble y postula la clase lenticular S0 como puente entre las elípticas (E7) y las espirales tempranas (Sa/SBa), sirviendo de estándar visual de la astronomía extragaláctica durante casi un siglo.",
            "limitaciones_brecha": "Obra impresa clásica sin PDF Gold OA editorial (registrada bajo Vía Complementaria PRISMA 2020; contenido taxonómico corroborado además en Hubble 1926 [GOLD-063], de Vaucouleurs 1963 [GOLD-064] y Nair & Abraham 2010).",
            "citas_utiles": "Obra fundacional obligatoria en Marco Histórico para atribuir correctamente el diagrama de diapasón (*tuning fork*) y la introducción formal de la clase S0.",
        },
        {
            "classic_id": "CLAS-002",
            "record_id": "REC-0541",
            "bibtex_key": "devaucouleurs1959classification",
            "filename_stem": "1959_deVaucouleurs_Handbuch_der_Physik",
            "entry_type": "incollection",
            "authors": "de Vaucouleurs, G.",
            "year": "1959",
            "title": "Classification and Morphology of External Galaxies",
            "publisher_or_container": "Handbuch der Physik (Vol. 53, pp. 275–310). Springer",
            "volume_pages": "53, 275--310",
            "doi": "10.1007/978-3-642-45932-0_7",
            "institutional_url": "https://ned.ipac.caltech.edu/level5/De_Vaucouleurs/De_Vaucouleurs_contents.html",
            "target_sections": "2.1 Marco histórico; 2.3 Base teórica",
            "apa7": "de Vaucouleurs, G. (1959). Classification and morphology of external galaxies. En S. Flügge (Ed.), *Handbuch der Physik* (Vol. 53, pp. 275–310). Springer. https://doi.org/10.1007/978-3-642-45932-0_7",
            "objetivo": "Formular el sistema revisado de clasificación morfológica tridimensional (sistema Hubble–de Vaucouleurs) que amplía el diapasón de Hubble con familias de barra, variedades de anillo y etapas tardías magallánicas.",
            "dominios_catalogos": "Síntesis taxonómica sobre placas fotográficas de observatorios de ambos hemisferios (Mount Wilson–Palomar, Mount Stromlo, Lick, Boyden); extractos y figuras oficiales alojados en NASA/IPAC NED Level 5.",
            "taxonomia_variables": "Sistema Hubble–de Vaucouleurs: volumen de clasificación con eje de etapas (E → S0⁻, S0°, S0⁺ → Sa, Sab, Sb, Sbc, Sc, Scd, Sd, Sdm, Sm → Im), familias (SA, SAB, SB), variedades internas (r, rs, s) y anillos externos (R).",
            "modelo_metodologia": "Capítulo de revisión enciclopédica (*Handbuch der Physik*, Vol. 53) que define las reglas morfológicas, notación simbólica y representación tridimensional del sistema revisado.",
            "resultados_metricas": "Establece la taxonomía Hubble–de Vaucouleurs adoptada posteriormente en de Vaucouleurs (1963) [GOLD-064], RC3 [CLAS-003], EFIGI [GOLD-047] y Nair & Abraham (2010), resolviendo la insuficiencia de las 3 categorías espirales originales de Hubble.",
            "limitaciones_brecha": "Capítulo de obra editorial (Springer) sin PDF Gold OA abierto; registrado bajo Vía Complementaria PRISMA 2020 y corroborado directamente a través de NASA/IPAC NED Level 5 y de Vaucouleurs (1963, ApJS) [GOLD-064].",
            "citas_utiles": "Fuente primaria del sistema Hubble–de Vaucouleurs (SA/SAB/SB, r/rs/s y secuencia ampliada S0–Sm–Im); citado explícitamente en de Vaucouleurs (1963, p. 31) y en los catálogos modernos de T-Type.",
        },
        {
            "classic_id": "CLAS-003",
            "record_id": "REC-0494",
            "bibtex_key": "devaucouleurs1991rc3",
            "filename_stem": "1991_deVaucouleurs_RC3_Catalog",
            "entry_type": "book",
            "authors": "de Vaucouleurs, G.; de Vaucouleurs, A.; Corwin, H. G., Jr.; Buta, R. J.; Paturel, G.; Fouqué, P.",
            "year": "1991",
            "title": "Third Reference Catalogue of Bright Galaxies (RC3)",
            "publisher_or_container": "Springer-Verlag",
            "volume_pages": "Vols. I–III",
            "doi": "",
            "institutional_url": "https://vizier.cds.unistra.fr/viz-bin/Cat?VII/155",
            "target_sections": "2.1 Marco histórico; 2.3 Base teórica; 4. Marco metodológico",
            "apa7": "de Vaucouleurs, G., de Vaucouleurs, A., Corwin, H. G., Jr., Buta, R. J., Paturel, G. y Fouqué, P. (1991). *Third reference catalogue of bright galaxies (RC3)* (Vols. 1–3). Springer-Verlag.",
            "objetivo": "Compilar el catálogo de referencia definitivo de 23 022 galaxias brillantes de todo el cielo, codificando de forma estándar la escala numérica de etapa morfológica revisada **T-Type** para análisis estadístico y computacional.",
            "dominios_catalogos": "23 022 galaxias brillantes (completo para D25 ≥ 1', B_T ≤ 15.5, v ≤ 15 000 km/s); tablas legibles por máquina y documentación oficial disponibles públicamente en CDS VizieR (Catálogo VII/155) y NASA HEASARC.",
            "taxonomia_variables": "Escala numérica **T-Type** estándar de Hubble–de Vaucouleurs: Elípticas (`T = −6` a `−4`, cE/E/E+), Lenticulares (`T = −3` a `−1`, S0⁻/S0°/S0+), Transición S0/a (`T = 0`), Espirales (`T = 1` Sa hasta `T = 9` Sm) e Irregulares Magallánicas/Compactas (`T = 10` Im, `T = 11` cI).",
            "modelo_metodologia": "Catálogo astronómico de referencia en tres volúmenes integrando morfología revisada, fotometría, diámetros isofotales y velocidades radiales, con codificación numérica reproducible para procesamiento computacional.",
            "resultados_metricas": "Establece la escala numérica continua/ordinal **T-Type** utilizada como verdad terreno (*ground truth*) y estándar de evaluación en los catálogos modernos de aprendizaje profundo (Nair & Abraham 2010, Baillard et al. 2011 EFIGI, Domínguez Sánchez et al. 2018 y 2022, Vázquez-Mata et al. 2025).",
            "limitaciones_brecha": "Obra impresa en 3 volúmenes (Springer-Verlag) sin PDF Gold OA editorial; registrada bajo Vía Complementaria PRISMA 2020 (con acceso abierto al catálogo oficial en CDS VizieR VII/155 y corroboración directa de la escala T-Type en Tabla 1 de Nair & Abraham 2010 y Baillard et al. 2011).",
            "citas_utiles": "Fuente canónica obligatoria para definir formalmente la escala numérica **T-Type** (`−6` a `+11`) mencionada en el título y variables del proyecto de tesis.",
        },
    ]

    clas_fields = [
        "classic_id",
        "bibtex_key",
        "record_id",
        "entry_type",
        "doi",
        "title",
        "authors",
        "year",
        "publisher_or_container",
        "prisma_track",
        "institutional_url",
        "target_sections",
        "ficha_path",
        "frozen_date",
    ]
    clas_rows = []
    for c in track_b_classics:
        ficha_rel = f"fichas-bibliograficas/{c['filename_stem']}.md"
        ficha_md = f"""# Ficha Bibliográfica (Obra Clásica Fundacional): `{c['bibtex_key']}`

## 1. Metadatos y Trazabilidad PRISMA 2020 (Vía Complementaria — Track B)

- **Classic ID / Record ID en `raw/`:** `{c['classic_id']}` / `{c['record_id']}` *(presente en `raw/nasa-ads/Q13`, excluido de Track A únicamente por formato libro/capítulo sin PDF Gold OA editorial)*
- **Clave BibTeX:** `{c['bibtex_key']}`
- **Tipo documental:** `{c['entry_type']}` (Obra clásica fundacional — Marco Histórico / Base Teórica)
- **Autor(es):** {c['authors']}
- **Año:** {c['year']}
- **Título:** {c['title']}
- **Editorial / Obra contenedora:** {c['publisher_or_container']}
- **DOI:** {f"https://doi.org/{c['doi']}" if c['doi'] else 'N/A'}
- **Referencia institucional verificable:** {c['institutional_url']}
- **PDF en `gold/pdfs/`:** No aplica (libro/capítulo clásico impreso; se preserva intacta la política de solo PDFs legales OA en `gold/pdfs/`)
- **Referencia APA 7.ª edición:**
  > {c['apa7']}

## 2. Propósito y Aporte Fundacional

{c['objetivo']}

## 3. Dominio, Taxonomía y Metodología

- **Dominio / Catálogo:** {c['dominios_catalogos']}
- **Taxonomía / Variables:** {c['taxonomia_variables']}
- **Enfoque / Formato:** {c['modelo_metodologia']}

## 4. Aporte Clave para la Taxonomía de la Tesis

{c['resultados_metricas']}

## 5. Nota Metodológica y Corroboración

{c['limitaciones_brecha']}

## 6. Utilidad para el Proyecto de Tesis

- **Sección(es) destino:** {c['target_sections']}
- **Uso recomendado:** {c['citas_utiles']}
"""
        (GOLD_DIR / ficha_rel).write_text(ficha_md, encoding="utf-8")
        clas_rows.append(
            {
                "classic_id": c["classic_id"],
                "bibtex_key": c["bibtex_key"],
                "record_id": c["record_id"],
                "entry_type": c["entry_type"],
                "doi": c["doi"],
                "title": c["title"],
                "authors": c["authors"],
                "year": c["year"],
                "publisher_or_container": c["publisher_or_container"],
                "prisma_track": "Track_B_Obra_Clasica_Fundacional",
                "institutional_url": c["institutional_url"],
                "target_sections": c["target_sections"],
                "ficha_path": ficha_rel,
                "frozen_date": FROZEN_DATE,
            }
        )

    with open(GOLD_DIR / "obras-clasicas-referencia.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=clas_fields)
        w.writeheader()
        w.writerows(clas_rows)

    # -------------------------------------------------------------------------
    # 3. Actualizar referencias.bib (64 Track A + 3 Track B = 67 entradas)
    # -------------------------------------------------------------------------
    bib_path = GOLD_DIR / "referencias.bib"
    bib_text = bib_path.read_text(encoding="utf-8")
    # Actualizar cabecera N = 62 -> N = 67 (64 PDFs + 3 clásicos)
    bib_text = bib_text.replace(
        "% Base bibliográfica congelada (Capa GOLD) — N = 62 fuentes verificadas",
        "% Base bibliográfica congelada (Capa GOLD) — N = 67 fuentes verificadas (64 con PDF + 3 libros clásicos)",
    )
    extra_bib = []
    if "@article{hubble1926extragalactic," not in bib_text:
        extra_bib.append(
            """@article{hubble1926extragalactic,
  author = {Hubble, E. P.},
  title = {{Extra-galactic Nebulae}},
  journal = {The Astrophysical Journal},
  year = {1926},
  volume = {64},
  pages = {321--369},
  doi = {10.1086/143018},
  note = {Gold ID: GOLD-063; Quartile: Q1; Axis: fundacional; File: pdfs/libros-y-fundamentos/1926_Hubble_Extragalactic_Nebulae.pdf}
}"""
        )
    if "@article{devaucouleurs1963revised," not in bib_text:
        extra_bib.append(
            """@article{devaucouleurs1963revised,
  author = {de Vaucouleurs, G.},
  title = {{Revised Classification of 1500 Bright Galaxies}},
  journal = {The Astrophysical Journal Supplement Series},
  year = {1963},
  volume = {8},
  pages = {31--97},
  doi = {10.1086/190084},
  note = {Gold ID: GOLD-064; Quartile: Q1; Axis: fundacional; File: pdfs/libros-y-fundamentos/1963_deVaucouleurs_Revised_Classification_1500.pdf}
}"""
        )

    track_b_bib_block = []
    if "@book{hubble1936realm," not in bib_text:
        track_b_bib_block.append(
            """% ==============================================================================
% PRISMA 2020 — Vía Complementaria (Track B): Obras Clásicas Fundacionales (Libros / Capítulos)
% ==============================================================================

@book{hubble1936realm,
  author = {Hubble, Edwin P.},
  title = {{The Realm of the Nebulae}},
  publisher = {Yale University Press},
  year = {1936},
  url = {https://ui.adsabs.harvard.edu/abs/1936rene.book.....H/abstract},
  note = {Classic ID: CLAS-001; PRISMA Track B (libro clásico fundacional sin PDF OA)}
}

@incollection{devaucouleurs1959classification,
  author = {de Vaucouleurs, G{\'e}rard},
  title = {{Classification and Morphology of External Galaxies}},
  booktitle = {Handbuch der Physik},
  editor = {Fl{\"u}gge, S.},
  volume = {53},
  pages = {275--310},
  publisher = {Springer},
  year = {1959},
  doi = {10.1007/978-3-642-45932-0_7},
  url = {https://ned.ipac.caltech.edu/level5/De_Vaucouleurs/De_Vaucouleurs_contents.html},
  note = {Classic ID: CLAS-002; PRISMA Track B (capítulo clásico fundacional)}
}

@book{devaucouleurs1991rc3,
  author = {de Vaucouleurs, G{\'e}rard and de Vaucouleurs, Antoinette and Corwin, Herold G., Jr. and Buta, Ronald J. and Paturel, Georges and Fouqu{\'e}, Pascal},
  title = {{Third Reference Catalogue of Bright Galaxies (RC3)}},
  publisher = {Springer-Verlag},
  year = {1991},
  url = {https://vizier.cds.unistra.fr/viz-bin/Cat?VII/155},
  note = {Classic ID: CLAS-003; PRISMA Track B (catálogo/libro clásico fundacional de escala T-Type)}
}"""
        )

    append_chunks = extra_bib + track_b_bib_block
    if append_chunks:
        bib_text = bib_text.rstrip() + "\n\n" + "\n\n".join(append_chunks) + "\n"
        bib_path.write_text(bib_text, encoding="utf-8")

    # -------------------------------------------------------------------------
    # 4. Actualizar matriz-estado-del-arte.md
    # -------------------------------------------------------------------------
    mat_path = GOLD_DIR / "matriz-estado-del-arte.md"
    mat_text = mat_path.read_text(encoding="utf-8")
    mat_text = mat_text.replace(
        "# Matriz de Estado del Arte y Antecedentes — Corpus Gold Congelado (`N = 62`)",
        "# Matriz de Estado del Arte y Antecedentes — Corpus Gold Congelado (`N = 64 PDFs + 3 Clásicos = 67`)",
    ).replace(
        "775 raw → 555 únicos → 323 bronze → 123 silver → 113 PDFs leídos a texto completo → 62 PDFs congelados en gold/",
        "775 raw → 555 únicos → 325 bronze → 125 silver → 115 PDFs leídos a texto completo → 64 PDFs congelados en gold/ (+ 3 obras clásicas fundacionales en libro/capítulo bajo Vía Complementaria PRISMA 2020)",
    ).replace(
        "`Q1 = 56`, `Q2 = 5`, `DOC_TECNICA_PR (JOSS Zoobot) = 1`",
        "`Q1 = 58`, `Q2 = 5`, `DOC_TECNICA_PR (JOSS Zoobot) = 1` (+ `3` libros/capítulos clásicos en Track B)",
    ).replace(
        "`fundacional (sin límite de año) = 29`",
        "`fundacional (sin límite de año) = 31` (+ `3` libros clásicos Track B)",
    ).replace(
        "`libros-y-fundamentos = 12`",
        "`libros-y-fundamentos = 14`",
    ).replace(
        "`fundacional = 8`",
        "`fundacional = 10`",
    ).replace(
        "## Matriz Consolidada (`GOLD-001` a `GOLD-062`)",
        "## 1. Matriz Consolidada — Vía Principal PRISMA con PDF Congelado (`GOLD-001` a `GOLD-064`)",
    )

    if "`GOLD-063`" not in mat_text:
        row63 = "| `GOLD-063` | [`hubble1926extragalactic`](fichas-bibliograficas/1926_Hubble_Extragalactic_Nebulae.md) | Hubble (1926) | `Q1` | Internacional | Establecer la secuencia morfológica descriptiva original de nebulosas extragalácticas (galaxias) y analizar sus relaciones estadísticas de luminosidad y tamaño. | 400 nebulosas extragalácticas brillantes (Holetschek / placas Mount Wilson 60\" y 100\"). | Secuencia de Hubble original: Elípticas E0–E7, Espirales Normales Sa–Sc, Espirales Barradas SBa–SBc e Irregulares. | Clasificación visual empírica sobre placas fotográficas y relación m_T = C − 5 log d. | ~97 % regulares en secuencia continua y ~3 % irregulares; fórmula estadística de distancia log D = 4.04 + 0.2 m_T (pp. 321–329). | Sin clase S0 ni subdivisiones de anillos/barras intermedias; esquema cualitativo dependiente de inclinación y profundidad fotográfica. | 2.1 Marco histórico; 2.3 Base teórica |"
        row64 = "| `GOLD-064` | [`devaucouleurs1963revised`](fichas-bibliograficas/1963_deVaucouleurs_Revised_Classification_1500.md) | de Vaucouleurs (1963) | `Q1` | Internacional | Aplicar y validar el sistema revisado Hubble–de Vaucouleurs sobre ~1 500 galaxias brillantes de ambos hemisferios, tabulando frecuencias y correlaciones entre esquemas. | ~1 500 galaxias (m < 14) en placas de Mount Wilson–Palomar, Mount Stromlo, Radcliffe, Lick Crossley y Harvard Boyden. | Sistema Hubble–de Vaucouleurs: E, S0⁻/S0°/S0⁺, Sa–Sm–Im; familias SA/SAB/SB; variedades r/rs/s y anillos (R). | Reclasificación visual multi-observatorio y análisis de correspondencia inter-sistema. | Catálogo homogéneo de ~1 500 galaxias (365 objetos típicos referenciados); demuestra que la certeza varía con escala de placa, tamaño e inclinación (pp. 31–32). | Subjetividad visual; propone explícitamente sustituir criterios cualitativos por medidas cuantitativas objetivas (p. 32). | 2.1 Marco histórico; 2.3 Base teórica; 1.1 Planteamiento |"
        track_b_md = """
## 2. Obras Clásicas Fundacionales — Vía Complementaria PRISMA 2020 (`CLAS-001` a `CLAS-003`, Libros / Capítulos sin PDF OA)

| Classic ID | Ficha / Clave BibTeX | Autor(es) y Año | Tipo | Editorial / Obra | Aporte Fundacional a la Tesis | Referencia Institucional | Sección Destino |
| :---: | :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| `CLAS-001` | [`hubble1936realm`](fichas-bibliograficas/1936_Hubble_Realm_of_the_Nebulae.md) | Hubble (1936) | Libro (`@book`) | Yale University Press | Consagra el diagrama de diapasón (*tuning fork*) e introduce la clase de transición lenticular **S0**. | [NASA ADS](https://ui.adsabs.harvard.edu/abs/1936rene.book.....H/abstract) | 2.1 Marco histórico; 2.3 Base teórica |
| `CLAS-002` | [`devaucouleurs1959classification`](fichas-bibliograficas/1959_deVaucouleurs_Handbuch_der_Physik.md) | de Vaucouleurs (1959) | Capítulo (`@incollection`) | *Handbuch der Physik*, Vol. 53, pp. 275–310 (Springer) | Formula el sistema tridimensional **Hubble–de Vaucouleurs** (familias SA/SAB/SB, variedades r/rs/s y etapas S0–Sm–Im). | [NASA/IPAC NED Level 5](https://ned.ipac.caltech.edu/level5/De_Vaucouleurs/De_Vaucouleurs_contents.html) | 2.1 Marco histórico; 2.3 Base teórica |
| `CLAS-003` | [`devaucouleurs1991rc3`](fichas-bibliograficas/1991_deVaucouleurs_RC3_Catalog.md) | de Vaucouleurs et al. (1991) | Libro/Catálogo (`@book`) | *Third Reference Catalogue of Bright Galaxies (RC3)* (Springer-Verlag) | Codifica el estándar numérico **T-Type** (`−6` a `+11`) sobre 23 022 galaxias, base directa de Nair & Abraham (2010), EFIGI y catálogos DL. | [CDS VizieR VII/155](https://vizier.cds.unistra.fr/viz-bin/Cat?VII/155) | 2.1 Marco histórico; 2.3 Base teórica; 4. Marco metodológico |
"""
        mat_text = mat_text.rstrip() + "\n" + row63 + "\n" + row64 + "\n" + track_b_md
        mat_path.write_text(mat_text, encoding="utf-8")

    print("=== INTEGRATION COMPLETE ===")
    print(f"Track A (corpus-congelado.csv): {len(corpus_rows)} PDFs congelados")
    print(f"Track B (obras-clasicas-referencia.csv): {len(clas_rows)} libros/capítulos clásicos")
    print(f"Total decisiones-gold.json: {len(decisions)}")
    print(f"Total fuentes en referencias.bib: {len(corpus_rows) + len(clas_rows)}")


if __name__ == "__main__":
    main()
