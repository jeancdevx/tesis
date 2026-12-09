# Ficha Bibliográfica: `quilley2026euclidq1`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-035` / `REC-0442`
- **Clave BibTeX:** `quilley2026euclidq1`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Euclid Collaboration; Quilley, L.; Damjanov, I.; de Lapparent, V.; Paulino-Afonso, A.; Domínguez Sánchez, H.; Ferré-Mateu, A.; Huertas-Company, M.; Kümmel, M.; Delley, D.; et al.
- **Año:** 2026
- **Título:** Euclid Quick Data Release (Q1): VIII. Exploring galaxy morphology across cosmic time through Sérsic fits
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/202554585
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2026_EuclidQuilley_Q1_Sersic_Zoobot.pdf`](../pdfs/articulos/2026_EuclidQuilley_Q1_Sersic_Zoobot.pdf) (`23` págs., `4772` KB)
- **SHA-256:** `56942bc703d160d21ff28ab70b71e573e06a7e98846ee153f50eb0b4e0c4760f`
- **Referencia APA 7.ª edición:**
  > Euclid Collaboration, Quilley, L., Damjanov, I., de Lapparent, V., Paulino-Afonso, A., Domínguez Sánchez, H., Ferré-Mateu, A., Huertas-Company, M., Kümmel, M., Delley, D. y al., E. (2026). Euclid Quick Data Release (Q1): VIII. Exploring galaxy morphology across cosmic time through Sérsic fits. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/202554585

## 2. Propósito y Problema Abordado

Presentar y validar el catálogo morfológico paramétrico de perfiles de Sérsic de Euclid Q1 en bandas VIS (óptico) y NISP (infrarrojo cercano), contrastándolo con predicciones de aprendizaje profundo de Zoobot, mediciones previas de HST y gradientes de color dependientes de banda.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Euclid Quick Data Release 1 (Q1) sobre 63.1 deg² (muestra limitada por magnitud I_E < 23 en banda óptica VIS y tres bandas NIR NISP Y_E, J_E, H_E), cruzado con predicciones de Zoobot en Euclid Q1 (Walmsley et al. 2025) y con 11 884 galaxias (3 805 brillantes) en común con HST ACS-GC / GEMS en F606W (0.03''/píxel; Secc. 5.3–5.4, p. 7–9).
- **Taxonomía / Variables:** Parámetros de Sérsic de un componente (índice n, radio efectivo R_e, elipticidad) en VIS y NISP, separación temprana/tardía (ETG/LTG) en el plano (u-r) vs log(n), y fracciones de voto esperadas predichas por Zoobot (tamaño de bulbo, suavidad/disco).
- **Modelo / Metodología:** Ajuste 2D de perfiles de Sérsic con SourceXtractor++ (un modelo para VIS I_E y un modelo conjunto para Y_E, J_E, H_E), validado mediante consistencia interna frente a parámetros isofotales, concentración no paramétrica, etiquetas de Zoobot (Secc. 5.3) y catálogo externo HST/GALAPAGOS (Secc. 5.4), más análisis de razón R_e,NISP/R_e,VIS por magnitud y z (Secc. 6, Figs. 7–8, p. 10).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Frente a Zoobot (Secc. 5.3, p. 7–9), el índice de Sérsic n crece sistemáticamente con el tamaño de bulbo predicho (medianas de n = 0.81, 0.85, 1.21 y 1.60 para bulge_size_none, small, moderate y large; proporción con n > 2.5 sube de 3.2% y 3.6% a 11.4% y 15.9%). El cruce con HST ACS-GC (11 884 galaxias con I_E < 24.5) muestra concordancia global con pequeñas diferencias atribuibles a resolución y profundidad (Secc. 5.4 y 8, p. 9, 16), y la razón R_e,NISP/R_e,VIS evidencia desplazamientos sistemáticos dependientes de la banda observacional (Figs. 7–8, p. 10).

## 5. Limitaciones y Brechas Identificadas

Los ajustes son de un único componente de Sérsic (sin descomposición bulbo-disco ni T-Type detallado), muestran insensibilidad entre bulbos ausentes y pequeños (mediana n = 0.81 vs 0.85, p. 9) y no miden métricas clasificatorias directas de Zoobot entre distintos catálogos.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Texto completo verificado: artículo oficial de Euclid Collaboration (Q1, A&A) que analiza ajustes de Sérsic en VIS y NISP sobre 63.1 deg², valida explícitamente los parámetros estructurales frente a predicciones de Zoobot en Euclid Q1 (Secc. 5.3, p. 7–9) y frente a HST ACS-GC (11 884 galaxias, Secc. 5.4), y documenta desplazamientos estructurales sistemáticos entre bandas ópticas e infrarrojas.
- **Citas / datos clave verificados (con sección/página):** La Secc. 5.3 (p. 7–9) valida la coherencia física entre las predicciones de Zoobot y el índice de Sérsic en Euclid Q1, mientras que las Secc. 5.4 y 6 (p. 9–10, 16) confirman cómo la resolución (Euclid vs HST) y la longitud de onda (VIS óptico vs NISP infrarrojo) modifican sistemáticamente los parámetros estructurales medidos.
