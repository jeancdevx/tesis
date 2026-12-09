# Resumen de Flujo y Trazabilidad PRISMA 2020 (Raw → Bronze → Silver → Gold)

> **Estado:** **FASE 1 COMPLETADA Y CONGELADA** (`2026-12-09`) — Corpus Gold definitivo congelado con **`67` fuentes verificadas**: **`64` artículos/documentación con PDF legal en `gold/pdfs/`** (Vía Principal PRISMA — Track A, `388.1 MB`, hashes SHA-256 verificados) + **`3` obras clásicas fundacionales en formato libro/capítulo** (Vía Complementaria PRISMA 2020 — Track B), acompañados de `67` fichas bibliográficas, matriz de estado del arte y `referencias.bib` sincronizado 1:1.

---

## 1. Vía Principal PRISMA 2020 — Track A (Bases de Datos · Artículos Arbitrados Q1–Q3 OA con PDF)

| Etapa / Capa | Descripción | Registros | Descartados en Etapa | Fuente de Verificación |
| :--- | :--- | :---: | :---: | :--- |
| **1. Identificación (`raw/`)** | Total de registros recuperados en 5 bases de datos (`Q01`–`Q19`: OpenAlex `260`, WoS `181`, NASA ADS `288`, IEEE `35`, ScienceDirect `11`) | `775` | — | [`registro-busquedas.md`](registro-busquedas.md) |
| **2. Deduplicación (`bronze/`)** | Registros únicos tras fusionar duplicados por DOI (`138`) y título normalizado (`82`) | `555` | `220` | [`bronze/registros-deduplicados.csv`](bronze/registros-deduplicados.csv) |
| **3. Elegibilidad técnica (`bronze/`)** | Registros revisados por pares + Q1–Q3 SJR/JCR (`285` Q1, `39` Q2, `1` doc. técnica arbitrada JOSS Zoobot) + Open Access *(incluye corrección auditada de 2 falsos negativos de OpenAlex para Hubble 1926 `ApJ` y de Vaucouleurs 1963 `ApJS` con PDF legal en NASA ADS)* | `325` | `230` | [`bronze/registros-bronze.csv`](bronze/registros-bronze.csv) |
| **4. Cribado título/abstract (`silver/`)** | Registros pertinentes tras cribado intelectual por título y abstract (`65` prioridad **alta**, `60` prioridad **media**) | `125` | `200` | [`silver/registros-silver.csv`](silver/registros-silver.csv) |
| **5. Recuperación de texto completo** | PDFs Open Access descargados legalmente y validados (`%PDF-` + `pdfinfo` + `pdftotext` íntegro) | `115` | `10` | [`gold/descartados-gold.csv`](gold/descartados-gold.csv) |
| **6. Corpus congelado Track A (`gold/`)** | **Artículos y documentación técnica congelados** tras evaluación a texto completo (PDFs exclusivamente en `gold/pdfs/`) | **`64`** | `51` | [`gold/corpus-congelado.csv`](gold/corpus-congelado.csv) |

*(Comprobación exacta de balance Track A: `775 - 220 = 555`; `555 - 230 = 325`; `325 - 200 = 125`; `125 - 10 - 51 = 64`.)*

---

## 2. Vía Complementaria PRISMA 2020 — Track B (Obras Clásicas Fundacionales en Libro / Capítulo)

Conforme a la estructura de doble vía de **PRISMA 2020** (*Identification of studies via other methods / classical foundational reference works*) y al Capítulo 4 de Hernández-Sampieri y Mendoza (2018), se incorporan por vía trazable separada **3 obras clásicas fundacionales en formato libro/capítulo** que ya figuraban en `raw/nasa-ads/Q13` pero fueron excluidas del Track A únicamente por su formato de libro impreso/capítulo editorial sin PDF Gold OA (preservando intacta la regla de almacenar **solo PDFs legales verificados** en `gold/pdfs/`):

| Classic ID | Record ID (`raw/Q13`) | Obra Fundacional | Motivo de Separación de Track A | Verificación Institucional |
| :---: | :---: | :--- | :--- | :--- |
| **`CLAS-001`** | `REC-0544` | **Hubble, E. P. (1936).** *The Realm of the Nebulae*. Yale University Press. | Libro impreso (`@book`), sin PDF Gold OA editorial | [NASA ADS](https://ui.adsabs.harvard.edu/abs/1936rene.book.....H/abstract) |
| **`CLAS-002`** | `REC-0541` | **de Vaucouleurs, G. (1959).** *Classification and Morphology of External Galaxies*. *Handbuch der Physik*, Vol. 53, pp. 275–310. Springer. | Capítulo de enciclopedia (`@incollection`), sin PDF Gold OA editorial | [NASA/IPAC NED Level 5](https://ned.ipac.caltech.edu/level5/De_Vaucouleurs/De_Vaucouleurs_contents.html) |
| **`CLAS-003`** | `REC-0494` | **de Vaucouleurs, G. et al. (1991).** *Third Reference Catalogue of Bright Galaxies (RC3)*. Springer-Verlag. | Libro/catálogo impreso en 3 vols. (`@book`), sin PDF Gold OA editorial | [CDS VizieR VII/155](https://vizier.cds.unistra.fr/viz-bin/Cat?VII/155) |

- **Inventario Track B:** [`gold/obras-clasicas-referencia.csv`](gold/obras-clasicas-referencia.csv) (`3` obras con sus fichas y entradas `@book`/`@incollection` en [`gold/referencias.bib`](gold/referencias.bib)).
- **Total consolidado de literatura blanca congelada en `gold/`:** **`64` (Track A con PDF) + `3` (Track B libros clásicos) = `67` fuentes verificadas**.

---

## 3. Desglose de Descartes por Motivo (Track A)

### Capa Bronze (`raw` → `bronze`: `220` duplicados + `230` descartes técnicos = `450` en `descartados-bronze.csv`)
| Motivo de Descarte (`rejection_reason`) | Cantidad |
| :--- | :---: |
| Duplicado (`duplicado_doi_match`: `138`, `duplicado_title_match`: `82`) | `220` |
| Sin acceso abierto (`no_open_access`) *(incluye `REC-0544` y `REC-0494`, promovidos luego por Track B como libros clásicos)* | `142` |
| Sin revista/venue verificable en exportación OpenAlex (`sin_revista_verificable`) | `57` |
| Conferencia o revista sin cuartil SJR Q1–Q3 (`sin_cuartil_SJR_Q1_Q3`) | `14` |
| No revisado por pares / tipo editorial no artículo (`no_revisado_por_pares`) *(incluye `REC-0541` libro/enciclopedia, promovido por Track B)* | `11` |
| Fuera de cuartil permitido — revistas Q4 (`fuera_de_cuartil_Q4`) | `4` |
| Ventana temporal fuera de protocolo para cohorte 2021–2026 (`fuera_de_ventana_temporal`) | `1` |
| Idioma fuera de protocolo (`idioma_fuera_de_protocolo`) | `1` |

### Capa Silver (`bronze` → `silver`: `200` descartes temáticos en `descartados-silver.csv`)
| Código de Exclusión | Descripción | Cantidad |
| :--- | :--- | :---: |
| `EXC_ASTRO_NO_MORFOLOGIA` | Astrofísica sin clasificación morfológica de galaxias (photo-z, lentes, cúmulos SZ, espectros, estrellas, supernovas, etc.) | `94` |
| `EXC_USO_TANGENCIAL` | Usa un catálogo morfológico existente solo como covariable astrofísica sin evaluar modelos ni taxonomía | `61` |
| `EXC_RADIO_O_SIMULACION_PURA` | Solo radio-galaxias (FRI/FRII) o simulaciones puras sin vínculo con morfología óptica/NIR ni transferencia cross-domain | `24` |
| `EXC_FUERA_DOMINIO` | Fuera de astrofísica/galaxias (biología, medicina, materiales, ciencias marinas, asteroides, etc.) | `21` |

### Capa Gold (`silver` → `gold`: `10` sin descarga OA automática + `51` rechazos a texto completo = `61` en `descartados-gold.csv`)
| Código de Exclusión | Descripción | Cantidad |
| :--- | :--- | :---: |
| `EXC_FT_TAREA_SECUNDARIA_NO_HUBBLE` | Texto completo enfocado en tarea secundaria (solo fusiones, barras, anillos, lentes o anomalías) sin aporte directo a morfología Hubble/T-Type multi-dominio | `16` |
| `EXC_FT_UNICO_DOMINIO_SIN_APORTE` | Arquitectura estándar evaluada en un único dataset sin Zoobot, sin taxonomía Hubble/T-Type ni análisis inter-dominio | `16` |
| `EXC_FT_REDUNDANTE_SOLAPADO` | Solapado o superado por una versión más reciente/completa ya congelada en Gold | `12` |
| `EXC_PDF_NO_DISPONIBLE_AUTO` | PDF no obtenible automáticamente vía repositorios OA abiertos (listados con DOI en `gold/descartados-gold.csv`) | `10` |
| `EXC_FT_ALCANCE_INSUFICIENTE` | Alcance metodológico insuficiente o tipo documental no elegible detectado en texto completo | `7` |

---

## 4. Radiografía del Corpus Congelado en Gold (`64` PDFs Track A + `3` Clásicos Track B = `67`)

- **Calidad científica en Track A (`N = 64` con PDF verificado):**
  - **`Q1`:** **`58`** (`90.6 %`)
  - **`Q2`:** **`5`** (`7.8 %`)
  - **`DOC_TECNICA_PR` (Walmsley et al., 2023, *JOSS*):** **`1`** (`1.6 %`)
  - *(0 artículos Q3, 0 Q4, 0 preprints sin arbitraje).*
- **Obras clásicas fundacionales en Track B (`N = 3` libros/capítulos):** Hubble (1936), de Vaucouleurs (1959) y de Vaucouleurs et al. (1991, RC3).
- **Distribución temporal total (`N = 67`):**
  - **Antecedentes recientes (`2021–2026`):** **`44`** artículos Q1/Q2 + JOSS (`2021`: 4, `2022`: 4, `2023`: 6, `2024`: 8, `2025`: 5, `2026`: 17)
  - **Obras fundacionales y pilares previos (`1926–2020`):** **`23`** (`14` artículos/pilares `1926–2015` con PDF + `6` pilares modernos `2017–2020` con PDF + `3` libros/capítulos clásicos `1936/1959/1991`)
- **Distribución física de PDFs en `gold/pdfs/` (`64` PDFs, `388.1 MB`, 0 PDFs en otras capas):**
  - `gold/pdfs/articulos/`: `49` PDFs
  - `gold/pdfs/libros-y-fundamentos/`: `14` PDFs *(incluye Hubble 1926 y de Vaucouleurs 1963)*
  - `gold/pdfs/documentacion-tecnica/`: `1` PDF *(Zoobot JOSS 2023)*
- **Entregables congelados listos para Fase 2:**
  - [`gold/corpus-congelado.csv`](gold/corpus-congelado.csv) (`64` filas Track A con SHA-256)
  - [`gold/obras-clasicas-referencia.csv`](gold/obras-clasicas-referencia.csv) (`3` filas Track B)
  - [`gold/matriz-estado-del-arte.md`](gold/matriz-estado-del-arte.md) (`64 + 3 = 67` fuentes sintetizadas)
  - [`gold/referencias.bib`](gold/referencias.bib) (`67` entradas BibTeX)
  - `gold/fichas-bibliograficas/` (`67` fichas individuales + `_plantilla-ficha.md`)
