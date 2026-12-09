# Ficha Bibliográfica: `cavanagh2021morphological`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-029` / `REC-0110`
- **Clave BibTeX:** `cavanagh2021morphological`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Cavanagh, Mitchell K.; Bekki, Kenji; Groves, Brent A.
- **Año:** 2021
- **Título:** Morphological classification of galaxies with deep learning: comparing 3-way and 4-way CNNs
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stab1552
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `green;green_arxiv`
- **Archivo PDF en Gold:** [`2021_Cavanagh_Hubble_CNN_3Way4Way.pdf`](../pdfs/articulos/2021_Cavanagh_Hubble_CNN_3Way4Way.pdf) (`18` págs., `3648` KB)
- **SHA-256:** `2d4c01caf0ed8e49c110e5c89624e1682d2d318be7461091f8d0abee54cc518a`
- **Referencia APA 7.ª edición:**
  > Cavanagh, M. K., Bekki, K. y Groves, B. A. (2021). Morphological classification of galaxies with deep learning: comparing 3-way and 4-way CNNs. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stab1552

## 2. Propósito y Problema Abordado

Diseñar y comparar arquitecturas CNN directas, binarias y jerárquicas para clasificar galaxias en 3 y 4 clases fundamentales de la secuencia de Hubble (E, S0, Sp e Irr+Misc) usando imágenes monocromáticas de SDSS y verificar su generalización sobre un subconjunto de Galaxy Zoo.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Catálogo visual experto de Nair & Abraham (2010) con 14 034 galaxias de SDSS DR4 (imágenes monocromáticas banda g, tamaños 100×100 y 200×200 píxeles), más verificación externa sobre subconjunto de galaxias de Galaxy Zoo.
- **Taxonomía / Variables:** Taxonomía clásica de Hubble agrupada desde T-Type de Nair & Abraham (2010): esquema de 3 clases (Elípticas E, Lenticulares S0, Espirales Sp) y esquema de 4 clases (E, S0, Sp e Irregulares/Misceláneas Irr+Misc), evaluadas mediante exactitud, precisión, recall y F1-score por clase.
- **Modelo / Metodología:** Comparación de arquitecturas CNN (C1, Dieleman y la propuesta C2 de 4 bloques convolucionales) entrenadas con aumentación de datos bajo tres paradigmas: clasificación directa multiclase (3-way y 4-way), clasificadores binarios por pares y clasificación jerárquica.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Tablas 2–3 (pp. 7–9) y Sec. 5 (p. 17): La red C2 (200×200) logra la mejor exactitud de 84% en 3 clases (F1 ponderado 0.83: Sp F1=0.92, E F1=0.79, S0 F1=0.62) y 81%–83% en 4 clases (Tabla 2 reporta 83% mejor corrida; Sec. 5 reporta 81% típico; Tabla 3 F1 ponderado 0.80: Sp F1=0.90, E F1=0.81, S0 F1=0.60, Irr+M F1=0.35 con recall 0.27). En clasificadores binarios, distingue E vs Sp con 98% de exactitud, mientras Sp vs Irr cae a 78%. La inferencia de prueba toma <5 s en una GPU GTX 1080Ti.

## 5. Limitaciones y Brechas Identificadas

Emplea únicamente imágenes monocromáticas de un solo relevamiento (SDSS DR4), entrena CNN pequeñas desde cero sin aprovechar modelos fundacionales preentrenados como Zoobot, y evidencia la confusión persistente en clases de transición (S0) y minoritarias (Irr+M, F1=0.35) al usar únicamente información fotométrica de una banda.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 4. Marco metodológico
- **Justificación de congelación Gold:** Antecedente 2021 directo sobre clasificación morfológica de la taxonomía de Hubble en 3 clases (E, S0, Sp) y 4 clases (E, S0, Sp, Irr+Misc) sobre las 14 034 galaxias clasificadas visualmente por Nair & Abraham (2010), con verificación cruzada en Galaxy Zoo, cuantificando la dificultad específica de las galaxias lenticulares (S0) e irregulares y el impacto de imágenes monocromáticas vs color.
- **Citas / datos clave verificados (con sección/página):** 1) Tabla 3 (p. 9) y Sec. 5 (p. 17): En taxonomía de Hubble de 4 clases sobre Nair & Abraham (2010), mientras las espirales (F1=0.90) y elípticas (F1=0.81) se clasifican con alta fiabilidad, las lenticulares S0 (F1=0.60) e irregulares (F1=0.35) concentran los mayores errores. 2) Sec. 4.6 (p. 17): El uso de una sola banda limita la separación de galaxias irregulares más azules y la distinción fina entre E y S0.
