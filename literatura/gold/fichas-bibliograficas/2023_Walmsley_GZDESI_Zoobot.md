# Ficha Bibliográfica: `walmsley2023gzdesi`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-041` / `REC-0011`
- **Clave BibTeX:** `walmsley2023gzdesi`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Mike Walmsley; Tobias Géron; Sandor Kruk; Anna M. M. Scaife; Chris J. Lintott; Karen L. Masters; James M Dawson; H. J. Dickinson; L. Fortson; Izzy L. Garland; Kameswara Bharadwaj Mantha; David O’Ryan; Jürgen J Popp; Brooke D. Simmons; Elisabeth Baeten; Christine Macmillan
- **Año:** 2023
- **Título:** Galaxy Zoo DESI: Detailed morphology measurements for 8.7M galaxies in the DESI Legacy Imaging Surveys
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stad2919
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `hybrid;green_arxiv`
- **Archivo PDF en Gold:** [`2023_Walmsley_GZDESI_Zoobot.pdf`](../pdfs/articulos/2023_Walmsley_GZDESI_Zoobot.pdf) (`20` págs., `3569` KB)
- **SHA-256:** `fcfed4e40bd9854e88c8c2c7cec922ccd07878f3ff41a3fa9dcdef1985a062bd`
- **Referencia APA 7.ª edición:**
  > Walmsley, M., Géron, T., Kruk, S., Scaife, A. M. M., Lintott, C. J., Masters, K. L., Dawson, J. M., Dickinson, H. J., Fortson, L., Garland, I. L., Mantha, K. B., O’Ryan, D., Popp, J. J., Simmons, B. D., Baeten, E. y Macmillan, C. (2023). Galaxy Zoo DESI: Detailed morphology measurements for 8.7M galaxies in the DESI Legacy Imaging Surveys. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stad2919

## 2. Propósito y Problema Abordado

Generar y publicar mediciones morfológicas detalladas automatizadas para 8.67 millones de galaxias en los relevamientos DESI Legacy Imaging Surveys (DR8) mediante modelos de aprendizaje profundo Zoobot entrenados conjuntamente en múltiples campañas de Galaxy Zoo.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** DESI Legacy Imaging Surveys DR8 (DECaLS, MzLS, BASS y DES; cobertura de 19 000 deg², fuentes extendidas con r < 19.0; 8.67 millones de galaxias), integrando votos de campañas GZD-1/2, GZD-5 (223k galaxias) y GZD-8 (96k galaxias), y cruces con GZ1, GZ2, DES Y3 (Cheng+21) y SDSS DR7 (Domínguez Sánchez+18).
- **Taxonomía / Variables:** Árbol de decisión morfológico detallado de Galaxy Zoo (smooth/featured, disco de canto, barra, brazos espirales, tamaño de bulbo, fusiones), modelado como distribuciones posteriores de fracciones de voto (parámetros de Dirichlet) más tareas binarias equivalentes a GZ1 (elíptica/espiral) y GZ2 (smooth, edge-on).
- **Modelo / Metodología:** Ensamble de cinco modelos EfficientNetB0 (~4M parámetros, inferencia ~15 ms/galaxia, código abierto en Zoobot) con función de pérdida multicampaña que entrena simultáneamente sobre etiquetas heterogéneas (GZD-1/2, GZD-5 y GZD-8) usando particiones aleatorias 70%/10%/20% (Secc. 3.1, p. 6–7).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

El entrenamiento multicampaña (GZD-1/2/5/8) reduce el error medio de fracción de voto entre 20% y 40% (promedio 27%) en todas las preguntas frente a entrenar solo en GZD-8, prediciendo típicamente fracciones de voto dentro de 5–10% (Abstract, p. 1; Secc. 3.1, p. 7). En la Tabla 1 (p. 11), para GZ1 Elliptical, DESI ML alcanza AUC = 0.877 y exactitud 81.1% (y 0.955 / 88.9% tras ajuste de la última capa '+GZ1'); en GZ2 Smooth logra AUC = 0.967 y exactitud 91.3% (0.974 / 92.4% con '+GZ2'); en DESI Smooth frente a C+21 y DS+18 alcanza AUC = 0.964 (89.6%) y 0.955 (88.9%), respectivamente.

## 5. Limitaciones y Brechas Identificadas

Las etiquetas y predicciones reflejan morfología aparente en el árbol de decisión GZ (dependiente de la campaña) y no la escala clásica T-Type de Hubble–de Vaucouleurs; además, la Secc. 6 (p. 12) señala que las imágenes pertenecen a DR8 (excluyendo extensiones posteriores DR9/DR10) y evidencia cambios de etiquetas ('label shift') entre campañas con distintas imágenes y árboles.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: obra central del ecosistema Zoobot que produce mediciones morfológicas para 8.67 millones de galaxias en cuatro relevamientos del DESI Legacy Imaging Surveys (DECaLS, MzLS, BASS y DES) mediante pérdida multicampaña y evalúa cuantitativamente el desempeño inter-catálogo frente a GZ1, GZ2, Cheng+21 y Domínguez Sánchez+18 (Tabla 1, p. 11).
- **Citas / datos clave verificados (con sección/página):** En la Secc. 3.1 (p. 7) y Discusión (Secc. 6, p. 12), se demuestra que el tamaño muestral de GZD-5 (223k) compensa parcialmente el desplazamiento de etiquetas respecto a GZD-8 (96k), pero la pérdida multicampaña reduce el error medio en 27%; además, la Tabla 1 (p. 11) cuantifica la caída de desempeño de modelos previos entrenados en SDSS/GZ1 (p. ej. C+21 AUC 0.712, DS+18 AUC 0.899) al evaluarse en el dominio DESI-LS.
