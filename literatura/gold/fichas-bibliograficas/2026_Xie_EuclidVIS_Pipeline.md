# Ficha Bibliográfica: `xie2026euclidvis`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-053` / `REC-0456`
- **Clave BibTeX:** `xie2026euclidvis`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Xie, Jinhui; Xu, Yunfei; Zhang, Zhen; Chen, Lang; Cui, Chenzhou
- **Año:** 2026
- **Título:** Making Euclid VIS Imaging AI-ready: A Scalable Pipeline for Morphology, Anomaly Detection, and Similarity Search
- **Revista / Publicación:** The Astrophysical Journal Supplement Series
- **DOI:** https://doi.org/10.3847/1538-4365/aea223
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2026_Xie_EuclidVIS_Pipeline.pdf`](../pdfs/articulos/2026_Xie_EuclidVIS_Pipeline.pdf) (`23` págs., `12097` KB)
- **SHA-256:** `b1df371fe8d30888a6e84727a6836a2d136a561af113abc55eaeb715bf63d753`
- **Referencia APA 7.ª edición:**
  > Xie, J., Xu, Y., Zhang, Z., Chen, L. y Cui, C. (2026). Making Euclid VIS Imaging AI-ready: A Scalable Pipeline for Morphology, Anomaly Detection, and Similarity Search. *The Astrophysical Journal Supplement Series*. https://doi.org/10.3847/1538-4365/aea223

## 2. Propósito y Problema Abordado

Construir un pipeline reproducible y escalable que estandariza recortes Euclid VIS y extrae embeddings DINOv2 ViT-S/14 sobre la muestra Galaxy Zoo Euclid Q1, estableciendo protocolos cuantitativos de evaluación para regresión, clasificación con pocas etiquetas, anomalías y recuperación por similitud.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Euclid Quick Data Release 1 (Q1) VIS acoplado al catálogo visual Galaxy Zoo Euclid (Q1) con etiquetas predichas por Zoobot: 380 111 objetos únicos de catálogo, 365 513 recortes estandarizados (224x224) y embeddings de 384 dimensiones, y 365 504 emparejamientos únicos sin duplicados (Abstract p. 1, Secc. 2 y Tabla 1 p. 3–5).
- **Taxonomía / Variables:** Subconjuntos de evaluación de alto consenso derivados de fracciones de voto estimadas por Zoobot en Galaxy Zoo Euclid Q1 (cuatro tareas de clasificación incluyendo espirales fuertemente desbalanceadas, y cuatro cantidades de catálogo para sondeo de regresión).
- **Modelo / Metodología:** Extracción de representaciones congeladas con Vision Transformer preentrenado DINOv2 ViT-S/14 (384D) producidas a 2.12 recortes/s (~48 h total), evaluadas mediante sondas lineales ridge (R²), MLP sobre embeddings congelados y fine-tuning limitado del bloque final bajo presupuesto etiquetado del 1% (incluyendo validación), reportando macro-F1 (Abstract p. 1, Secc. 3 p. 5).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Las sondas ridge retenidas alcanzan R² = 0.377–0.596 en cuatro magnitudes de catálogo. Con un 1% de presupuesto etiquetado, el MLP sobre embeddings congelados logra macro-F1 = 0.802–0.861 en tres tareas morfológicas, pero cae a 0.484 en la tarea fuertemente desbalanceada de espirales; el fine-tuning limitado del último bloque obtiene macro-F1 = 0.810–0.850 en las tres tareas y mejora a 0.520 en espirales (Abstract, p. 1).

## 5. Limitaciones y Brechas Identificadas

Evalúa únicamente representaciones DINOv2 de dominio general sobre un solo relevamiento (Euclid VIS Q1) tomando las salidas de Zoobot como verdad de referencia interna, sin evaluar transferencia inter-relevamiento ni correspondencia con la taxonomía Hubble–de Vaucouleurs.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_4_metricas_catalogos`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: establece en ApJS Q1 (2026) un pipeline escalable y contratos reproducibles de evaluación sobre 365 513 recortes de Euclid VIS (usando predicciones de Zoobot de Galaxy Zoo Euclid Q1 como etiquetas) con embeddings preentrenados DINOv2 ViT-S/14, documentando macro-F1, R² y caída severa por desbalance en espirales.
- **Citas / datos clave verificados (con sección/página):** El Abstract (p. 1) y la Secc. 2 (p. 2–3) proporcionan un estándar reproducible de separación de contratos de datos y demuestran por qué el macro-F1 es indispensable frente a la exactitud global: en la clase desbalanceada de espirales de Euclid VIS el macro-F1 desciende a 0.484–0.520 incluso cuando otras tareas superan 0.80.
