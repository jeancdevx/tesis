# Ficha Bibliográfica: `cheng2021des`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-030` / `REC-0108`
- **Clave BibTeX:** `cheng2021des`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Ting-Yun Cheng; Christopher J. Conselice; Alfonso Aragón‐Salamanca; M. Aguena; S. Allam; F. Andrade-Oliveira; James T. Annis; Asa F. L. Bluck; D. Brooks; D. L. Burke; M. Carrasco Kind; J. Carretero; A. Choi; M. Costanzi; L. N. da Costa; M. E. S. Pereira; Juan de Vicente; H. Thomas Diehl; A. Drlica-Wagner; K. Eckert; S. Everett; August E. Evrard; I. Ferrero; P. Fosalba; Joshua A. Frieman; J. García-Bellido; D. W. Gerdes; T. Giannantonio; Daniel Gruen; R. A. Gruendl; J. Gschwend; Gaston Gutierrez; S. R. Hinton; D L Hollowood; K. Honscheid; David J. James; E. Krause; Kyler W. Kuehn; N. Kuropatkin; O. Lahav; M. A. G. Maia; Marisa Cristina March; F. Menanteau; R. Miquel; R. Morgan; Francisco Paz-Chinchón; A. Pieres; A. A. Plazas; Aaron J. Roodman; Eusebio Sanchez; V. Scarpine; Santiago Serrano; Ignacio Sevilla-Noarbe; M. Smith; M. Soares-Santos; Eric Suchyta; Molly E. C. Swanson; Gregory Tarlé; D. Thomas; C. To
- **Año:** 2021
- **Título:** Galaxy morphological classification catalogue of the Dark Energy Survey Year 3 data with convolutional neural networks
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stab2142
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `hybrid;green_arxiv`
- **Archivo PDF en Gold:** [`2021_Cheng_DES_Y3_Morphology.pdf`](../pdfs/articulos/2021_Cheng_DES_Y3_Morphology.pdf) (`23` págs., `5012` KB)
- **SHA-256:** `bffd8b9ff6d592dd90015f809642c502172ddef76032d7557377a3d3cef6991f`
- **Referencia APA 7.ª edición:**
  > Cheng, T. Y., Conselice, C. J., Aragón‐Salamanca, A., Aguena, M., Allam, S., Andrade-Oliveira, F., Annis, J. T., Bluck, A. F. L., Brooks, D., Burke, D. L., Kind, M. C., Carretero, J., Choi, A., Costanzi, M., da Costa, L. N., Pereira, M. E. S., de Vicente, J., Diehl, H. T., Drlica-Wagner, A., ... To, C. (2021). Galaxy morphological classification catalogue of the Dark Energy Survey Year 3 data with convolutional neural networks. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stab2142

## 2. Propósito y Problema Abordado

Construir un catálogo de clasificación morfológica para más de 20 millones de galaxias del Dark Energy Survey Year 3 (DES Y3) mediante CNN entrenada con etiquetas corregidas de GZ1 y evaluar estadísticamente su confiabilidad al extrapolar fuera del dominio de magnitud y redshift de entrenamiento.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Entrenamiento en subconjunto de DES Y1 (i < 18, z < 0.25) con etiquetas GZ1 (provenientes de SDSS) corregidas de sesgo; inferencia sobre >20 millones de galaxias de DES Y3 (hasta i >= 18 y mayor redshift), validado contra ~100 000 mediciones estructurales (índice Sérsic, color g-i, CAS, Gini, M20) de Tarsitano et al. (2018).
- **Taxonomía / Variables:** Clasificación binaria morfológica de Hubble (Elípticas vs Espirales), evaluada junto con seis niveles de confianza estadísticos y parámetros estructurales físicos (índice de Sérsic, color g-i, concentración, asimetría, clumpiness, Gini y M20).
- **Modelo / Metodología:** CNN alimentada con tres representaciones de entrada combinadas por galaxia (imagen lineal, imagen logarítmica e imagen de histogramas de gradientes orientados HOG), entrenada con etiquetas debiased corregidas en DES Y1 y evaluada por bins de magnitud y redshift en DES Y3 mediante validación cruzada de distribuciones de Sérsic y color.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Summary (pp. 18–20) y Sec. 5.2–5.3: En el dominio equivalente al entrenamiento (i < 18, z < 0.25), la CNN alcanza >99% de exactitud frente a GZ1. La mayoría de discrepancias corresponden a galaxias etiquetadas como Elípticas en GZ1 (SDSS) que la CNN clasifica como Espirales en DES debido a la mayor resolución y profundidad de DES que revela estructura espiral previamente invisible en SDSS. Al extrapolar a objetos más débiles (i >= 18), más de 13 millones de galaxias (>60% del catálogo) logran nivel confiable; además, la confianza es mayor para galaxias débiles a mayor redshift (19 <= i < 20, 0.25 <= z < 0.5) que para galaxias débiles a bajo redshift (z < 0.25), pues estas últimas actúan como anomalías fuera del dominio de entrenamiento.

## 5. Limitaciones y Brechas Identificadas

Se restringe a una taxonomía binaria gruesa (Elípticas vs Espirales, sin distinguir S0, subtipos espirales ni irregulares), utiliza una CNN supervisada convencional en lugar de modelos fundacionales como Zoobot, y evalúa el cambio de dominio principalmente en profundidad/redshift dentro del mismo relevamiento DES.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 4. Marco metodológico
- **Justificación de congelación Gold:** Catálogo morfológico masivo (>20 millones de galaxias en DES Y3) que analiza explícitamente el desempeño de una CNN al transferir desde un dominio de entrenamiento brillante y de bajo redshift (DES Y1 con etiquetas GZ1 de SDSS, i<18, z<0.25) hacia dominios más débiles y distantes (i>=18) y documenta discrepancias morfológicas causadas por diferencias de resolución y profundidad entre SDSS y DES.
- **Citas / datos clave verificados (con sección/página):** 1) Summary (p. 19): La principal causa de desacuerdo entre la CNN sobre DES y las etiquetas visuales de GZ1 (SDSS) es que la mejor resolución y mayor profundidad de DES revelan estructuras de disco y brazos espirales que resultaban imperceptibles en SDSS. 2) Summary (pp. 19–20): Extrapolar una CNN entrenada en galaxias brillantes/bajo-z (i<18, z<0.25) hacia galaxias débiles de bajo redshift degrada la confianza porque constituyen una población fuera de dominio (out-of-domain) respecto al conjunto de entrenamiento.
