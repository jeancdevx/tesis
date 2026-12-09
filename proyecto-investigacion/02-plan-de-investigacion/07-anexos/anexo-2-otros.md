### Anexo 2. Otros — Síntesis del flujo PRISMA 2020 de selección de literatura blanca

Con el fin de documentar la rigurosidad, transparencia y trazabilidad de la revisión sistemática previa de literatura blanca sobre la cual se sustenta el proyecto de investigación (literatura revisada por pares de acceso abierto en cuartiles Q1–Q3 más obras clásicas fundacionales), la Tabla A3 resume el flujo consolidado bajo el esquema de doble vía **PRISMA 2020** (*Track A*: artículos arbitrados de bases de datos con PDF congelado; *Track B*: libros y capítulos clásicos fundacionales sin PDF Gold OA editorial).

**Tabla A3**

*Resumen cuantitativo del flujo PRISMA 2020 de identificación, cribado y congelación de literatura blanca*

| Etapa del flujo PRISMA 2020 | Descripción operativa | Registros retenidos | Registros descartados |
| :--- | :--- | :---: | :---: |
| **Track A — 1. Identificación (`raw/`)** | Búsqueda estructurada en 5 bases científicas (OpenAlex: 260; Web of Science: 181; NASA ADS: 288; IEEE Xplore: 35; ScienceDirect: 11; 19 consultas `Q01`–`Q19`) | 775 | — |
| **Track A — 2. Deduplicación (`bronze/`)** | Fusión de registros duplicados por DOI normalizado (138) y título normalizado (82) | 555 | 220 |
| **Track A — 3. Elegibilidad técnica (`bronze/`)** | Filtros objetivos: revisión por pares, cuartil SCImago SJR/JCR Q1–Q3 (285 Q1, 39 Q2 y 1 doc. técnica arbitrada JOSS) y acceso abierto (Open Access) | 325 | 230 |
| **Track A — 4. Cribado título y abstract (`silver/`)** | Evaluación semántica contra los ejes de taxonomía Hubble/T-Type, Zoobot y desplazamiento de dominio (65 prioridad alta, 60 media) | 125 | 200 |
| **Track A — 5. Recuperación de texto completo** | Descarga legal de PDFs Open Access validados (`%PDF-`, `pdfinfo` y extracción íntegra) | 115 | 10 |
| **Track A — 6. Corpus congelado con PDF (`gold/`)** | Evaluación a texto completo: 58 artículos Q1, 5 artículos Q2 y 1 documentación técnica arbitrada de Zoobot (*JOSS*), almacenados exclusivamente en `gold/pdfs/` | **64** | 51 |
| **Track B — Vía complementaria (obras clásicas)** | Libros y capítulos fundacionales presentes en `raw/Q13` sin PDF Gold OA editorial: Hubble (1936), de Vaucouleurs (1959) y de Vaucouleurs et al. (1991, RC3) | **3** | — |
| **Total literatura blanca congelada (`gold/`)** | **Corpus maestro congelado (`44` estudios `2021–2026` y `23` obras fundacionales/pilares `1926–2020`)** | **67** | — |

*Nota.* El inventario íntegro con hashes SHA-256, fichas bibliográficas individuales y registros de exclusión auditable se conserva en el repositorio del proyecto (`literatura/gold/` y `literatura/resumen-prisma.md`).
