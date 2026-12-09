# Capa BRONZE — Deduplicación y Filtros Técnicos Objetivos

Contiene la consolidación normalizada de `raw/` tras aplicar únicamente **filtros objetivos y verificables** (sin cribado temático manual aún):

1. **Deduplicación** entre bases de datos (por `doi` normalizado y secundariamente por título normalizado + año).
2. **Revisión por pares (*peer-reviewed*):** conservar artículos de revistas o congresos revisados por pares; descartar preprints sin publicación verificada, editoriales, erratas y literatura gris.
3. **Cuartil de publicación:** conservar **Q1, Q2 o Q3** (Scimago SJR / JCR); descartar Q4 o sin cuartil *(salvo clásicos fundacionales etiquetados explícitamente como `fundacional`)*.
4. **Acceso abierto (*Open Access*):** conservar registros con PDF legalmente accesible (`Gold`, `Green`/`Postprint` con DOI publicado, `Hybrid`, `Bronze OA` o acceso institucional verificado); descartar cerrados inaccesibles.
5. **Sin PDFs:** Esta capa contiene únicamente tablas CSV normalizadas.

## Archivos de esta Capa

- [`registros-deduplicados.csv`](registros-deduplicados.csv): Todos los registros únicos consolidados desde `raw/` antes de aplicar filtros de calidad/OA.
- [`registros-bronze.csv`](registros-bronze.csv): Subconjunto aprobado que pasa a cribado de título y abstract en `../silver/`.
- [`descartados-bronze.csv`](descartados-bronze.csv): Registro auditable de cada artículo descartado y su motivo exacto.
