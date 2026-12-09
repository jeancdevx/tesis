# Capa SILVER — Cribado por Título y Abstract

Contiene los registros provenientes de `../bronze/registros-bronze.csv` evaluados intelectualmente por **título y abstract** contra los criterios temáticos de [protocolo-busqueda.md](../protocolo-busqueda.md).

## Reglas de la Capa SILVER

1. **Unidad de análisis:** Título + abstract + metadatos del artículo (todavía **no** se descargan PDFs).
2. **Clasificación obligatoria:** Cada registro incluido recibe un **eje temático** (`eje_1_taxonomia`, `eje_2_zoobot_dl`, `eje_3_domain_shift`, `eje_4_metricas_catalogos`, `fundacional`) y una prioridad (`alta`, `media`).
3. **Trazabilidad:** Todo registro excluido se mueve a `descartados-silver.csv` con motivo explícito.

## Archivos de esta Capa

- [`registros-silver.csv`](registros-silver.csv): Artículos preseleccionados por título y abstract (`123` registros: `63` prioridad `alta`, `60` prioridad `media`), candidatos a descarga y lectura completa para `../gold/`.
- [`descartados-silver.csv`](descartados-silver.csv): Artículos descartados tras la lectura de título y abstract con código y justificación (`200` registros).
- [`resumen-silver.md`](resumen-silver.md): Síntesis ejecutiva agrupada por eje temático y prioridad (especialmente los `63` candidatos núcleo de prioridad `alta`).
- [`decisiones-silver.json`](decisiones-silver.json): Registro JSON maestro auditable con las 323 decisiones individuales de cribado.
