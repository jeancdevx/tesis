# Data Lake de Literatura Blanca (Arquitectura Medallón)

Repositorio estructurado con **arquitectura Medallón (`raw` → `bronze` → `silver` → `gold`)** para la **Fase 1** de búsqueda, filtrado, cribado y congelación de la literatura científica que sustentará el Proyecto de Investigación antes de redactar el Capítulo II (*Plan de Investigación*).

## Principios del Pipeline

1. **Inmutabilidad en `raw/`:** Nunca editar manualmente los archivos exportados de las bases de datos; toda limpieza ocurre en capas posteriores.
2. **Trazabilidad total (tipo PRISMA):** Todo registro descartado en `bronze/` o `silver/` queda documentado con su motivo explícito (`descartados-*.csv`) y reflejado en [resumen-prisma.md](resumen-prisma.md).
3. **Estándar de calidad blanca:** Literatura **revisada por pares** publicada en revistas indexadas hasta el **3.º cuartil (Q1, Q2 y Q3)** (verificado en Scimago SJR / JCR), más textos clásicos/fundacionales debidamente identificados cuando correspondan al marco histórico o metodológico.
4. **PDFs únicamente en `gold/`:** Ninguna capa previa almacena PDFs. Solo los documentos que aprueban el cribado completo se descargan, verifican y congelan en `gold/pdfs/`.

## Capas del Data Lake

| Capa | Carpeta | Contenido | Reglas / Criterios de Paso |
| :--- | :--- | :--- | :--- |
| **Raw** | [`raw/`](raw/README.md) | Volcados crudos tal cual salen de cada base de datos (`CSV`, `RIS`, `BibTeX`). | Sin filtrar ni deduplicar. 5 bases activas consultadas (`openalex/`, `wos/`, `nasa-ads/`, `ieee/`, `otras-fuentes/` [ScienceDirect]); `scopus/` queda sin uso por falta de acceso institucional (reemplazada por OpenAlex). |
| **Bronze** | [`bronze/`](bronze/README.md) | Metadatos normalizados, deduplicados y filtrados técnicamente (`*.csv`). | Elimina duplicados (DOI/título), descarta **no revisados por pares**, **Q4 / sin cuartil** y documentos **sin acceso abierto (Open Access)** o sin texto completo accesible. |
| **Silver** | [`silver/`](silver/README.md) | Preselección intelectual por **título y abstract** (`*.csv`). | Evalúa pertinencia temática respecto a la taxonomía Hubble / Hubble–de Vaucouleurs (T-Type), modelos profundos/Zoobot y variación de desempeño entre dominios observacionales. |
| **Gold** | [`gold/`](gold/README.md) | **ÚNICA capa con PDFs finales** + fichas + matriz de estado del arte + `referencias.bib`. | Lectura de texto completo aprobada. **Literatura congelada (frozen corpus)** que se citará en todo el proyecto bajo Normas APA 7. |

## Documentos de Control de Fase 1

- [protocolo-busqueda.md](protocolo-busqueda.md): Bases de datos, ejes temáticos, criterios de inclusión/exclusión y reglas de cuartil/acceso abierto (`2021–2026` para antecedentes; sin límite de año para obras fundacionales/clásicas).
- [cadenas-busqueda.md](cadenas-busqueda.md): Ecuaciones avanzadas (*Advanced Queries*) ejecutadas en las 5 bases activas (**OpenAlex, Web of Science, NASA ADS, IEEE Xplore y ScienceDirect**; Scopus reemplazada por OpenAlex).
- [registro-busquedas.md](registro-busquedas.md): Bitácora exacta de cadenas de búsqueda (*queries*), fechas y archivos crudos generados en `raw/`.
- [resumen-prisma.md](resumen-prisma.md): Conteo consolidado de registros desde `raw/` hasta `gold/` (listo para documentar rigor metodológico).
