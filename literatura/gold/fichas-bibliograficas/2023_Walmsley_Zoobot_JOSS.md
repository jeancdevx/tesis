# Ficha Bibliográfica: `walmsley2023zoobot`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-014` / `REC-0013`
- **Clave BibTeX:** `walmsley2023zoobot`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `documentacion-tecnica`
- **Autor(es):** Mike Walmsley; Campbell Allen; Ben Aussel; Micah Bowles; Kasia Gregorowicz; Inigo Val Slijepcevic; Chris J. Lintott; Anna M. M. Scaife; M. Jabłońska; Konstantin Karchev; Denise Lanzieri; Devina Mohan; David O’Ryan; B. S. Bharath Saiguhan; Crisel Suárez; N. Guerra-Varas; Renuka Velu
- **Año:** 2023
- **Título:** Zoobot: Adaptable Deep Learning Models for Galaxy Morphology
- **Revista / Publicación:** The Journal of Open Source Software
- **DOI:** https://doi.org/10.21105/joss.05312
- **Cuartil verificado (JOSS (peer-reviewed software journal, sin SJR)):** `DOC_TECNICA_PR`
- **Estado Open Access:** `diamond`
- **Archivo PDF en Gold:** [`2023_Walmsley_Zoobot_JOSS.pdf`](../pdfs/documentacion-tecnica/2023_Walmsley_Zoobot_JOSS.pdf) (`4` págs., `211` KB)
- **SHA-256:** `409b3c83f5aa03ca42a7fb4af62d000690733d36999dc71007f7c1734b3fb482`
- **Referencia APA 7.ª edición:**
  > Walmsley, M., Allen, C., Aussel, B., Bowles, M., Gregorowicz, K., Slijepcevic, I. V., Lintott, C. J., Scaife, A. M. M., Jabłońska, M., Karchev, K., Lanzieri, D., Mohan, D., O’Ryan, D., Saiguhan, B. S. B., Suárez, C., Guerra-Varas, N. y Velu, R. (2023). Zoobot: Adaptable Deep Learning Models for Galaxy Morphology. *The Journal of Open Source Software*. https://doi.org/10.21105/joss.05312

## 2. Propósito y Problema Abordado

Presentar oficialmente el paquete Python de código abierto Zoobot, que proporciona modelos de aprendizaje profundo preentrenados en morfología galáctica y una API de alto nivel para su ajuste fino y replicación.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Modelos preentrenados en hasta 92 millones de respuestas de voluntarios de Galaxy Zoo cubriendo imágenes de SDSS, Hubble Space Telescope (HST), Hyper Suprime-Cam (HSC) y DESI Legacy Surveys, e integrados en el pipeline de datos de Euclid.
- **Taxonomía / Variables:** Respuestas multitarea del árbol de decisión morfológico de Galaxy Zoo (presencia de rasgos, barras, conteo y enrollamiento de brazos espirales, fusiones, etc.), adaptables mediante fine-tuning a nuevas tareas morfológicas definidas por el usuario.
- **Modelo / Metodología:** Paquete Python con licencia CC BY 4.0 implementado en PyTorch (recomendado: timm para arquitecturas, Pyro para la función de pérdida probabilística personalizada y PyTorch Lightning para entrenamiento multi-GPU) y TensorFlow (con TensorFlow Probability). Ofrece API de alto nivel para carga eficiente de imágenes astronómicas y ajuste fino iterativo de capas profundas.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Summary y Statement of need (pp. 1–2): Artículo técnico de software sin experimentos nuevos propios; sintetiza que los pesos preentrenados de Zoobot (entrenados simultáneamente en hasta 92 millones de respuestas de Galaxy Zoo) permiten lograr mejor desempeño con muchas menos etiquetas nuevas que entrenar desde cero, respaldado en Walmsley et al. (2020, 2022) y O'Ryan et al. (2023).

## 5. Limitaciones y Brechas Identificadas

Como publicación de software técnico (4 páginas), no reporta tablas de desempeño comparativo entre catálogos ni evaluación sobre la taxonomía clásica de Hubble / T-Type bajo inferencia directa en múltiples dominios observacionales.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 1.1 Planteamiento; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Documentación técnica oficial revisada por pares (JOSS) del paquete open-source Zoobot, objeto central de estudio de la tesis; detalla su preentrenamiento multitarea (hasta 92 millones de respuestas de Galaxy Zoo), dominios de aplicación y arquitectura software en PyTorch/timm/Pyro y TensorFlow.
- **Citas / datos clave verificados (con sección/página):** 1) Summary (p. 1): Los modelos incluidos en Zoobot están preentrenados simultáneamente sobre hasta 92 millones de respuestas de Galaxy Zoo y han sido aplicados a SDSS, Hubble, HSC, DESI y el pipeline de Euclid. 2) Acknowledgements (p. 2): La implementación recomendada en PyTorch integra timm para backbones, Pyro para la pérdida probabilística Dirichlet-Multinomial y PyTorch Lightning para entrenamiento escalable.
