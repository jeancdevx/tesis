# Capa RAW — Volcados Crudos de Bases de Datos

Almacena **tal cual** los archivos exportados desde cada base de datos científica (`CSV`, `BibTeX`, `RIS`, `JSON`), sin editar ni eliminar filas.

## Reglas de la Capa RAW

1. **Inmutabilidad:** Nunca modificar un archivo ya depositado aquí. Si se ejecuta una nueva búsqueda o ajuste de query, guardar un nuevo archivo con fecha e ID correlativo.
2. **Sin PDFs:** Esta capa contiene únicamente metadatos crudos de resultados de búsqueda.
3. **Convención de nombres:** `AAAA-MM-DD_QNN_<base>_<tema>.<ext>`
   - Ejemplo: `2026-12-09_Q01_scopus_galaxy_morphology_zoobot.csv`
   - Ejemplo: `2026-12-09_Q02_nasa-ads_hubble_domain_shift.json`
4. **Registro obligatorio:** Todo archivo colocado en `raw/` debe registrarse en [`../registro-busquedas.md`](../registro-busquedas.md).

## Subcarpetas por Fuente

- `scopus/`: Exportaciones CSV/BibTeX de Scopus.
- `wos/`: Exportaciones CSV/BibTeX/Plain Text de Web of Science.
- `ieee/`: Exportaciones CSV/BibTeX de IEEE Xplore.
- `nasa-ads/`: Exportaciones JSON/BibTeX/CSV de NASA Astrophysics Data System.
- `openalex/`: Exportaciones JSON/CSV obtenidas vía OpenAlex.
- `otras-fuentes/`: ScienceDirect, SpringerLink, ACM DL, búsquedas por *snowballing*, etc.
