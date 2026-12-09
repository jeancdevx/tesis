# Ficha Bibliográfica: `baillard2011efigi`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-047` / `REC-0388`
- **Clave BibTeX:** `baillard2011efigi`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `libros-y-fundamentos`
- **Autor(es):** Baillard, A; Bertin, E; de Lapparent, V; Fouqué, P; Arnouts, S; Mellier, Y; Pelló, R; Leborgne, JF; Prugniel, P; Makarov, D; Makarova, L; McCracken, HJ; Bijaoui, A; Tasca, L
- **Año:** 2011
- **Título:** The EFIGI catalogue of 4458 nearby galaxies with detailed morphology
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/201016423
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze;green_arxiv`
- **Archivo PDF en Gold:** [`2011_Baillard_EFIGI_Catalog.pdf`](../pdfs/libros-y-fundamentos/2011_Baillard_EFIGI_Catalog.pdf) (`27` págs., `5940` KB)
- **SHA-256:** `145da098ed8a1e460e3b3a79595170250851afef8d85c2de7eff7a0e50fa5ca5`
- **Referencia APA 7.ª edición:**
  > Baillard, A., Bertin, E., de Lapparent, V., Fouqué, P., Arnouts, S., Mellier, Y., Pelló, R., Leborgne, J., Prugniel, P., Makarov, D., Makarova, L., McCracken, H., Bijaoui, A. y Tasca, L. (2011). The EFIGI catalogue of 4458 nearby galaxies with detailed morphology. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/201016423

## 2. Propósito y Problema Abordado

Construir y validar la base de datos morfológica de calibración EFIGI para 4 458 galaxias locales, muestreando densamente toda la secuencia revisada de Hubble–de Vaucouleurs (incluyendo tipos tardíos Sd–Im) junto con 16 atributos cuantitativos para entrenar sistemas automáticos.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Submuestra de 4 458 galaxias del Principal Galaxy Catalogue (PGC) con imágenes en 5 bandas (u, g, r, i, z) y modelos PSF de SDSS DR4, fotometría/espectroscopía de SDSS DR5 y cruces con HyperLeda, NED y RC3 (>80% completitud en 10 < g < 14; >99.5% con corrimiento al rojo conocido, Abstract p. 1).
- **Taxonomía / Variables:** EFIGI Hubble Sequence (EHS, Tabla 1, p. 3–4) en escala numérica continua de 18 etapas inspirada en RC3 (-6 <= T <= +10: cE, E, cD, S0-, S0, S0+, S0a, Sa, Sab, Sb, Sbc, Sc, Scd, Sd, Sdm, Sm, Im, dE), complementada con 16 atributos morfológicos en escala de 5 niveles (0 a 1: prominencia de bulbo, barras, anillos, brazos, polvo, floculencia, inclinación, contaminación, multiplicidad).
- **Modelo / Metodología:** Inspección visual sistemática por un equipo de astrónomos sobre imágenes compuestas en color (g, r, i con corrección gamma optimizada) integradas con imágenes FITS y PSF modeladas, verificando consistencia interna entre clasificadores y concordancia externa con el catálogo RC3.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

La secuencia EHS muestra un acuerdo notable con la Secuencia Revisada de Hubble del RC3 y ofrece un muestreo mucho más denso de tipos tardíos (Sd, Sdm, Sm, Im) que los catálogos limitados por magnitud; logra >80% de completitud fotométrica en 10 < g < 14 y >99.5% de cobertura espectroscópica (Abstract, p. 1; Tabla 1, p. 4).

## 5. Limitaciones y Brechas Identificadas

Al estar restringido a galaxias locales brillantes y bien resueltas de SDSS (10 < g < 14), no captura degradación por baja resolución ni alto corrimiento al rojo, y las imágenes compuestas están optimizadas para percepción visual humana.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 2.1 Marco histórico; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: obra fundacional que crea el catálogo de referencia EFIGI (4 458 galaxias cercanas de SDSS) diseñado específicamente para calibrar y entrenar clasificadores automáticos sobre las 18 etapas completas de la secuencia revisada de Hubble–de Vaucouleurs (RC3) y 16 atributos morfológicos.
- **Citas / datos clave verificados (con sección/página):** En la Secc. 1 (p. 1–2) y Tabla 1 (p. 3–4), EFIGI formaliza la escala numérica revisada de Hubble–de Vaucouleurs (-6 <= T <= +10) y demuestra por qué el tipo de Hubble por sí solo debe complementarse con descriptores estructurales y de entorno (inclinación, contaminación) al calibrar sistemas de aprendizaje automático.
