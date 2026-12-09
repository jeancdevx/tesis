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

## Subcarpetas de `pdfs/`

- `pdfs/articulos/`: Artículos de revistas científicas revisadas por pares (Q1–Q3).
- `pdfs/conferencias/`: Actas y ponencias revisadas por pares (si aplica).
- `pdfs/libros-y-fundamentos/`: Obras fundacionales clásicas (p. ej., taxonomía Hubble / de Vaucouleurs, textos metodológicos).
- `pdfs/documentacion-tecnica/`: Artículos de lanzamiento y documentación oficial de Zoobot y catálogos astronómicos.
