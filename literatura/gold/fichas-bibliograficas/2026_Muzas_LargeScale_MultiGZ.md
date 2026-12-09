# Ficha Bibliográfica: `muzas2026largescale`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-051` / `REC-0172`
- **Clave BibTeX:** `muzas2026largescale`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Muzas, T; Misiunas, AVM; Meskauskas, T
- **Año:** 2026
- **Título:** Large-scale performance evaluation of galaxy image classification models trained on small datasets
- **Revista / Publicación:** Nonlinear Analysis: Modelling and Control
- **DOI:** https://doi.org/10.15388/namc.2026.31.47651
- **Cuartil verificado (SCImago SJR / JCR):** `Q2`
- **Estado Open Access:** `diamond`
- **Archivo PDF en Gold:** [`2026_Muzas_LargeScale_MultiGZ.pdf`](../pdfs/articulos/2026_Muzas_LargeScale_MultiGZ.pdf) (`22` págs., `625` KB)
- **SHA-256:** `0eee2b9fb80989fc2cbce817549fa1accd4c9aee0513fd78ed110dd2880d5d3d`
- **Referencia APA 7.ª edición:**
  > Muzas, T., Misiunas, A. y Meskauskas, T. (2026). Large-scale performance evaluation of galaxy image classification models trained on small datasets. *Nonlinear Analysis: Modelling and Control*. https://doi.org/10.15388/namc.2026.31.47651

## 2. Propósito y Problema Abordado

Evaluar cuantitativamente el desempeño a gran escala y la estabilidad estadística (exactitud y F1) de modelos CNN entrenados con fracciones pequeñas de datos sobre un catálogo unificado de cinco proyectos Galaxy Zoo incorporando clases inciertas mediante el índice SCI.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Fusión multi-relevamiento con cruce por coordenadas (radio 0.1 arcsec, Secc. 3.1, p. 5) de Galaxy Zoo 1, Galaxy Zoo 2, Galaxy Zoo: Hubble, CANDELS y DECaLS, conformando tres conjuntos masivos: 800 448 galaxias (2 clases), 762 620 (3 clases) y 719 133 (5 clases), preservando consistencia de clase entre proyectos (p. 3, 5).
- **Taxonomía / Variables:** Spiral Certainty Index (SCI) derivado de fracciones de voto ciudadanas y discretizado en 2, 3 y 5 clases (incluyendo clases intermedias inciertas cuando los voluntarios no alcanzan consenso pleno), evaluado mediante mediana y desviación absoluta mediana (MAD) de exactitud y F1 en 10 particiones Monte Carlo.
- **Modelo / Metodología:** Evaluación comparativa de tres arquitecturas (Cavanagh, ResNet50 y EfficientNetV2S) entrenadas sobre 7 fracciones progresivas del conjunto (0.4% a 46.4%) y validadas en el resto mediante validación cruzada Monte Carlo de 10 pliegues, con y sin aumentación estándar (rotación, volteo, zoom, ruido) y parada temprana (Secc. 4–5, p. 13–16).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En 2 clases (Tabla 4, p. 14), al 46.4% con aumentación, Cavanagh, ResNet50 y EfficientNetV2S logran 90.69%/91.96%, 90.58%/91.90% y 90.68%/91.94% (exactitud/F1), pero Cavanagh y ResNet50 sobreajustan por debajo del 4.6% (40 022 imágenes). En 3 clases (Tabla 5a, p. 16), EfficientNetV2S aumentado alcanza 81.42% exactitud / 75.97% F1 (46.4%) y es la arquitectura más estable (solo sobreajusta en 2 clases con 0.4% = 3 715 imágenes sin aumentación). En 5 clases (Tabla 5b, p. 16), la exactitud máxima baja a ~67.00%. Se recomienda un umbral mínimo de 71 913 imágenes (10% del conjunto de 5 clases) para estabilizar métricas en las tres arquitecturas (Abstract, p. 1).

## 5. Limitaciones y Brechas Identificadas

El índice SCI colapsa la taxonomía a un eje unidimensional espiral-elíptica (con incertidumbre) sin modelar subtipos completos de Hubble/T-Type; además filtra galaxias con discrepancia de SCI entre relevamientos (p. 5) en lugar de analizar el desplazamiento de dominio entre cada telescopio por separado, y no incluye modelos preentrenados astronómicos como Zoobot.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_4_metricas_catalogos`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: benchmark a gran escala multi-catálogo (combinando GZ1, GZ2, Hubble, CANDELS y DECaLS en hasta 800 448 galaxias únicas) que introduce el Spiral Certainty Index (SCI) para manejar incertidumbre de consenso y evalúa la estabilidad de exactitud y F1 de Cavanagh, ResNet50 y EfficientNetV2S frente a fracciones pequeñas de entrenamiento.
- **Citas / datos clave verificados (con sección/página):** En la Secc. 3 (p. 5), los autores destacan explícitamente que una misma galaxia presente en múltiples proyectos Galaxy Zoo puede recibir clasificaciones discrepantes debido a diferencias de calidad de imagen entre relevamientos; asimismo, las Tablas 4 y 5 (p. 14, 16) demuestran cómo el incremento de granularidad (de 2 a 5 clases incluyendo casos ambiguos) reduce la exactitud global de ~90.7% a ~67%.
