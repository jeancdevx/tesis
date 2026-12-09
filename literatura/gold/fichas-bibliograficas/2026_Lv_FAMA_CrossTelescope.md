# Ficha Bibliográfica: `lv2026fama`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-003` / `REC-0452`
- **Clave BibTeX:** `lv2026fama`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Lv, Jiameng; Li, Xu; Cao, Liang; Gao, Xi; Li, Nan; Fu, Mingxiang; Li, Yushan; Duan, Manni; Jia, Peng
- **Año:** 2026
- **Título:** FAMA—A Scalable Foundational Astronomical Masked Autoencoder for Astronomical Image Analysis
- **Revista / Publicación:** The Astrophysical Journal Supplement Series
- **DOI:** https://doi.org/10.3847/1538-4365/ae4509
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold`
- **Archivo PDF en Gold:** [`2026_Lv_FAMA_CrossTelescope.pdf`](../pdfs/articulos/2026_Lv_FAMA_CrossTelescope.pdf) (`11` págs., `23499` KB)
- **SHA-256:** `014765aafd0d958b8fe2179aeaae2f7b5c8f31813d5d3688e06f822f88c1aa45`
- **Referencia APA 7.ª edición:**
  > Lv, J., Li, X., Cao, L., Gao, X., Li, N., Fu, M., Li, Y., Duan, M. y Jia, P. (2026). FAMA—A Scalable Foundational Astronomical Masked Autoencoder for Astronomical Image Analysis. *The Astrophysical Journal Supplement Series*. https://doi.org/10.3847/1538-4365/ae4509

## 2. Propósito y Problema Abordado

Desarrollar FAMA, un modelo fundacional astronómico escalable basado en Masked Autoencoders (MAE) preentrenado en grandes volúmenes de imágenes no etiquetadas de DESI, y evaluar su transferibilidad cross-telescope hacia SDSS y tareas downstream (morfología galáctica, lentes gravitacionales y corrimiento al rojo fotométrico).

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Preentrenamiento autosupervisado: 0.5M a 2M imágenes no etiquetadas de DESI DR9. Evaluación morfológica in-domain: galaxy-desi (70 132 entrenamiento y 3 999 prueba en 8 clases, Tabla 1, p. 4). Evaluación cross-telescope: galaxy-sdss (23 037 entrenamiento y 5 754 prueba en 5 clases de GZ2/SDSS siguiendo Zhu et al. 2019, p. 4) y redshift-sdss (41 650 galaxias SDSS DR12 en 5 bandas u,g,r,i,z).
- **Taxonomía / Variables:** En galaxy-desi: 8 clases morfológicas (round elliptical, in-between elliptical, cigar-shaped elliptical, edge-on, barred spirals, unbarred spirals, irregular sin fusión, merger). En galaxy-sdss (cross-telescope): 5 clases (completely round smooth, in-between smooth, cigar-shaped smooth, edge-on y spiral). Métricas: Top-1 Accuracy (%) en linear probing, fine-tuning y few-shot (200 a 16 000 muestras).
- **Modelo / Metodología:** Arquitectura asimétrica encoder–decoder MAE sobre backbones ViT-Base (86M parámetros), ViT-Large (303M) y ViT-Huge (680M, Tabla 7, p. 10) con reconstrucción MSE por parches normalizados, pooling promedio global y ajuste fino supervisado en destino; comparado contra entrenamiento desde cero (ResNet-50, ViT-B), ImageNet-1K (supervisado y MAE), LVM (Swin), Stein (ResNet-50) y AstroCLIP (ViT-L).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En evaluación cross-telescope DESI -> SDSS (Tabla 4, p. 8): FAMA alcanza 96.02% (ViT-H), 95.25% (ViT-B) y 94.66% (ViT-L) en clasificación morfológica de SDSS, superando a Scratch ResNet-50 (85.46%), Scratch ViT-B (87.38%), Sc-Net (89.13%), AstroCLIP (93.03%), LVM (93.48%) y empatando/superando a Stein (95.26%). En comparación de estrategias de preentrenamiento con ViT-B (Tabla 5, p. 9): FAMA DESI-1M alcanza 87.23% en galaxy-desi y 96.00% en galaxy-sdss frente a inicialización aleatoria (67.27% y 87.38%), ImageNet-1K supervisado (86.44% y 94.96%) e ImageNet-1K MAE (82.82% y 94.35%). Al escalar a DESI-2M (Tabla 6, p. 9), ViT-H sube a 89.24% en galaxy-desi.

## 5. Limitaciones y Brechas Identificadas

Los autores reconocen (Secc. 5, p. 10) que emplean un MAE canónico sin modelar explícitamente incertidumbres de medición ni bajo SNR, que los protocolos estándar de transfer learning exhiben eficacia variable y que los modelos preentrenados siguen siendo susceptibles a sesgos intrínsecos de desbalance en los datos de entrenamiento; además no compara directamente contra Zoobot ni evalúa tipos de Hubble/T-Type.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Presenta el modelo fundacional autosupervisado FAMA (MAE sobre ViT-B/L/H preentrenado en hasta 2 millones de imágenes DESI) con evaluación explícita cross-telescope DESI->SDSS en clasificación morfológica (96.02% vs 87.38% scratch y 93.03% AstroCLIP), aportando evidencia de frontera 2026 sobre preentrenamiento astronómico multi-dominio frente al paradigma supervisado.
- **Citas / datos clave verificados (con sección/página):** 1) El preentrenamiento autosupervisado sobre imágenes astronómicas de un telescopio (DESI-1M) supera al preentrenamiento equivalente en ImageNet-1K al transferirse a otro telescopio (SDSS: 96.00% vs 94.35% MAE-IN1K y 87.38% desde cero; Tabla 5, p. 9). 2) Incluso los modelos fundacionales astronómicos escalables requieren algoritmos de adaptación especializados para manejar incertidumbre fotométrica, bajo SNR y sesgos de desbalance entre instrumentos (Secc. 5, p. 10).
