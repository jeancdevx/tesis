# Ficha Bibliográfica: `ciprijanovic2023deepastrouda`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-010` / `REC-0191`
- **Clave BibTeX:** `ciprijanovic2023deepastrouda`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Ćiprijanović, A.; Lewis, A.; Pedro, K.; Madireddy, S.; Nord, B.; Perdue, G. N.; Wild, S. M.
- **Año:** 2023
- **Título:** DeepAstroUDA: semi-supervised universal domain adaptation for cross-survey galaxy morphology classification and anomaly detection
- **Revista / Publicación:** Machine Learning: Science and Technology
- **DOI:** https://doi.org/10.1088/2632-2153/acca5f
- **Cuartil verificado (SCImago SJR):** `Q2`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2023_Ciprijanovic_DeepAstroUDA.pdf`](../pdfs/articulos/2023_Ciprijanovic_DeepAstroUDA.pdf) (`24` págs., `45914` KB)
- **SHA-256:** `9a9912babbf6b4494f0830ac75b82b9a6f8317950e94294f164f074a1db1c35b`
- **Referencia APA 7.ª edición:**
  > Ćiprijanović, A., Lewis, A., Pedro, K., Madireddy, S., Nord, B., Perdue, G. N. y Wild, S. M. (2023). DeepAstroUDA: semi-supervised universal domain adaptation for cross-survey galaxy morphology classification and anomaly detection. *Machine Learning: Science and Technology*. https://doi.org/10.1088/2632-2153/acca5f

## 2. Propósito y Problema Abordado

Desarrollar y validar DeepAstroUDA, un algoritmo semisupervisado de adaptación de dominio universal capaz de generalizar la clasificación morfológica de galaxias entre distintos relevamientos, profundidades y entregas de datos incluso ante clases no solapadas o anomalías desconocidas en el dominio destino.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Tres pares de dominios observacionales/simulados: (1) Mocks LSST Y1 (alto ruido) <-> Y10 (bajo ruido) basados en IllustrisTNG; (2) Cross-survey real SDSS GZ2 (mr<17.0, profundidad r=22.2) -> DECaLS Galaxy10/GZD-3 (mr<17.77, profundidad r=23.6; ~20 000 imágenes por dominio, recortes 256x256); (3) Intra-survey distinta profundidad: SDSS Wide Field -> SDSS Stripe 82 Deep Field (coadds profundos).
- **Taxonomía / Variables:** En LSST: 3 clases (elíptica, espiral y fusión como clase desconocida). En SDSS->DECaLS y SDSS Wide->Deep: 10 clases (9 clases morfológicas de Galaxy10 —disturbed, merging, round smooth, cigar-shaped smooth, barred spiral, unbarred tight/loose spiral, edge-on sin/con bulbo— más lentes gravitacionales fuertes como décima clase anómala desconocida). Métricas: Accuracy, Precision, Recall, F1 y AUC-ROC (promedio de 5 semillas).
- **Modelo / Metodología:** ResNet50 entrenada con split 60:20:20 y pérdida compuesta por entropía cruzada en fuente (L_CE), agrupación adaptativa por vecindario (Adaptive Clustering, L_AC) y separación por entropía (Entropy Separation, L_ES) con sintonización activa de hiperparámetros durante el entrenamiento; comparación frente a entrenamiento regular sin DA y frente al método DANCE.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En SDSS -> DECaLS (10 clases, Tabla 2, p. 12): el entrenamiento regular sin DA colapsa de Source Acc 0.77±0.20 (F1 0.60) a Target Acc 0.43±0.32 (Precision 0.42, Recall 0.33, F1 0.37±0.25), intercambiando clases entre dominios en t-SNE (p. 14); con DeepAstroUDA Target Acc sube +36 pp a 0.79±0.10 (Precision 0.73, Recall 0.81, F1 0.77±0.14) y Source Acc mejora a 0.82±0.09 (clases conocidas ~80% y lentes desconocidas ~90%, p. 15). En SDSS Wide -> Stripe 82 Deep (Tabla 3, p. 17): Target Acc sube +38 pp de 0.43±0.37 (F1 0.43) a 0.81±0.12 (F1 0.80). En LSST Y1<->Y10 (Tabla 1, p. 11): Target Acc sube de 0.36->0.74 (Low->High) y de 0.33->0.73 (High->Low), superando ampliamente a DANCE (0.37 y 0.46; Tabla 4, p. 17).

## 5. Limitaciones y Brechas Identificadas

Evalúa únicamente ResNet50 desde cero/ImageNet sin incluir modelos fundacionales astronómicos como Zoobot; persiste confusión entre clases visualmente cercanas (disturbed vs merging, cigar-shaped smooth vs edge-on sin bulbo; Secc. 5.2 y 6, pp. 14–19) y depende de etiquetas ciudadanas GZ sin contraste frente a catálogos expertos de Hubble.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Estudio de referencia en adaptación de dominio universal (DeepAstroUDA) sobre múltiples escenarios observacionales reales (SDSS GZ2 -> DECaLS Galaxy10 en 10 clases, SDSS Wide -> Stripe 82 Deep y LSST Y1<->Y10), cuantificando caídas de exactitud >30 pp sin adaptación y mejoras de +36 a +40 pp al alinear dominios con clases abiertas.
- **Citas / datos clave verificados (con sección/página):** 1) Sin adaptación de dominio, una ResNet50 entrenada en SDSS GZ2 colapsa al aplicarse a DECaLS Galaxy10 (Acc 0.77 -> 0.43, F1 0.60 -> 0.37) e incluso invierte clases en el espacio latente (espirales barradas solapadas con elípticas redondas), demostrando que las diferencias de profundidad, PSF y escala de píxel rompen la transferibilidad directa (Tabla 2 y Fig. 10, pp. 12 y 14). 2) DeepAstroUDA recupera +36 a +40 puntos de exactitud tanto entre relevamientos distintos (SDSS->DECaLS) como entre campos someros y profundos del mismo telescopio (SDSS Wide->Stripe 82; Tablas 1–3 y Secc. 6, pp. 11–17).
