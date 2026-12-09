# Cadenas de Búsqueda Avanzada (*Advanced Queries*) — Fase 1

Ecuaciones exactas listas para **copiar y pegar** en cada base de datos científica. Están divididas en **4 bloques complementarios** para evitar tanto el exceso de ruido como la pérdida de artículos clave:

- **Bloque A (`2021–2026`):** Antecedentes directos sobre **Zoobot**, modelos fundacionales y *transfer learning* en morfología de galaxias.
- **Bloque B (`2021–2026`):** **Cambio de dominio (*domain shift*)**, generalización *cross-survey* y variación de desempeño entre distintos dominios observacionales / catálogos.
- **Bloque C (`2021–2026`):** Clasificación morfológica cuantitativa basada en **taxonomía de Hubble / Hubble–de Vaucouleurs / T-Type** con aprendizaje profundo.
- **Bloque F (`Sin límite de año`):** **Obras fundacionales y clásicas** (taxonomía original, catálogos de referencia y trabajos seminales del estado del arte).

> **Regla del Data Lake (`raw/` → `bronze/`):** No apliques el filtro *Open Access* ni de cuartil directamente en la búsqueda cruda (salvo `property:refereed` en NASA ADS para evitar preprints sin revisión). Exporta el resultado **completo** a `literatura/raw/<base>/` para poder auditar y contabilizar exactamente cuántos registros se descartan en `bronze/` por duplicado, no OA o fuera de Q1–Q3.

---

## 1. OPENALEX (Prioridad Alta — Reemplazo metodológico de Scopus)

> **Nota metodológica:** **Scopus** no fue utilizado por restricción de acceso institucional y se sustituyó por **OpenAlex**, conservando las mismas ecuaciones lógicas adaptadas a su sintaxis de búsqueda avanzada. La verificación de cuartiles **Q1–Q3 (Scimago SJR / JCR)** se mantiene intacta en la capa `bronze/`. Las 4 cadenas exactas ejecutadas también se preservan literalmente en [`raw/openalex/cadena.txt`](raw/openalex/cadena.txt).

- **Dónde pegar:** `https://openalex.org/` → barra de búsqueda / constructor de consultas (*Works*).
- **Exportación utilizada:** **Export → CSV** (metadatos bibliográficos, DOI, estado Open Access, citas y fuente).
- **Destino en Data Lake:** `literatura/raw/openalex/` *(la carpeta `literatura/raw/scopus/` queda sin uso).*

### `OPENALEX-A` — Zoobot, modelos fundacionales y *transfer learning* (2021–2026)
```text
get works from 2021–2026 about ((stemmed "galaxy morphology" OR stemmed "galaxy morphological classification" OR stemmed "morphological classification of galaxies" OR galaxies) AND (Zoobot OR "foundation model*" OR pretrained OR pre-trained OR stemmed "transfer learning" OR fine-tuning OR stemmed "Galaxy Zoo") AND (stemmed "deep learning" OR "convolutional neural network*" OR "vision transformer*" OR stemmed "machine learning")) where type is ([article](article) or [conference-paper](conference-paper)) and language is ([English](en) or [Spanish](es)), most cited first
```
*(Ordenado por **most cited first**; exportados los **top 100** más citados).*
- **Archivo en `raw/`:** `2026-12-09_Q01_openalex_bloqueA_zoobot_tl.csv`

### `OPENALEX-B` — *Domain shift* y múltiples dominios observacionales / catálogos (2021–2026)
```text
get works from 2021–2026 about ((stemmed "galaxy morphology" OR stemmed "galaxy morphological classification" OR stemmed "morphological classification of galaxies") AND (stemmed "domain shift" OR stemmed "domain adaptation" OR cross-survey OR cross-domain OR out-of-distribution OR generalization OR "observational domain*" OR stemmed "different surveys" OR stemmed "multiple surveys") AND (stemmed "deep learning" OR "neural network*" OR stemmed "machine learning" OR Zoobot OR CNN OR transformer*)) where type is ([article](article) or [conference-paper](conference-paper)) and language is ([English](en) or [Spanish](es))
```
- **Archivo en `raw/`:** `2026-12-09_Q02_openalex_bloqueB_domain_shift.csv`

### `OPENALEX-C` — Taxonomía de Hubble / Hubble–de Vaucouleurs / T-Type + Deep Learning (2021–2026)
```text
get works from 2021–2026 about ((stemmed "galaxy morphology" OR stemmed "morphological classification") AND (stemmed "Hubble sequence" OR stemmed "Hubble taxonomy" OR stemmed "Hubble-de Vaucouleurs" OR stemmed "de Vaucouleurs" OR T-Type OR T-types OR "Hubble type*") AND (stemmed "deep learning" OR "convolutional neural network*" OR "vision transformer*" OR "neural network*" OR Zoobot)) where type is ([article](article) or [conference-paper](conference-paper)) and language is ([English](en) or [Spanish](es))
```
- **Archivo en `raw/`:** `2026-12-09_Q03_openalex_bloqueC_hubble_ttype.csv`

### `OPENALEX-F` — Obras fundacionales / clásicas y catálogos base (Sin límite de año)
```text
get works about ((stemmed "Hubble sequence" OR stemmed "Hubble-de Vaucouleurs" OR stemmed "morphological classification of galaxies" OR stemmed "Galaxy Zoo" OR T-Type) AND (catalog* OR taxonomy OR benchmark OR EFIGI OR DECaLS OR SDSS OR stemmed "Nair and Abraham" OR stemmed "Domínguez Sánchez")) where type is ([article](article) or [review](review)) and language is ([English](en) or [Spanish](es)), most cited first
```
*(Ordenado por **most cited first**; exportados los **top 100** más citados).*
- **Archivo en `raw/`:** `2026-12-09_Q04_openalex_bloqueF_fundacionales.csv`

---

## 2. WEB OF SCIENCE — Core Collection (Prioridad Alta — Autoridad JCR Q1–Q3)

- **Dónde pegar:** `Web of Science Core Collection` → **Advanced Search** (*Query Builder*).
- **Exportación utilizada:** **Export → RIS (other reference software)** (Record Content: **Full Record**; archivos `.ris`).
- **Destino en Data Lake:** `literatura/raw/wos/`

### `WOS-A` — Zoobot, modelos fundacionales y *transfer learning* (2021–2026)
```text
TS=(("galaxy morphology" OR "galaxy morphological classification" OR "morphological classification of galaxies") AND ("Zoobot" OR "foundation model*" OR "pre-trained" OR "pretrained" OR "transfer learning" OR "fine-tuning" OR "Galaxy Zoo") AND ("deep learning" OR "convolutional neural network*" OR "vision transformer*" OR "machine learning")) AND PY=(2021-2026) AND DT=(Article OR Proceedings Paper) AND LA=(English OR Spanish)
```
- **Archivo en `raw/`:** `2026-12-09_Q05_wos_bloqueA_zoobot_tl.ris`

### `WOS-B` — *Domain shift* y múltiples dominios observacionales / catálogos (2021–2026)
```text
TS=(("galaxy morphology" OR "galaxy morphological classification" OR "morphological classification of galaxies") AND ("domain shift" OR "domain adaptation" OR "cross-survey" OR "cross-domain" OR "out-of-distribution" OR "generalization" OR "observational domain*" OR "multiple surveys") AND ("deep learning" OR "neural network*" OR "machine learning" OR "Zoobot" OR "CNN" OR "transformer*")) AND PY=(2021-2026) AND DT=(Article OR Proceedings Paper) AND LA=(English OR Spanish)
```
- **Archivo en `raw/`:** `2026-12-09_Q06_wos_bloqueB_domain_shift.ris`

### `WOS-C` — Taxonomía de Hubble / Hubble–de Vaucouleurs / T-Type + Deep Learning (2021–2026)
```text
TS=(("galaxy morphology" OR "morphological classification") AND ("Hubble sequence" OR "Hubble taxonomy" OR "Hubble-de Vaucouleurs" OR "de Vaucouleurs" OR "T-Type" OR "T-types" OR "Hubble type*") AND ("deep learning" OR "convolutional neural network*" OR "vision transformer*" OR "neural network*" OR "Zoobot")) AND PY=(2021-2026) AND DT=(Article OR Proceedings Paper) AND LA=(English OR Spanish)
```
- **Archivo en `raw/`:** `2026-12-09_Q07_wos_bloqueC_hubble_ttype.ris`

### `WOS-F` — Obras fundacionales / clásicas y catálogos base (Sin límite de año)
```text
TS=(("Hubble sequence" OR "Hubble-de Vaucouleurs" OR "morphological classification of galaxies" OR "Galaxy Zoo" OR "T-Type") AND ("catalog*" OR "taxonomy" OR "EFIGI" OR "DECaLS" OR "SDSS" OR "Nair" OR "Dominguez Sanchez")) AND DT=(Article OR Review) AND LA=(English OR Spanish)
```
*(Sugerencia en WoS para `WOS-F`: ordenar por **Citations: highest first** y exportar los **top 100**).*
- **Archivo en `raw/`:** `2026-12-09_Q08_wos_bloqueF_fundacionales.ris`

---

## 3. NASA ADS — Astrophysics Data System (Prioridad Crítica para Astroinformática)

> **Por qué es imprescindible:** NASA ADS indexa prácticamente el 100 % de revistas Q1–Q2 de astrofísica (*MNRAS, ApJ, ApJS, A&A, AJ, PASP, JOSS*) donde se publican **Zoobot** (Walmsley et al.), Galaxy Zoo y los estudios sobre catálogos (SDSS, DECaLS/DESI, HSC, Euclid, JWST).

- **Dónde pegar:** `https://ui.adsabs.harvard.edu/` → barra de búsqueda principal (acepta sintaxis avanzada directamente).
- **Exportación recomendada:** En resultados → **Export → Custom format** o **BibTeX** (también soporta **CSV** desde *Export Citation* / API). Para mayor riqueza de campos (DOI, abstract, bibcode, revista, citas), exportar en **BibTeX** o **JSON/CSV**.
- **Nota de filtro:** Se incluye `property:refereed` porque en ADS conviven preprints de arXiv sin arbitraje con artículos revisados por pares; así `raw/` solo recibe literatura blanca arbitrada.
- **Destino en Data Lake:** `literatura/raw/nasa-ads/`

### `ADS-A` — Zoobot, modelos fundacionales y *transfer learning* (2021–2026)
```text
abs:("galaxy morphology" OR "morphological classification") AND abs:("Zoobot" OR "foundation model" OR "pretrained" OR "pre-trained" OR "transfer learning" OR "fine-tuning" OR "Galaxy Zoo") AND abs:("deep learning" OR "neural network" OR "vision transformer" OR "convolutional") year:2021-2026 property:refereed doctype:article
```
- **Archivo sugerido:** `2026-12-09_Q09_nasa-ads_bloqueA_zoobot_tl.bib`

### `ADS-B` — *Domain shift* y múltiples dominios observacionales / catálogos (2021–2026)
```text
abs:("galaxy morphology" OR "morphological classification") AND abs:("domain shift" OR "domain adaptation" OR "cross-survey" OR "cross-domain" OR "generalization" OR "observational domain" OR "out-of-distribution" OR ("SDSS" AND ("DECaLS" OR "DESI" OR "HSC" OR "Euclid" OR "JWST"))) AND abs:("deep learning" OR "neural network" OR "machine learning" OR "Zoobot") year:2021-2026 property:refereed doctype:article
```
- **Archivo sugerido:** `2026-12-09_Q10_nasa-ads_bloqueB_domain_shift.bib`

### `ADS-C` — Taxonomía de Hubble / Hubble–de Vaucouleurs / T-Type + Deep Learning (2021–2026)
```text
abs:("galaxy morphology" OR "morphological classification") AND abs:("Hubble sequence" OR "Hubble taxonomy" OR "Hubble-de Vaucouleurs" OR "de Vaucouleurs" OR "T-Type" OR "T-types" OR "Hubble type") AND abs:("deep learning" OR "neural network" OR "convolutional" OR "vision transformer" OR "Zoobot") year:2021-2026 property:refereed doctype:article
```
- **Archivo sugerido:** `2026-12-09_Q11_nasa-ads_bloqueC_hubble_ttype.bib`

### `ADS-F1` — Rastreo directo de la familia Zoobot (sin restricción de año / cobertura total)
```text
full:"Zoobot" AND abs:("galaxy" OR "galaxies" OR "morphology") property:refereed
```
- **Archivo sugerido:** `2026-12-09_Q12_nasa-ads_bloqueF_zoobot_all.bib`

### `ADS-F2` — Clásicos fundacionales de taxonomía morfológica y catálogos de referencia (Sin límite de año)
```text
(author:"^Hubble, E." year:1926-1936 abs:"nebulae") OR (author:"^de Vaucouleurs, G." year:1959-1991 abs:("classification" OR "galaxies")) OR (abs:("Galaxy Zoo" OR "EFIGI" OR "T-Type" OR "morphological classification of galaxies") AND abs:("catalog" OR "catalogue") property:refereed)
```
*(Sugerencia en ADS para `ADS-F2`: ordenar por **Citation Count (High to Low)** y exportar los **top 80–100**).*
- **Archivo sugerido:** `2026-12-09_Q13_nasa-ads_bloqueF_clasicos_catalogos.bib`

---

## 4. IEEE XPLORE (Prioridad Media-Alta — Visión por Computador, Transfer Learning y Domain Shift)

- **Dónde pegar:** `IEEE Xplore` → *Advanced Search* → pestaña **Command Search**.
- **Filtros en la interfaz (después de ejecutar):**
  - *Year:* **`2021` – `2026`**
  - *Content Type:* marcar **Journals** y **Conferences** (revisados por pares).
- **Exportación recomendada:** **Export → Search Results (CSV)** (permite hasta 2 000 registros con DOI, título, autores, año, abstract y publicación).
- **Nota técnica:** Todas las queries respetan estrictamente el límite de IEEE Xplore (<40 términos y <7 comodines `*`).
- **Destino en Data Lake:** `literatura/raw/ieee/`

### `IEEE-A` — Morfología de galaxias + *transfer learning* / modelos preentrenados / Zoobot
```text
("All Metadata":"galaxy morphology" OR "All Metadata":"galaxy morphological classification" OR "All Metadata":"galaxy classification") AND ("All Metadata":"Zoobot" OR "All Metadata":"transfer learning" OR "All Metadata":"foundation model" OR "All Metadata":"pre-trained" OR "All Metadata":"Galaxy Zoo")
```
- **Archivo sugerido:** `2026-12-09_Q14_ieee_bloqueA_zoobot_tl.csv`

### `IEEE-B` — Morfología de galaxias + *domain shift* / *domain adaptation* / generalización
```text
("All Metadata":"galaxy morphology" OR "All Metadata":"galaxy classification") AND ("All Metadata":"domain shift" OR "All Metadata":"domain adaptation" OR "All Metadata":"cross-domain" OR "All Metadata":"generalization" OR "All Metadata":"out-of-distribution")
```
- **Archivo sugerido:** `2026-12-09_Q15_ieee_bloqueB_domain_shift.csv`

### `IEEE-C` — Morfología de galaxias + taxonomía de Hubble / T-Type + Deep Learning
```text
("All Metadata":"galaxy morphology" OR "All Metadata":"galaxy classification") AND ("All Metadata":"Hubble" OR "All Metadata":"de Vaucouleurs" OR "All Metadata":"T-Type") AND ("All Metadata":"deep learning" OR "All Metadata":"convolutional neural network" OR "All Metadata":"vision transformer")
```
- **Archivo sugerido:** `2026-12-09_Q16_ieee_bloqueC_hubble_ttype.csv`

---

## 5. SCIENCEDIRECT (Prioridad Media — *Astronomy and Computing*, *Pattern Recognition*, *Neural Networks*)

- **Dónde pegar:** `https://www.sciencedirect.com/search` → **Advanced search** → campo **Title, abstract or author-specified keywords**.
- **Filtros en la interfaz:**
  - *Years:* **`2021-2026`**
  - *Article type:* **Research articles** y **Review articles**.
- **Exportación recomendada:** Seleccionar resultados → **Export → Export citation to BibTeX** (o RIS).
- **Nota técnica:** ScienceDirect permite **máximo 8 operadores booleanos (`AND`/`OR`) por campo** y **NO admite comodines (`*`)**. Las tres ecuaciones siguientes cumplen exactamente ese límite.
- **Destino en Data Lake:** `literatura/raw/otras-fuentes/`

### `SD-A` — Zoobot / *transfer learning* / modelos fundacionales (≤ 8 operadores)
```text
("galaxy morphology" OR "morphological classification") AND ("Zoobot" OR "transfer learning" OR "foundation model" OR "Galaxy Zoo") AND "deep learning"
```
- **Archivo sugerido:** `2026-12-09_Q17_sciencedirect_bloqueA_zoobot_tl.bib`

### `SD-B` — *Domain shift* / *domain adaptation* / generalización *cross-survey* (≤ 8 operadores)
```text
("galaxy morphology" OR "morphological classification") AND ("domain shift" OR "domain adaptation" OR "cross-survey" OR "generalization") AND ("deep learning" OR "neural network")
```
- **Archivo sugerido:** `2026-12-09_Q18_sciencedirect_bloqueB_domain_shift.bib`

### `SD-C` — Taxonomía de Hubble / de Vaucouleurs / T-Type (≤ 8 operadores)
```text
("galaxy morphology" OR "morphological classification") AND ("Hubble sequence" OR "de Vaucouleurs" OR "T-Type") AND ("deep learning" OR "convolutional neural network")
```
- **Archivo sugerido:** `2026-12-09_Q19_sciencedirect_bloqueC_hubble_ttype.bib`

---

## 6. Checklist Operativo para Ingresar Archivos en `raw/`

1. Ejecuta cada query en su plataforma y **no filtres manualmente** dentro del archivo exportado.
2. Guarda el archivo en la subcarpeta correspondiente de `literatura/raw/` usando el nombre sugerido (`AAAA-MM-DD_QNN_<base>_<bloque>.<ext>`).
3. Anota la fecha, la query y el número exacto de resultados crudos en [`registro-busquedas.md`](registro-busquedas.md).
4. Una vez depositados los archivos en `literatura/raw/`, podemos ejecutar un script en Python para:
   - Unificar y deduplicar todos los `.csv` / `.ris` / `.bib` → `bronze/registros-deduplicados.csv`.
   - Enriquecer y verificar **revisión por pares + cuartil Q1–Q3 (SJR/JCR) + Open Access** → `bronze/registros-bronze.csv` y `bronze/descartados-bronze.csv`.
   - Preparar la tabla de cribado título + abstract → `silver/`.
