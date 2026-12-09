# Ficha Bibliográfica: `siudek2026astropt`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-020` / `REC-0444`
- **Clave BibTeX:** `siudek2026astropt`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Euclid Collaboration; Siudek, M.; Huertas-Company, M.; Smith, M. J.; Martínez-Solaeche, G.; Lanusse, F.; Ho, S.; Angeloudi, E.; Cunha, P. A. C.; Domínguez Sánchez, H.; et al.
- **Año:** 2026
- **Título:** Euclid Quick Data Release (Q1): XIII. Exploring galaxy properties with a multi-modal foundation model
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/202554611
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2026_Siudek_Euclid_Q1_XIII_AstroPT.pdf`](../pdfs/articulos/2026_Siudek_Euclid_Q1_XIII_AstroPT.pdf) (`31` págs., `14752` KB)
- **SHA-256:** `8a256f241f2aff3e27f604aaf583d4543ceea9cb3f256f9f829f3fe380694adb`
- **Referencia APA 7.ª edición:**
  > Euclid Collaboration, Siudek, M., Huertas-Company, M., Smith, M. J., Martínez-Solaeche, G., Lanusse, F., Ho, S., Angeloudi, E., Cunha, P. A. C., Domínguez Sánchez, H. y al., E. (2026). Euclid Quick Data Release (Q1): XIII. Exploring galaxy properties with a multi-modal foundation model. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/202554611

## 2. Propósito y Problema Abordado

Evaluar las representaciones auto-supervisadas multimodales del modelo fundacional AstroPT entrenado en imágenes ópticas VIS, infrarrojas NISP y distribuciones espectrales de energía (SEDs) de Euclid Q1 en clasificación morfológica, photo-z, masa estelar, detección de anomalías y búsqueda de similitud.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Euclid Quick Release 1 (Q1, ~300 000 galaxias con imágenes ópticas VIS I_E, imágenes infrarrojas cercanas NISP Y_E/J_E/H_E y fotometría SED); etiquetas morfológicas de referencia provenientes del catálogo Zoobot Euclid Q1 (Walmsley et al. 2025b/2026) y redshifts/masas de DESI.
- **Taxonomía / Variables:** Clasificación morfológica binaria Early-Type vs Late-Type definida mediante umbral p_smooth > 0.5 sobre las probabilidades continuas de Zoobot Euclid Q1, evaluada con exactitud, precisión, recall, F1-score y tasa de falsos positivos (FPR) al variar el porcentaje de datos etiquetados.
- **Modelo / Metodología:** Modelo fundacional autoregresivo AstroPT preentrenado de forma auto-supervisada sobre tres configuraciones de entrada (VIS, VIS+NISP, VIS+NISP+SED). Para morfología (Sec. 3.2 y 4.2.1), compara embeddings congelados con clasificador lineal y con MLP frente a una CNN supervisada entrenada desde cero.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Sec. 4.2.1 (pp. 9–10) y Tabla 3 (p. 11): Con 100% de etiquetas usando solo imágenes ópticas VIS, el MLP sobre AstroPT logra la mejor clasificación morfológica (Accuracy 0.88 ± 0.00, Precision 0.80 ± 0.01, Recall 0.80 ± 0.01, F1 0.80 ± 0.00, FPR 0.09 ± 0.00), superando al modelo lineal (Accuracy 0.86 ± 0.00, F1 0.77 ± 0.00) y a la CNN supervisada (Accuracy 0.84 ± 0.01, F1 0.73 ± 0.01). Al añadir bandas NIR (VIS+NISP), el desempeño morfológico desciende ligeramente (MLP Accuracy 0.85 ± 0.00, F1 0.76 ± 0.00; lineal Accuracy 0.84 ± 0.00, F1 0.72 ± 0.00), atribuido a la menor resolución espacial de NISP o la normalización z-score; añadir SEDs tampoco mejora la morfología (MLP Accuracy 0.86 ± 0.01). En regímenes de pocas etiquetas, MLP y lineal mantienen gran estabilidad frente a la caída marcada de la CNN supervisada.

## 5. Limitaciones y Brechas Identificadas

La clasificación morfológica se limita a una dicotomía binaria (early-type vs late-type) derivada por umbral de las predicciones de Zoobot (no verdad terreno independiente de Hubble/T-Type). Los autores advierten en Sec. 5 (p. 17) que el preentrenamiento exclusivo en Q1 implica que será necesaria adaptación de dominio para distintas profundidades o condiciones observacionales.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Evaluación 2026 del modelo fundacional multimodal auto-supervisado AstroPT sobre ~300 000 galaxias de Euclid Q1 que toma como referencia las morfologías de Zoobot Euclid Q1, cuantifica el efecto de la resolución al incorporar bandas infrarrojas NISP sobre la clasificación morfológica y señala explícitamente la dependencia de adaptación de dominio entre relevamientos.
- **Citas / datos clave verificados (con sección/página):** 1) Sec. 4.2.1 y Tabla 3 (pp. 10–11): En Euclid Q1, incorporar imágenes infrarrojas NISP de menor resolución espacial no mejora e incluso reduce la clasificación morfológica de AstroPT respecto a usar solo VIS óptico (MLP F1 0.80 en VIS vs 0.76 en VIS+NISP). 2) Sec. 5 (p. 17): La dependencia del preentrenamiento en un único relevamiento (Q1) hace necesaria la adaptación de dominio al cambiar la profundidad o las condiciones observacionales del catálogo.
