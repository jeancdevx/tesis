# Ficha Bibliográfica: `variawa2022hubble`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-011` / `REC-0186`
- **Clave BibTeX:** `variawa2022hubble`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** M. Z. Variawa; T. L. Van Zyl; M. Woolway
- **Año:** 2022
- **Título:** Transfer Learning and Deep Metric Learning for Automated Galaxy Morphology Representation
- **Revista / Publicación:** IEEE Access
- **DOI:** https://doi.org/10.1109/access.2022.3150881
- **Cuartil verificado (SCImago SJR):** `Q1`
- **Estado Open Access:** `gold`
- **Archivo PDF en Gold:** [`2022_Variawa_Hubble_GZ2_EFIGI_RSA.pdf`](../pdfs/articulos/2022_Variawa_Hubble_GZ2_EFIGI_RSA.pdf) (`12` págs., `2222` KB)
- **SHA-256:** `3e8775b575018d08ef994637dc265c67deea315ac826f2911ba1b46f733c75db`
- **Referencia APA 7.ª edición:**
  > Variawa, M. Z., Van Zyl, T. L. y Woolway, M. (2022). Transfer Learning and Deep Metric Learning for Automated Galaxy Morphology Representation. *IEEE Access*. https://doi.org/10.1109/access.2022.3150881

## 2. Propósito y Problema Abordado

Comparar transfer learning y deep metric learning entrenados en catálogos ciudadanos (Galaxy Zoo 2 mapeado a Hubble, GZ2-H) y expertos (EFIGI) evaluando su capacidad real de generalización hacia un catálogo externo experto no visto (Revised Shapley-Ames, RSA) en 9 y 11 tipos de la horquilla de Hubble.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Tres catálogos con imágenes SDSS: (1) Galaxy Zoo 2 mapeado a Hubble (GZ2-H, etiquetas ciudadanas), (2) EFIGI (4 488 galaxias de RC3 con etiquetas expertas Hubble–de Vaucouleurs) y (3) catálogo de prueba externo no visto Revised Shapley-Ames (RSA, 1 249 galaxias con tipos de Hubble expertos, imágenes descargadas individualmente de SDSS; Secc. I-D, p. 4).
- **Taxonomía / Variables:** Horquilla de Hubble en 9 clases (E, S0, Sa, Sb, Sc, SBa, SBb, SBc, Irr) y 11 clases (subdividiendo E en E0, E3–5, E7; Fig. 1, p. 5). Métricas: Classification Accuracy, unweighted F1-score, MAP@1 (precisión top-1 por clase), MAP@R (recuperación en espacio de embeddings de 128 dimensiones) y curvas ROC.
- **Modelo / Metodología:** ResNet50 inicializada con Label Smoothing Cross-Entropy y ajustada mediante validación cruzada de 5 pliegues usando aprendizaje métrico profundo (pair/triplet mining con pérdidas Proxy-NCA y Normalised-Softmax, embeddings de 128D) frente a baselines de clasificación directa y DeepGalaxy; prueba estricta out-of-catalogue en RSA.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Mientras la exactitud in-domain reportada es alta (85.22% en GZ2-H y 97.76% en EFIGI; Secc. IV-1, p. 7), al evaluar en el catálogo externo experto RSA (9 clases de Hubble, Tabla 3 y Secc. III-A–B, p. 7): la clasificación directa cae a 30.50% (F1 0.2383) con GZ2-H y 29.52% (F1 0.2822) con EFIGI (y DeepGalaxy cae a 18.33% en RSA y 28.80% en EFIGI, p. 10). Con Deep Metric Learning (Tabla 4, pp. 7–8 y 10): el mejor modelo GZ2-H (Normalised-Softmax) alcanza 30.88% Acc y MAP@R 0.3577 (Proxy-NCA), mientras EFIGI alcanza 30.05% Acc y el mayor MAP@R de 0.3917 (Proxy-NCA; 0.3889 en mejor configuración 9-clases); en 11 clases GZ2-H cae a 25.04% Acc y MAP@R 0.3102. Las matrices de confusión (Tablas 5–9, pp. 10–11) muestran que los modelos entrenados en GZ2-H fallan por completo en predecir Sa, SBa e Irr (confundiendo Sa con Sb [0.18] y Sc [0.24]), mientras EFIGI obtiene curvas ROC y MAP@R consistentemente superiores.

## 5. Limitaciones y Brechas Identificadas

Todas las imágenes provienen de SDSS (evaluando principalmente label/selection shift entre catálogos más que cambio de telescopio); no incluye modelos fundacionales como Zoobot ni adaptación de dominio no supervisada para cerrar la brecha entre etiquetas ciudadanas y expertas.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Evalúa rigurosamente la generalización cross-catalogue en 9 y 11 tipos expertos de la secuencia de Hubble entrenando en Galaxy Zoo 2 (GZ2-H) y EFIGI para probar en el catálogo externo no visto Revised Shapley-Ames (RSA), documentando un desplome de 85–98% in-domain a ~30% en RSA y la brecha estructural entre etiquetas ciudadanas y expertas.
- **Citas / datos clave verificados (con sección/página):** 1) Un clasificador que alcanza 85.22% en GZ2-H y 97.76% en EFIGI se desploma a ~29.5%–30.9% al evaluarse en el catálogo externo experto RSA sobre 9 tipos de Hubble, evidenciando que el desempeño intra-catálogo sobrestima drásticamente la generalización taxonómica real (Secc. III–IV, pp. 7 y 10). 2) Los modelos entrenados con etiquetas ciudadanas (GZ2-H) no logran predecir clases de Hubble subrepresentadas como Sa, SBa e Irr y arrojan menor MAP@R y ROC que los entrenados en el catálogo experto EFIGI (Secc. IV–V, pp. 10–11).
