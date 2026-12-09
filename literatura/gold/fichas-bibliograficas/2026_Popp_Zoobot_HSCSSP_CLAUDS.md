# Ficha Bibliográfica: `popp2026clumps`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-017` / `REC-0462`
- **Clave BibTeX:** `popp2026clumps`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Popp, Jürgen J.; Dickinson, Hugh; Serjeant, Stephen; Fortson, Lucy F.; Géron, Tobias; Simmons, Brooke D.; Mehta, Vihang
- **Año:** 2026
- **Título:** Star-forming clump detection in nearby galaxies using faster R-CNN and ugrizy imaging data from CLAUDS and HSC-SSP
- **Revista / Publicación:** RAS Techniques and Instruments
- **DOI:** https://doi.org/10.1093/rasti/rzag051
- **Cuartil verificado (SCImago SJR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2026_Popp_Zoobot_HSCSSP_CLAUDS.pdf`](../pdfs/articulos/2026_Popp_Zoobot_HSCSSP_CLAUDS.pdf) (`24` págs., `8137` KB)
- **SHA-256:** `e98e7dc822da2de3d7ca9a3eea6d84e01c761f6b37df1f5184fc30f81ada5911`
- **Referencia APA 7.ª edición:**
  > Popp, J. J., Dickinson, H., Serjeant, S., Fortson, L. F., Géron, T., Simmons, B. D. y Mehta, V. (2026). Star-forming clump detection in nearby galaxies using faster R-CNN and ugrizy imaging data from CLAUDS and HSC-SSP. *RAS Techniques and Instruments*. https://doi.org/10.1093/rasti/rzag051

## 2. Propósito y Problema Abordado

Desarrollar y validar modelos Faster R-CNN basados en el modelo fundacional Zoobot adaptados a imágenes multibanda (5 bandas grizy de HSC-SSP y 6 bandas ugrizy de CLAUDS+HSC-SSP) para detectar subestructuras morfológicas (grumos gigantes de formación estelar) y contaminantes en galaxias cercanas (z ≤ 0.5).

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Preselección desde SDSS DR18 cruzada con HSC-SSP Wide (PDR3, escala 0.168"/px) y CLAUDS (banda u de CFHT): 710,271 galaxias en total (14,231 con 6 bandas ugrizy en campos profundos CLAUDS/HSC-SSP y 696,040 con 5 bandas grizy en HSC-SSP, z ≤ 0.5, r_SDSS ≤ 22.7). Conjunto anotado de entrenamiento: 3,198 galaxias (16,165 objetos anotados; 3,701 grumos en 1,001 galaxias), incorporando 870 galaxias cruzadas con Galaxy Zoo: Clump Scout. Validación simulada sobre ~13,800 galaxias reales con ~32,200 grumos inyectados.
- **Taxonomía / Variables:** Esquema de detección multiclase de 6 categorías para separar subestructuras galácticas de contaminantes: grumos de formación estelar (clumps), grumos anómalos (odd clumps), estrellas de primer plano, galaxias de fondo/primer plano, bulbos centrales/secundarios y fondo genérico.
- **Modelo / Metodología:** Faster R-CNN con backbone ResNet50 inicializado con pesos de Zoobot (preentrenado en imágenes HSC-SSP de Galaxy Zoo: Cosmic Dawn, escalamiento asinh, 400×400 px). La primera capa convolucional se expande de 3 a 5 o 6 canales copiando los pesos preentrenados de banda g al canal u y de banda i a los canales z e y. Comparación controlada de dos modos de entrenamiento (fine-tuning descongelando todo el backbone vs transfer learning con backbone congelado), validación cruzada k=5 folds, optimizador Adam (lr=1e-4, batch=32, 150 épocas) y supresión no máxima (NMS).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En validación con IoU ≥ 0.5 (Tabla 1, p. 7) para umbral de objectness ≥ 0.6: modelo 6 canales ugrizy fine-tune logra P = 0.544 ± 0.013, R = 0.910 ± 0.007, F1 = 0.681 ± 0.036 (vs transfer congelado: P = 0.499 ± 0.013, R = 0.900 ± 0.008, F1 = 0.642 ± 0.037); modelo 5 canales grizy fine-tune logra P = 0.558 ± 0.013, R = 0.863 ± 0.009, F1 = 0.678 ± 0.037 (vs transfer: P = 0.566 ± 0.013, R = 0.895 ± 0.008, F1 = 0.693 ± 0.035). En pruebas sobre ~32,200 grumos simulados inyectados por encima de los límites 5σ (Sección 8, p. 20): completitud ≥ 0.9 y pureza ≥ 0.8. Comparado con modelos RGB de 3 canales, usar 5 o 6 canales incrementa precisión y recall en ~15% a 25% (Sección 7, p. 19).

## 5. Limitaciones y Brechas Identificadas

La tarea es detección localizada de subestructuras (grumos) y no clasificación morfológica global de Hubble/T-Type; además, el sobreajuste aparece tempranamente (~época 30 en fine-tuning vs ~época 60 en transfer congelado) y las detecciones están limitadas por la resolución espacial de banda ancha y posibles sesgos de etiquetado humano del enfoque 'correct-a-machine' (Sección 3.3, p. 5; Sección 7, pp. 19–20).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Aporte relevante y verificado a texto completo (RASTI 2026) sobre la adaptabilidad de Zoobot a dominios fotométricos multibanda de gran profundidad (CLAUDS y HSC-SSP, 710,271 galaxias): demuestra cómo extender el backbone ResNet50 de Zoobot (preentrenado en HSC-SSP / Galaxy Zoo: Cosmic Dawn) de 3 canales RGB a 5 (grizy) y 6 canales (ugrizy), compara explícitamente fine-tuning vs transfer learning congelado (Tabla 1) y cuantifica una mejora de +15% a +25% en precisión/recall respecto a entradas RGB estándar de 3 canales.
- **Citas / datos clave verificados (con sección/página):** 1) Sección 7 (p. 19): «Currently, no alternative to Zoobot exists that can be used in astronomy as a foundation deep learning model for fine-tuning or downstream tasks related to galaxy morphologies», destacando además que los modelos entrenados en datos simulados pueden degradarse al pasar a observaciones reales frente a Zoobot entrenado en datos reales. 2) Sección 3.1.1 (pp. 3–4) y Sección 7 (p. 19): extender los canales de entrada de Zoobot más allá de 3 bandas RGB (hasta 5–6 bandas fotométricas) eleva precisión y recall en ~15–25%.
