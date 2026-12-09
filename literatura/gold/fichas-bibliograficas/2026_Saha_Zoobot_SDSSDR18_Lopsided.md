# Ficha Bibliográfica: `saha2026lopsided`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-019` / `REC-0455`
- **Clave BibTeX:** `saha2026lopsided`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Saha, Biju; Sarkar, Suman; Banerjee, Arunima
- **Año:** 2026
- **Título:** Identifying lopsidedness in spiral galaxies using a deep convolutional neural network
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/202555659
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2026_Saha_Zoobot_SDSSDR18_Lopsided.pdf`](../pdfs/articulos/2026_Saha_Zoobot_SDSSDR18_Lopsided.pdf) (`13` págs., `2053` KB)
- **SHA-256:** `e43f254eea6d8ccc3599b2af5b0a741708b2487f3fbfb271747595709ed41716`
- **Referencia APA 7.ª edición:**
  > Saha, B., Sarkar, S. y Banerjee, A. (2026). Identifying lopsidedness in spiral galaxies using a deep convolutional neural network. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/202555659

## 2. Propósito y Problema Abordado

Aplicar aprendizaje por transferencia mediante ajuste fino de ZoobotV2 (ConvNeXt_nano) sobre imágenes SDSS DR18 para identificar asimetría a gran escala (lopsidedness, modo m=1) en galaxias espirales casi de frente, y evaluar la dependencia del desempeño del modelo respecto al redshift (resolución efectiva) y al tipo morfológico de enrollamiento espiral (T-Type).

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** SDSS DR18 (recortes RGB 256×256 px): muestra madre de 7,042 espirales casi de frente (0.01 ≤ z ≤ 0.1, modelMag_g < 16, petroR90_g ≥ 3", fracDeV_g ≤ 0.5 o GZ2 espiral > 0.6, expAB_g ≥ 0.60), de las cuales 934 fueron etiquetadas visualmente (490 lopsided, 444 symmetric) y 6,108 clasificadas automáticamente. Dominio de prueba fuera de distribución a mayor redshift en SDSS DR18: 14,312 espirales (0.1 < z < 0.2, modelMag_g < 18, petroR90_g ≥ 6"), evaluadas en ~892 galaxias etiquetadas visualmente en 4 intervalos de z. Cruce con HyperLeda para índice T de de Vaucouleurs.
- **Taxonomía / Variables:** Clasificación binaria morfológica de asimetría en espirales (lopsided vs symmetric) complementada con cuantificación por descomposición de Fourier (amplitud A1), índice de concentración (Ci = R90/R50) y estratificación según etapas numéricas T de de Vaucouleurs (HyperLeda): enrollamiento apretado Sa/Sab (0 < T < 3), moderado Sb/Sbc (3 ≤ T < 5) y suelto Sc–Sm (T ≥ 5).
- **Modelo / Metodología:** Ajuste fino (fine-tuning) de ZooBotV2 basado en ConvNeXt_nano (pesos preentrenados en GZ Evo, ~820k imágenes de DECaLS/DESI, HST y SDSS) con cabeza densa (GAP → 128 neuronas → dropout 20% → ReLU → 2 salidas softmax), descongelando solo los 2 últimos bloques del backbone (lr=1e-5, layer decay=0.5, Adam weight decay=0.05, aumento de datos 4.5×). Validación sobre 10 particiones aleatorias independientes (80:20) e interpretabilidad mediante Grad-CAM.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En el dominio base (0.01 ≤ z ≤ 0.1; Tabla 3 y Sección 3.3, pp. 5–6): accuracy media de (87 ± 2)% [reportado tipográficamente como (87 ± 0.02)%], AUC media de 0.94 ± 0.02, F1 de 0.88 ± 0.02 (lopsided) y 0.87 ± 0.02 (symmetric); el mejor modelo alcanza AUC = 0.96 y accuracy = 91% (Fig. 5, p. 6). En la prueba de robustez a mayor redshift/menor resolución (0.1 < z < 0.2; Sección 5, Fig. 10b, pp. 9–10): el AUC cae de 0.96 a un promedio de 0.82 (0.81 en z=0.10–0.12 [N=213], 0.81 en 0.12–0.14 [N=204], 0.84 en 0.14–0.16 [N=179] y 0.80 en 0.16–0.20 [N=296]).

## 5. Limitaciones y Brechas Identificadas

Se restringe a una sub-tarea binaria dentro de galaxias espirales casi de frente y no realiza clasificación multiclase completa de Hubble/T-Type; además, el propio estudio reconoce que la clasificación visual a mayor redshift (0.1 < z < 0.2) pierde contraste y puede introducir sesgo de etiquetado, y que los valores T de HyperLeda presentan discrepancias ocasionales con la inspección visual (Sección 5, pp. 10–11).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.2 Antecedentes; 4. Marco metodológico
- **Justificación de congelación Gold:** Aporte directo y verificado a texto completo (A&A 2026) sobre el despliegue y robustez de ZoobotV2 (ConvNeXt_nano preentrenado en GZ Evo) en un dominio específico adicional (SDSS DR18): cuantifica rigurosamente la degradación de Zoobot ante desplazamiento de redshift/resolución (AUC cae de 0.96 en 0.01 ≤ z ≤ 0.1 a un promedio de 0.82 en 0.1 < z < 0.2), valida sus predicciones con mapas Grad-CAM sobre la última capa convolucional y estratifica los resultados usando explícitamente el índice numérico de de Vaucouleurs (T-Type de HyperLeda).
- **Citas / datos clave verificados (con sección/página):** 1) Sección 5 (p. 10, Fig. 10b): al trasladar ZoobotV2 (ConvNeXt_nano) entrenado en z = 0.01–0.1 hacia z = 0.1–0.2 en SDSS DR18, el desempeño desciende de AUC = 0.96 a AUC media = 0.82, evidenciando sensibilidad ante desplazamiento de redshift/resolución. 2) Sección 3.2–3.3 (pp. 5–7): descongelar únicamente los dos últimos bloques de ConvNeXt_nano permite ajustar finamente Zoobot con solo 934 galaxias etiquetadas y verificar espacialmente sus activaciones con Grad-CAM.
