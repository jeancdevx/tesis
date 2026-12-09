# Capa RAW — Volcados Crudos de Bases de Datos

Almacena **tal cual** los archivos exportados desde cada base de datos científica (`CSV`, `BibTeX`, `RIS`, `JSON`), sin editar ni eliminar filas.

## Reglas de la Capa RAW

1. **Inmutabilidad:** Nunca modificar un archivo ya depositado aquí. Si se ejecuta una nueva búsqueda o ajuste de query, guardar un nuevo archivo con fecha e ID correlativo.
2. **Sin PDFs:** Esta capa contiene únicamente metadatos crudos de resultados de búsqueda.
3. **Convención de nombres:** `AAAA-MM-DD_QNN_<base>_<tema>.<ext>`
   - Ejemplo: `2026-12-09_Q01_openalex_bloqueA_zoobot_tl.csv`
   - Ejemplo: `2026-12-09_Q05_wos_bloqueA_zoobot_tl.ris`
   - Ejemplo: `2026-12-09_Q09_nasa-ads_bloqueA_zoobot_tl.bib`
4. **Registro obligatorio:** Todo archivo colocado en `raw/` debe registrarse en [`../registro-busquedas.md`](../registro-busquedas.md).

## Subcarpetas por Fuente

Las **5 bases efectivamente consultadas** suman **19 archivos crudos (775 registros totales)** registrados en [`../registro-busquedas.md`](../registro-busquedas.md):

- `openalex/`: Exportaciones `.csv` de **OpenAlex** (`Q01`–`Q04`, 4 archivos, 260 registros; incluye [`cadena.txt`](openalex/cadena.txt) con las 4 queries exactas). *Reemplaza a Scopus.*
- `wos/`: Exportaciones `.ris` (Full Record) de **Web of Science — Core Collection** (`Q05`–`Q08`, 4 archivos, 181 registros).
- `nasa-ads/`: Exportaciones `.bib` (literatura arbitrada) de **NASA Astrophysics Data System** (`Q09`–`Q13`, 5 archivos, 288 registros).
- `ieee/`: Exportaciones `.csv` de **IEEE Xplore** (`Q14`–`Q16`, 3 archivos, 35 registros).
- `otras-fuentes/`: Exportaciones `.bib` de **ScienceDirect** (`Q17`–`Q19`, 3 archivos, 11 registros) y eventuales búsquedas complementarias / *snowballing*.
- `scopus/`: *Sin uso* — Scopus no se consultó por falta de acceso institucional y fue reemplazada por **OpenAlex**.
