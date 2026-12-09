# Ficha Bibliográfica: `walmsley2022representations`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-028` / `REC-0015`
- **Clave BibTeX:** `walmsley2022representations`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Mike Walmsley; Anna M. M. Scaife; Chris J. Lintott; Michelle Lochner; Verlon Etsebeth; Tobias Géron; H. J. Dickinson; L. Fortson; Sandor Kruk; Karen L. Masters; Kameswara Bharadwaj Mantha; Brooke D. Simmons
- **Año:** 2022
- **Título:** Practical galaxy morphology tools from deep supervised representation learning
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stac525
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `hybrid;green_arxiv`
- **Archivo PDF en Gold:** [`2022_Walmsley_Zoobot_Representations.pdf`](../pdfs/articulos/2022_Walmsley_Zoobot_Representations.pdf) (`22` págs., `5108` KB)
- **SHA-256:** `8173db30f0f4618277c079f69b46ef0d4c0f8a46bf7ee8b542998aa7a11ed87f`
- **Referencia APA 7.ª edición:**
  > Walmsley, M., Scaife, A. M. M., Lintott, C. J., Lochner, M., Etsebeth, V., Géron, T., Dickinson, H. J., Fortson, L., Kruk, S., Masters, K. L., Mantha, K. B. y Simmons, B. D. (2022). Practical galaxy morphology tools from deep supervised representation learning. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stac525

## 2. Propósito y Problema Abordado

Demostrar que una CNN entrenada simultáneamente para responder todas las preguntas morfológicas de Galaxy Zoo DECaLS aprende representaciones semánticas generales transferibles a búsqueda de similitud, detección de anomalías y nuevas tareas de clasificación morfológica mediante fine-tuning.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Preentrenamiento en Galaxy Zoo DECaLS (314 000 galaxias de DECaLS, bandas grz); evaluación de transferencia inter-relevamiento en detección de anomalías 'Odd' sobre Galaxy Zoo 2 (SDSS) y en clasificación de galaxias anilladas sobre DECaLS (6 962 galaxias con anillos, balanceadas).
- **Taxonomía / Variables:** Representación interna de 1 280 dimensiones extraída de la capa previa a la salida de EfficientNetB0 entrenada en el árbol completo GZ DECaLS (rasgos, barras fuertes/débiles, brazos espirales, tamaño de bulbo, inclinación), evaluada en etiquetas libres de similitud, anomalías (Odd, Merger, Ring, Irregular) y clasificación binaria de anillos.
- **Modelo / Metodología:** Arquitectura EfficientNetB0 preentrenada multitarea en todas las preguntas GZ DECaLS (lanzada como paquete Python zoobot). Se compara en transfer learning contra preentrenamiento ImageNet, preentrenamiento en tarea única ('Smooth or Featured') y entrenamiento desde cero, variando el tamaño muestral (10^1 a ~7×10^3 anillos) y la profundidad de descongelamiento (Frozen, Top, Blocks 6+, Blocks 4+, All).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Tabla 1 (p. 11) y Sec. 4.2 / Figs. 7–9 (pp. 14–16): En detección de anomalías sobre GZ2 (SDSS, transferencia desde DECaLS), CNN+GP alcanza Average Precision 0.55 ± 0.10 y exactitud 100% en top-50 y 87% ± 11% en top-200 frente al baseline Astronomaly (AP 0.16 ± 0.02, top-200 40% ± 7%). En DECaLS, CNN+GP logra AP 0.58 ± 0.20 en Mergers, 0.63 ± 0.11 en Rings y 0.58 ± 0.04 en Irregulars (donde el baseline fallaba). En transfer learning para anillos (Fig. 9, p. 16), el modelo preentrenado multitarea GZ DECaLS incluso congelado supera a ImageNet y tarea única totalmente ajustados (~85–90% vs ~70% congelado / ~85% ajustado), manteniéndose superior hasta el conjunto completo de 6 962 anillos.

## 5. Limitaciones y Brechas Identificadas

La transferencia entre relevamientos (DECaLS → GZ2 SDSS) se demuestra solo cualitativamente/en detección de anomalías ('Odd'), sin cuantificar sistemáticamente cambios de desempeño de Zoobot en clasificación morfológica multi-clase tipo Hubble / T-Type a través de distintos catálogos observacionales.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Artículo metodológico seminal que fundamenta el paradigma de representaciones supervisadas multitarea de Zoobot sobre Galaxy Zoo DECaLS, demostrando empíricamente que sus pesos preentrenados superan a ImageNet y al entrenamiento desde cero en transfer learning y que las representaciones se transfieren entre relevamientos (DECaLS → GZ2 SDSS).
- **Citas / datos clave verificados (con sección/página):** 1) Sec. 4.2 y Fig. 9 (p. 16): Incluso con todas las capas convolucionales congeladas, la representación multitarea de Zoobot supera a ImageNet y al preentrenamiento de tarea única tras fine-tuning completo, demostrando que el aprendizaje multitarea en GZ produce características intrínsecamente más transferibles. 2) Sec. 5 (p. 17): Los autores plantean que los modelos preentrenados en tareas amplias son relativamente transferibles entre relevamientos (DECaLS → SDSS/GZ2), aunque adaptar con etiquetas del dominio objetivo podría mejorar el desempeño.
