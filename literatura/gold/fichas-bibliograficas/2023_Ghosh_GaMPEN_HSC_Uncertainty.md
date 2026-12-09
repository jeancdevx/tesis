# Ficha Bibliográfica: `ghosh2023gampen`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-054` / `REC-0076`
- **Clave BibTeX:** `ghosh2023gampen`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Aritra Ghosh; Claudia Megan Urry; Aayush Mishra; Laurence Perreault-Levasseur; Priyamvada Natarajan; David Bruce Sanders; Daisuke Nagai; Chuan Tian; N. Cappelluti; Jeyhan S. Kartaltepe; Meredith C. Powell; Amrit Rau; Ezequiel Treister
- **Año:** 2023
- **Título:** Morphological Parameters and Associated Uncertainties for 8 Million Galaxies in the Hyper Suprime-Cam Wide Survey
- **Revista / Publicación:** The Astrophysical Journal
- **DOI:** https://doi.org/10.3847/1538-4357/acd546
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2023_Ghosh_GaMPEN_HSC_Uncertainty.pdf`](../pdfs/articulos/2023_Ghosh_GaMPEN_HSC_Uncertainty.pdf) (`39` págs., `5567` KB)
- **SHA-256:** `609ed7aa95b33f3877dbf8d33516f779e59195392bce8e56dede57637b797e4c`
- **Referencia APA 7.ª edición:**
  > Ghosh, A., Urry, C. M., Mishra, A., Perreault-Levasseur, L., Natarajan, P., Sanders, D. B., Nagai, D., Tian, C., Cappelluti, N., Kartaltepe, J. S., Powell, M. C., Rau, A. y Treister, E. (2023). Morphological Parameters and Associated Uncertainties for 8 Million Galaxies in the Hyper Suprime-Cam Wide Survey. *The Astrophysical Journal*. https://doi.org/10.3847/1538-4357/acd546

## 2. Propósito y Problema Abordado

Estimar parámetros estructurales morfológicos y sus distribuciones posteriores bayesianas calibradas para ~8 millones de galaxias en el relevamiento Hyper Suprime-Cam (HSC) Wide mediante GaMPEN y aprendizaje por transferencia desde simulaciones a datos reales.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Hyper Suprime-Cam (HSC) Subaru Strategic Program Wide Survey: ~8 millones de galaxias con z <= 0.75 y m <= 23 divididas en tres regímenes de corrimiento al rojo y banda (Tabla 1, p. 4: Low-z z<=0.25 con 820 566 galaxias en g; Mid-z 0.25<z<=0.50 con 2 937 871 en r; High-z 0.50<z<=0.75 con 4 247 208 en i), con transferencia desde simulaciones y validación cruzada externa.
- **Taxonomía / Variables:** Parámetros morfológicos cuantitativos continuos con distribuciones posteriores completas: razón de luminosidad bulbo-a-total (L_B/L_T), radio efectivo (R_e) y flujo total (F), junto con calibración de cobertura de intervalos de credibilidad.
- **Modelo / Metodología:** Galaxy Morphology Posterior Estimation Network (GaMPEN): red neuronal convolucional bayesiana con Spatial Transformer Network (STN) para recorte automático y remoción de objetos secundarios, preentrenada en galaxias simuladas y ajustada por transfer learning sobre <1% de datos reales de HSC (Abstract p. 1, Secc. 8 p. 26).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Produce el primer catálogo público de parámetros estructurales para ~8 millones de galaxias HSC (un orden de magnitud mayor y 4 magnitudes más profundo que Simard et al. 2011, p. 26). Las distribuciones posteriores predichas por GaMPEN están bien calibradas con una desviación <=5% frente a la cobertura teórica esperada, superando ampliamente a los códigos clásicos de ajuste de perfil de luz que subestiman las incertidumbres hasta en ~60% (Abstract, p. 1).

## 5. Limitaciones y Brechas Identificadas

Se orienta a regresión paramétrica de perfiles (L_B/L_T, R_e, F) y no a clasificación discreta en la taxonomía de Hubble/T-Type ni a evaluación de modelos fundacionales visuales como Zoobot en múltiples catálogos heterogéneos.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_4_metricas_catalogos`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: presenta GaMPEN (ApJ Q1), referente metodológico en estimación bayesiana de parámetros morfológicos e incertidumbres calibradas (<=5% desviación vs ~60% subestimación en ajustes clásicos) sobre ~8 millones de galaxias de HSC Wide usando transferencia sim-to-real con <1% de datos reales etiquetados.
- **Citas / datos clave verificados (con sección/página):** El Abstract (p. 1) y la Secc. 8 (p. 26) fundamentan dos pilares metodológicos clave: (1) la necesidad de cuantificar calibración de incertidumbres (donde GaMPEN logra <=5% de desviación frente a ~60% de subestimación en ajustes analíticos) y (2) la viabilidad del transfer learning con <1% de etiquetas reales para escalar a relevamientos profundos como HSC, Rubin LSST y Euclid.
