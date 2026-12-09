# Ficha Bibliográfica: `butterworth2026augmentations`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-015` / `REC-0028`
- **Clave BibTeX:** `butterworth2026augmentations`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Butterworth, Leon H.; Spindler, Ashley
- **Año:** 2026
- **Título:** The effects of image augmentations when training machine learning models in astronomy
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stag773
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2026_Butterworth_Zoobot_Augmentations.pdf`](../pdfs/articulos/2026_Butterworth_Zoobot_Augmentations.pdf) (`15` págs., `2108` KB)
- **SHA-256:** `ac9c8a03c18949035178ba0419980a533dca0b5dc2c6447c553556052438539e`
- **Referencia APA 7.ª edición:**
  > Butterworth, L. H. y Spindler, A. (2026). The effects of image augmentations when training machine learning models in astronomy. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stag773

## 2. Propósito y Problema Abordado

Medir empíricamente la influencia de distintas transformaciones de aumento de datos (image augmentations) y del tamaño del conjunto de entrenamiento sobre la exactitud, la saturación de capacidad y el tiempo de cómputo del modelo Zoobot en clasificación morfológica de galaxias.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Dark Energy Camera Legacy Survey (DECaLS, bandas grz, escala 0.262 arcsec/píxel) con etiquetas de Galaxy Zoo DECaLS (GZD-5): ~230 000 galaxias totales (~180 000 de entrenamiento con submuestras al 100%, 50%, 25% y 10%; conjunto de prueba filtrado a galaxias con >=34 votos voluntarios).
- **Taxonomía / Variables:** Árbol de decisión de 10 preguntas morfológicas de GZD-5 (Smooth or Featured, Disk Edge On, Has Spiral Arms, Bar, Bulge Size, How Rounded, Edge On Bulge, Spiral Winding, Spiral Arm Count, Merging), evaluadas sobre muestra completa y subconjunto de alta confianza voluntaria.
- **Modelo / Metodología:** Entrenamiento de 24 variantes del modelo Zoobot (arquitectura EfficientNetB0 de Walmsley et al. 2022a con 5.3 millones de parámetros y pérdida Dirichlet-Multinomial, early stopping en GPU Tesla V100S) cruzando 6 esquemas de augmentación (Original, Rotation+Flip, Rotation, Flips, Zoom, None) y 4 fracciones de tamaño de entrenamiento (10%, 25%, 50%, 100%).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Sec. 4.1–4.4 y Tablas 2–4 (pp. 7–11): La configuración None es casi universalmente la peor, con brechas >10% en tareas complejas como Spiral Winding al entrenar con 10% de datos, pero la ganancia de las augmentaciones se reduce drásticamente hacia el 100% de datos por saturación de capacidad del modelo de 5.3M parámetros. La exactitud en Spiral Arm Count es ~20% menor que al distinguir espiral vs elíptica (Sec. 4.2, p. 10) debido a menor fracción de votos (0.37 vs 1.00, Tabla 2) y mayor complejidad visual. Las augmentaciones incrementan fuertemente el costo de entrenamiento en V100S (Tabla 3, p. 11): al 100% de datos, Original toma 07:42 hh:mm frente a 02:51 hh:mm en None (tiempo medio por época ~06:35–06:54 mm:ss, Tabla 4).

## 5. Limitaciones y Brechas Identificadas

Se evalúa únicamente una versión anterior de Zoobot (EfficientNetB0 de 5.3M parámetros) en un único dominio observacional (DECaLS GZD-5), sin comprobar el comportamiento de saturación ni sensibilidad a augmentaciones en Zoobot 2.0 ni ante cambio de dominio entre catálogos distintos.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.2 Antecedentes; 4. Marco metodológico
- **Justificación de congelación Gold:** Evalúa empíricamente 24 configuraciones de Zoobot (6 regímenes de augmentación × 4 tamaños de entrenamiento) sobre 230 000 galaxias de Galaxy Zoo DECaLS, aportando evidencia metodológica directa 2026 sobre límites de saturación de capacidad del modelo Zoobot y variabilidad de desempeño por rasgo morfológico.
- **Citas / datos clave verificados (con sección/página):** 1) Sec. 4.1–4.2 (pp. 7–10): Existe un punto de saturación dependiente de la capacidad de Zoobot (5.3M parámetros) más allá del cual añadir augmentaciones produce retornos marginales mientras multiplica el tiempo de entrenamiento (07:42 vs 02:51 h, Tabla 3). 2) Sec. 4.2 y Tabla 2 (p. 10): La exactitud de Zoobot cae ~20 puntos porcentuales en rasgos finos (conteo de brazos espirales) respecto a la separación básica espiral/elíptica.
