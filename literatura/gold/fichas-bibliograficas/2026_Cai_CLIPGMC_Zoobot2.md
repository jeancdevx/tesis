# Ficha Bibliográfica: `cai2026clipgmc`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-001` / `REC-0033`
- **Clave BibTeX:** `cai2026clipgmc`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Cai, Handa; Chen, Weibin
- **Año:** 2026
- **Título:** CLIP-GMC: Contrastive Language-image Pretraining Model for Few-shot Galaxy Morphology Classification
- **Revista / Publicación:** The Astronomical Journal
- **DOI:** https://doi.org/10.3847/1538-3881/ae37eb
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold`
- **Archivo PDF en Gold:** [`2026_Cai_CLIPGMC_Zoobot2.pdf`](../pdfs/articulos/2026_Cai_CLIPGMC_Zoobot2.pdf) (`15` págs., `1396` KB)
- **SHA-256:** `6dad6bf964429e84cbb5f08bfdcc730d897954f842987cf1887e700c35f2da14`
- **Referencia APA 7.ª edición:**
  > Cai, H. y Chen, W. (2026). CLIP-GMC: Contrastive Language-image Pretraining Model for Few-shot Galaxy Morphology Classification. *The Astronomical Journal*. https://doi.org/10.3847/1538-3881/ae37eb

## 2. Propósito y Problema Abordado

Proponer el marco contrastivo visión-lenguaje CLIP-GMC preentrenado con pares imagen-texto sintéticos derivados del árbol de decisiones de Galaxy Zoo 2 (SDSS) y evaluar su generalización cross-dataset y eficiencia few-shot frente a modelos supervisados y a Zoobot2 (GZ2 y GZ-Evo).

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Preentrenamiento: SDSS Galaxy Zoo 2 (62 529 imágenes RGB 424x424 filtradas con umbral tau=0.55 y submuestreo balanceado). Evaluación cross-dataset: Galaxy10 DECaLS (DESI Legacy Imaging Surveys, 17 736 imágenes RGB 256x256, 10 clases desbalanceadas) y Galaxy MNIST (DECaLS DR1/DR2 Campaign A, 10 000 imágenes RGB 224x224, 4 clases balanceadas).
- **Taxonomía / Variables:** Taxonomía jerárquica de Galaxy Zoo 2 (11 preguntas morfológicas convertidas en descripciones textuales), 10 clases morfológicas de Galaxy10 DECaLS (disturbed, merging, round smooth, in-between round smooth, cigar-shaped smooth, barred spiral, unbarred tight/loose spiral, edge-on con/sin bulbo) y 4 clases de Galaxy MNIST. Métricas: Accuracy y Macro-F1 (5 corridas independientes).
- **Modelo / Metodología:** Arquitectura CLIP con codificador visual ViT-B/16 y codificador textual Transformer proyectados a un espacio compartido de 512 dimensiones; preprocesamiento con apertura morfológica 3x3, recorte central al 80% y rotaciones aleatorias de 360 grados. Comparación directa contra ResNet101, ViT-B/16, ConvNeXt-B (ImageNet-1K) y Zoobot2 (ConvNeXt-B preentrenado en GZ2 y GZ-Evo) con fracciones de entrenamiento de 100%, 50%, 10%, 1% y escenarios zero/one/five/ten-shot.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En Galaxy10 DECaLS (Tabla 4, p. 10): con 100% de datos Zoobot2 (GZ-Evo) lidera en exactitud con 0.8670 (SD 0.0027) y Zoobot2 (GZ2) logra 0.8559 frente a CLIP-GMC 0.8431 (Macro-F1 0.8396) y ConvNeXt-B 0.8431 (0.8250); con 10% Zoobot2 (GZ-Evo) obtiene 0.8493 vs CLIP-GMC 0.8031; pero con 1% de datos Zoobot2 (GZ-Evo) cae a 0.5988 y Zoobot2 (GZ2) a 0.6394 frente a CLIP-GMC 0.7203 (Macro-F1 0.6991). En few-shot G10D (Tabla 3, p. 8): Zoobot2 (GZ-Evo) cae a 0.0946 (5-shot) y 0.3607 (10-shot), mientras CLIP-GMC logra 0.5833 (zero-shot) y 0.6000 (1-shot). En Galaxy MNIST (Tabla 5, p. 11): al 100% Zoobot2 (GZ-Evo) obtiene 0.9448 vs CLIP-GMC 0.9321, pero al 1% Zoobot2 (GZ-Evo) colapsa a 0.2650 y Zoobot2 (GZ2) a 0.4297 frente a CLIP-GMC 0.8896 (Macro-F1 0.8889).

## 5. Limitaciones y Brechas Identificadas

Las matrices de confusión (Fig. 7, Secc. 5.3, p. 12) revelan persistente confusión en clases morfológicamente ambiguas o minoritarias: disturbed (recall 43.4%), cigar-shaped smooth (65.3%, con 20.3% confundidas con edge-on con bulbo) y espirales tight vs loose (14.9% y 9.8% de confusión mutua). No evalúa la escala continua T-Type ni catálogos expertos de Hubble, y las métricas Macro-F1 de Zoobot2 no fueron reportadas en las Tablas 4–5.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Evalúa directamente la transferencia cross-dataset desde SDSS Galaxy Zoo 2 hacia Galaxy10 DECaLS (10 clases) y Galaxy MNIST (4 clases) comparando explícitamente Zoobot2 (GZ-Evo y GZ2, backbone ConvNeXt-B) frente a CLIP-GMC en regímenes de 100% a 1% y few-shot. Aporta métricas verificables de exactitud y macro-F1 que evidencian la alta precisión de Zoobot2 con abundancia de datos pero su colapso severo ante escasez extrema en el dominio destino.
- **Citas / datos clave verificados (con sección/página):** 1) En transferencia SDSS->DECaLS con abundancia de datos (100%), Zoobot2 (GZ-Evo) supera a los baselines supervisados y a CLIP-GMC (0.8670 vs 0.8431 en G10D; 0.9448 vs 0.9321 en Galaxy MNIST), pero al reducir etiquetas al 1% o few-shot sufre sobreajuste/olvido catastrófico cayendo a 0.5988 en G10D y 0.2650 en Galaxy MNIST (Secc. 5.2, Tablas 3–5, pp. 8–11). 2) El filtrado por certeza (tau=0.55) y submuestreo balanceado más que duplica el desempeño zero-shot en dominio destino (G10D 0.5833 vs 0.2462; Secc. 5.4, p. 14).
