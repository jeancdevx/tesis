# Ficha Bibliográfica: `walmsley2026euclidq1`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-021` / `REC-0440`
- **Clave BibTeX:** `walmsley2026euclidq1`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Euclid Collaboration; Walmsley, M.; Huertas-Company, M.; Quilley, L.; Masters, K. L.; Kruk, S.; Remmelgas, K. A.; Popp, J. J.; Romelli, E.; O'Ryan, D.; et al.
- **Año:** 2026
- **Título:** Euclid Quick Data Release (Q1): IX. First visual morphology catalogue
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/202555140
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2026_Walmsley_Euclid_Q1_IX_Zoobot.pdf`](../pdfs/articulos/2026_Walmsley_Euclid_Q1_IX_Zoobot.pdf) (`16` págs., `7881` KB)
- **SHA-256:** `7ee28184f7af496e3421b55f29b68a4feb971745b2d61d1cee267e1c852dda48`
- **Referencia APA 7.ª edición:**
  > Euclid Collaboration, Walmsley, M., Huertas-Company, M., Quilley, L., Masters, K. L., Kruk, S., Remmelgas, K. A., Popp, J. J., Romelli, E., O'Ryan, D. y al., E. (2026). Euclid Quick Data Release (Q1): IX. First visual morphology catalogue. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/202555140

## 2. Propósito y Problema Abordado

Presentar el primer catálogo oficial de morfología visual detallada para Euclid Quick Release 1 (Q1, 378 000 galaxias) mediante ajuste fino de modelos fundacionales Zoobot 2.0 entrenados con una campaña intensiva de un mes en Galaxy Zoo, liberando además cutouts y embeddings de 512 dimensiones.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Euclid Quick Release 1 (Q1, 63 deg^2, resolución espacial 0.16 arcsec en banda óptica VIS I_E más banda NIR Y_E para catálogo dinámico): 378 000 galaxias brillantes (I_E < 20.5) o extensas (área >= 700 píxeles). Etiquetas de ajuste obtenidas en tiles del Euclid Wide Survey (EWS) con 9 976 voluntarios (2.9 millones de anotaciones en 114 000 galaxias, 5 votos/galaxia en 110 000 galaxias y 25 votos/galaxia en 3 500 galaxias de prueba).
- **Taxonomía / Variables:** Árbol de decisión Galaxy Zoo Euclid de 13 preguntas morfológicas (smooth-or-featured, edge-on disk, bars, spiral arms, spiral arm count, bulge, mergers, tidal tails, artefactos/dichroic ghosts), reportando fracciones de voto esperadas y parámetros Dirichlet, además de embeddings de 512 dimensiones (y primeros 40 componentes PCA que preservan 94% de la varianza).
- **Modelo / Metodología:** Modelos fundacionales base Zoobot 2.0 (Walmsley et al. 2024, preentrenados en 10^8 anotaciones de voluntarios sin incluir datos de Euclid) con capas base congeladas y una nueva cabeza lineal (regresión logística / Dirichlet-Multinomial) ajustada a las etiquetas de Euclid EWS (1.56M anotaciones de la campaña inicial de un mes para el pipeline MER y 2.9M para el catálogo dinámico con compuestos I_E + Y_E).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Sec. 4 (pp. 6–8) y Sec. 5.3 (p. 8): Evaluado sobre el subconjunto de 3 500 galaxias con 25 votos cada una, Zoobot alcanza >99% de exactitud en 7 de 13 preguntas y >=95% en todas las preguntas sobre etiquetas de alta confianza (fracción de voto >80%). Frente a un modelo perfecto simulado (considerando el ruido binomial de 25 votos), Zoobot se sitúa solo un 30% por debajo de la cota teórica máxima. En regresión de fracciones de voto (Fig. 14), el error absoluto medio típico es <=10%, oscilando desde 4% en 'edge-on disk' hasta 17% en 'spiral arm count' (espirales de 2 brazos).

## 5. Limitaciones y Brechas Identificadas

Reconoce explícitamente en Sec. 6 (p. 8) que el aprendizaje profundo no resuelve las limitaciones intrínsecas ni los sesgos observacionales (redshift, tamaño angular) de la morfología visual, ya que reproduce lo visible en cada imagen según voluntarios humanos; además evalúa un único dominio espacial nuevo (Euclid Q1) bajo esquema Galaxy Zoo y no bajo taxonomía directa de Hubble / T-Type comparada descriptivamente entre múltiples catálogos.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Evidencia central 2026 de aplicación real de los modelos fundacionales Zoobot 2.0 (preentrenados en 10^8 anotaciones sin datos Euclid) al dominio espacial Euclid Q1 (378 000 galaxias), cuantificando exactitud, desviación media absoluta por pregunta morfológica, embeddings públicos de 512 dimensiones y limitaciones fundamentales de la morfología visual automatizada.
- **Citas / datos clave verificados (con sección/página):** 1) Sec. 3.2 y 5.3 (pp. 6, 8): Los embeddings de 512 dimensiones de Zoobot 2.0 —creados sin ningún dato de Euclid— permiten mediante una sola cabeza lineal lograr >99% de exactitud en 7 de 13 preguntas de alta confianza y desviaciones de 4% (edge-on) a 17% (conteo de brazos espirales) en Euclid Q1. 2) Sec. 6 (p. 8): 'Deep learning does not automatically resolve the fundamental limitations of visual morphology – it only makes them scale' (no corrige sesgos de redshift ni tamaño angular).
