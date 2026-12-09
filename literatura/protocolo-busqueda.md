# Protocolo de Búsqueda y Selección de Literatura Blanca (Fase 1)

<!-- Definir y congelar estos criterios antes de iniciar la ingesta en raw/. -->

## 1. Pregunta Guía de la Revisión Previa

<!-- Alinear con el tema: desempeño de modelos de pesos abiertos (Zoobot) para clasificación morfológica de galaxias bajo la taxonomía Hubble / Hubble–de Vaucouleurs (T-Type) en distintos dominios observacionales (catálogos de imágenes astronómicas). -->

- **Eje 1 (Dominio astrofísico y taxonomía):** Clasificación morfológica de galaxias, secuencia de Hubble, sistema Hubble–de Vaucouleurs y escala numérica T-Type.
- **Eje 2 (Modelos de IA y pesos abiertos):** Aprendizaje profundo en morfología galáctica, modelos fundacionales / *transfer learning* y **Zoobot** (Walmsley et al.).
- **Eje 3 (Cambio de dominio / dominios observacionales):** *Domain shift* / generalización *cross-survey* / variación de desempeño entre catálogos astronómicos (p. ej., SDSS, DESI Legacy Surveys / DECaLS, HSC, Euclid, JWST, GZ2, Nair & Abraham, EFIGI, etc.).
- **Eje 4 (Métricas y evaluación cuantitativa):** Métricas de clasificación, calibración, incertidumbre y protocolos de evaluación descriptiva/comparativa entre catálogos.

## 2. Bases de Datos Seleccionadas

| Código | Base de Datos | Tipo de Cobertura | Carpeta en `raw/` | Estado |
| :--- | :--- | :--- | :--- | :---: |
| `OPENALEX` | OpenAlex | Multidisciplinaria abierta, metadatos completos, estado Open Access y DOIs *(reemplazo de Scopus)* | `raw/openalex/` | [x] Completada (`raw/`) |
| `WOS` | Web of Science (Core Collection) | Multidisciplinaria (JCR Q1–Q3) | `raw/wos/` | [x] Completada (`raw/`) |
| `ADS` | NASA Astrophysics Data System (ADS) | Astrofísica y astronomía (*MNRAS, ApJ, ApJS, A&A, AJ, PASP*) | `raw/nasa-ads/` | [x] Completada (`raw/`) |
| `IEEE` | IEEE Xplore | Ingeniería, computación y visión por computador | `raw/ieee/` | [x] Completada (`raw/`) |
| `SCIENCEDIRECT` | ScienceDirect | Ciencia, computación y astronomía (*Astronomy and Computing, Pattern Recognition, Neural Networks*) | `raw/otras-fuentes/` | [x] Completada (`raw/`) |
| `SCOPUS` | Scopus | Multidisciplinaria (SJR Q1–Q3) | `raw/scopus/` | [—] No usada (sin acceso; reemplazada por OpenAlex) |

> **Nota metodológica de cobertura:** Las 5 bases efectivamente consultadas en `raw/` son **OpenAlex, Web of Science, NASA ADS, IEEE Xplore y ScienceDirect** (19 archivos crudos; 775 registros totales). Scopus fue sustituido por OpenAlex por falta de acceso institucional, preservando la verificación posterior de cuartiles SJR/JCR Q1–Q3 en la capa `bronze/`.

## 3. Criterios de Elegibilidad por Capa

### Filtros Técnicos (`raw/` → `bronze/`)
- **Revisión por pares (*peer-reviewed*):** Obligatoria para artículos científicos (se descartan preprints sin publicación revisada por pares, literatura gris, editoriales, erratas y notas breves).
- **Cuartil de revista:** **Q1, Q2 o Q3** verificado en **Scimago SJR** y/o **Journal Citation Reports (JCR)** (se descartan revistas Q4 o sin cuartil, salvo textos clásicos fundacionales explícitamente etiquetados como `fundacional` para Marco Histórico o Metodología).
- **Acceso abierto (*Open Access*) / disponibilidad de texto completo:** Solo pasan a `bronze/` los documentos con PDF legalmente accesible (Gold OA, Green OA / versión aceptada o *postprint* con DOI publicado en revista Q1–Q3, Hybrid OA o acceso institucional verificado).
- **Deduplicación:** Por DOI normalizado (minúsculas, sin prefijo URL) y secundariamente por título normalizado + año.
- **Idiomas:** Inglés y español.
- **Ventana temporal:**
  - *Antecedentes directos (investigaciones recientes):* **2021–2026** (estricto para la sección `2.2. Investigaciones antecedentes relacionadas con el tema` y evaluación reciente del estado del arte).
  - *Obras fundacionales, clásicas y marco histórico / bases teóricas:* **Sin límite de año** (ej. Hubble 1926/1936, de Vaucouleurs 1959/1991, catálogos de referencia como GZ2, Nair & Abraham 2010, EFIGI, DESI Legacy Surveys, etc.), etiquetadas explícitamente como `fundacional` para diferenciarlas de los antecedentes 2021–2026.

## 4. Cadenas de Búsqueda Avanzada

Las ecuaciones exactas listas para copiar y pegar por base de datos y eje temático están documentadas en [`cadenas-busqueda.md`](cadenas-busqueda.md).

### Cribado por Título y Abstract (`bronze/` → `silver/`)
- **Criterios de inclusión temática:**
  1. Aborda clasificación morfológica de galaxias basada en Hubble, Hubble–de Vaucouleurs o T-Type; y/o
  2. Evalúa, propone o aplica modelos de aprendizaje profundo, *transfer learning*, modelos fundacionales o **Zoobot** sobre imágenes de galaxias; y/o
  3. Analiza generalización, *domain shift*, sesgos instrumentales o desempeño entre distintos catálogos/relevamientos observacionales; y/o
  4. Define los catálogos/datasets observacionales o métricas estándar empleadas en la tarea.
- **Criterios de exclusión temática:**
  1. Estudios exclusivamente de clasificación espectroscópica, radioastronomía o simulaciones cosmológicas sin vínculo con imágenes ópticas/infrarrojas o morfología Hubble/T-Type (salvo mención justificada).
  2. Artículos fuera de dominio (detección de exoplanetas, estrellas, asteroides, segmentación sin morfología).
  3. Duplicados conceptuales superados por una versión revisada más reciente del mismo estudio.

### Congelación de Corpus (`silver/` → `gold/`)
- Lectura de texto completo confirmando aporte concreto a alguna sección del Capítulo II (*Planteamiento, Marco histórico, Antecedentes, Base teórica o Marco metodológico*).
- Descarga del PDF verificado exclusivamente en `gold/pdfs/`, cálculo de hash/metadatos en `gold/corpus-congelado.csv`, ficha en `gold/fichas-bibliograficas/` y registro BibTeX en `gold/referencias.bib`.
