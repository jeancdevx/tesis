# Capa GOLD — Literatura Congelada (Frozen Corpus)

**ÚNICA capa del Data Lake que contiene los archivos PDF finales.** Representa la **literatura congelada** (verificada a texto completo, revisada por pares, Q1–Q3 y con trazabilidad completa) que sustentará de forma exclusiva todo el Proyecto de Investigación y la Tesis.

## Reglas de la Capa GOLD

1. **Acceso exclusivo a PDFs:** Todos los PDFs finales residen en `pdfs/` bajo la convención:
   `AAAA_PrimerApellido_PalabraClaveCorta.pdf` (ej. `2022_Walmsley_Zoobot.pdf`).
2. **Correspondencia 1:1:** Cada PDF en `pdfs/` debe tener:
   - Una fila en [`corpus-congelado.csv`](corpus-congelado.csv) (con DOI, cuartil, licencia OA, ruta relativa y hash `sha256`).
   - Su entrada bibliográfica verificada en [`referencias.bib`](referencias.bib) (lista para formatear en APA 7).
   - Su ficha de lectura en `fichas-bibliograficas/AAAA_PrimerApellido_PalabraClaveCorta.md`.
   - Su fila de síntesis en [`matriz-estado-del-arte.md`](matriz-estado-del-arte.md).
3. **Política de congelación:** Una vez cerrada la Fase 1, cualquier adición o retiro posterior en `gold/` debe quedar registrado explícitamente en [`../resumen-prisma.md`](../resumen-prisma.md) y `corpus-congelado.csv`.

## Subcarpetas y Archivos Congelados (`64 PDFs Track A + 3 Libros Clásicos Track B = 67`, fecha: `2026-12-09`)

- `pdfs/articulos/`: **`49` PDFs** de revistas científicas revisadas por pares (Q1–Q2).
- `pdfs/libros-y-fundamentos/`: **`14` PDFs** de obras fundacionales clásicas (1926–2015: **Hubble 1926**, **de Vaucouleurs 1963**, Lahav, Eskridge, Fukugita, Lintott, Nair & Abraham, Banerji, Huertas-Company, EFIGI, GZ2, Dieleman, Morfometryka).
- `pdfs/documentacion-tecnica/`: **`1` PDF** de documentación técnica arbitrada oficial de Zoobot (Walmsley et al., 2023, *JOSS*).
- `pdfs/conferencias/`: `0` PDFs (las conferencias sin cuartil SJR Q1–Q3 fueron filtradas en Bronze).
- `fichas-bibliograficas/`: **`67` fichas** estructuradas (`64` Track A + `3` Track B) + [`_plantilla-ficha.md`](fichas-bibliograficas/_plantilla-ficha.md).
- [`corpus-congelado.csv`](corpus-congelado.csv): Inventario maestro Track A (`GOLD-001`..`GOLD-064`) con SHA-256, cuartil y DOI (1:1 con los 64 PDFs).
- [`obras-clasicas-referencia.csv`](obras-clasicas-referencia.csv): Inventario complementario PRISMA 2020 Track B (`CLAS-001`..`CLAS-003`: Hubble 1936, de Vaucouleurs 1959 y RC3 1991, libros/capítulos sin PDF Gold OA editorial).
- [`matriz-estado-del-arte.md`](matriz-estado-del-arte.md): Matriz comparativa consolidada de las 67 fuentes (`64` Track A + `3` Track B).
- [`referencias.bib`](referencias.bib): Base BibTeX congelada con `67` entradas sincronizadas 1:1.
- [`descartados-gold.csv`](descartados-gold.csv): Log de los `61` descartes entre Silver y Gold (`51` tras revisión a texto completo + `10` sin descarga OA automática).
- [`decisiones-gold.json`](decisiones-gold.json): Archivo JSON maestro auditable de la revisión a texto completo (`115` PDFs evaluados).
