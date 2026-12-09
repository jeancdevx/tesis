# Ficha Bibliográfica: `rehemtulla2026pretraining`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-018` / `REC-0459`
- **Clave BibTeX:** `rehemtulla2026pretraining`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Rehemtulla, Nabeel; Miller, Adam A.; Walmsley, Mike; Shah, Ved G.; Jegou du Laz, Theophile; Coughlin, Michael W.; Sasli, Argyro; Bloom, Joshua; Fremling, Christoffer; Graham, Matthew J.; et al.
- **Año:** 2026
- **Título:** Pre-training Vision Models for the Classification of Alerts from Wide-field Time-domain Surveys
- **Revista / Publicación:** Publications of the Astronomical Society of the Pacific
- **DOI:** https://doi.org/10.1088/1538-3873/ae50bc
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `hybrid;green_arxiv`
- **Archivo PDF en Gold:** [`2026_Rehemtulla_Pretraining_GalaxyZoo_ImageNet.pdf`](../pdfs/articulos/2026_Rehemtulla_Pretraining_GalaxyZoo_ImageNet.pdf) (`15` págs., `9383` KB)
- **SHA-256:** `ba7f0b5c1e149d298a4a5337107c5bc2e1c83270518ded79c097266f20f8b17a`
- **Referencia APA 7.ª edición:**
  > Rehemtulla, N., Miller, A. A., Walmsley, M., Shah, V. G., Jegou du Laz, T., Coughlin, M. W., Sasli, A., Bloom, J., Fremling, C., Graham, M. J. y al., E. (2026). Pre-training Vision Models for the Classification of Alerts from Wide-field Time-domain Surveys. *Publications of the Astronomical Society of the Pacific*. https://doi.org/10.1088/1538-3873/ae50bc

## 2. Propósito y Problema Abordado

Evaluar sistemáticamente el impacto del régimen de preentrenamiento (Galaxy Zoo/Zoobot vs ImageNet-1k vs entrenamiento desde cero), la arquitectura (ConvNeXt-pico vs MaxViT-tiny vs CNN personalizada) y el tamaño del conjunto de entrenamiento bajo distintos grados de desplazamiento de dominio (ZTF vs DESI Legacy DR10) en clasificación de imágenes astronómicas.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Preentrenamiento: Galaxy Zoo/Zoobot (~842,000 imágenes de 5 observatorios: SDSS, HST, DESI Legacy, UKIDSS, etc.) vs ImageNet-1k (~1.28 millones de imágenes). Dominios de ajuste fino y evaluación: (1) ZTF Bright Transient Survey (769,056 alertas de 25,609 fuentes en canales ciencia-referencia-diferencia, 63×63", 1"/px, alto domain shift); (2) DESI Legacy Imaging Surveys DR10 en bandas color grz remuestreadas a 63×63" y 1"/px (~78% de cobertura solapada, menor domain shift).
- **Taxonomía / Variables:** Clasificación binaria supervisada de candidatos a transitorios extragalácticos brillantes (m_peak ≤ 18.5 mag) frente a fuentes rechazadas/artefactos (estrellas variables, AGN, asteroides, alertas bogus), evaluada en 4 tamaños muestrales (5%, 10%, 50% y 100%) en modo unimodal (solo imagen) y multimodal (imagen + metadatos).
- **Modelo / Metodología:** Diseño factorial completo (Fig. 1, p. 3): ConvNeXt-pico (8.5M parámetros) y MaxViT-tiny (28.5M parámetros) de timm/Hugging Face (mwalmsley), con cabeza MLP de 3 capas, optimizador AdamW, calentamiento lineal + decaimiento coseno, barrido bayesiano de hiperparámetros (<60 ensayos por configuración) y 5 corridas finales con semillas distintas; comparación de throughput/memoria (NVIDIA A30 GPU y 12 núcleos Intel Xeon Gold 6338 CPU) y embeddings UMAP + Isolation Forest.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En modelos unimodales de imagen (Sección 3, Fig. 2, p. 7): el preentrenamiento en Galaxy Zoo (Zoobot) supera consistentemente a ImageNet y al entrenamiento desde cero en ambos dominios. En ZTF, Galaxy Zoo MaxViT logra el máximo desempeño (hasta ~0.025 ROC AUC sobre la CNN base y mediana de ~0.01 ROC AUC sobre ImageNet). En DESI Legacy DR10 (menor distribution shift por formato RGB zrg), la ganancia relativa del preentrenamiento frente a entrenar desde cero crece a ~0.04 ROC AUC frente a ~0.01 en ZTF. En costo computacional (Tabla 2, p. 9): ConvNeXt alcanza 6,622.3 alertas/s en GPU, 874.6 alertas/s en CPU y 62.7 MB de memoria pico (6.4× más rápido en CPU y 5.5× menos memoria que la CNN personalizada; 20.2× más rápido en CPU y 16.7× menos memoria que MaxViT: 459.0 GPU, 43.2 CPU, 1,045.6 MB).

## 5. Limitaciones y Brechas Identificadas

La tarea destino es clasificación de alertas transitorias y no clasificación morfológica en taxonomía de Hubble/T-Type; además, el ~22% de alertas ZTF carece de cobertura en DESI Legacy DR10 (principalmente bajas latitudes galácticas), lo que impide comparar métricas absolutas directamente entre ambos dominios y obliga a interpretar solo ganancias relativas entre regímenes de preentrenamiento (Sección 2.3, pp. 5–6).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Evidencia de élite verificada a texto completo (PASP 2026, coautoría de Mike Walmsley): realiza la comparación experimental más limpia y rigurosa entre preentrenamiento en Galaxy Zoo (modelos Zoobot de Walmsley et al. 2024 sobre ~842,000 galaxias de 5 observatorios), preentrenamiento en ImageNet-1k y entrenamiento desde cero en dos arquitecturas modernas (ConvNeXt-pico y MaxViT-tiny) frente a una CNN personalizada, evaluando explícitamente dos dominios con distinto grado de distribution shift (recortes ciencia-referencia-diferencia de ZTF vs recortes RGB grz de DESI Legacy DR10) e incluyendo métricas de costo computacional (GPU/CPU/memoria) y análisis UMAP.
- **Citas / datos clave verificados (con sección/página):** 1) Sección 3 (p. 7): «In these experiments [Legacy Survey], the relative performance gain from pre-training (~0.04) is much larger than in the experiments fine-tuning on ZTF alert cutouts (~0.01). We posit that this is a product of the reduced data shift between the fine-tuning and pre-training datasets.» 2) Sección 6 (p. 11): el preentrenamiento en Galaxy Zoo supera a ImageNet incluso ante tres brechas de dominio simultáneas (esquema de canales no-RGB, galaxias descentradas o ausentes y distintas propiedades de ruido/detector).
