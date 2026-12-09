# Ficha Bibliográfica: `sucar2026crowd`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-052` / `REC-0170`
- **Clave BibTeX:** `sucar2026crowd`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Sucar, Luis Enrique; del Burgo, Carlos; Serrano-Pérez, Jonathan
- **Año:** 2026
- **Título:** Deep learning from the crowd: Fundamentals of morphological galaxy classification
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/202660502
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2026_Sucar_DeepLearningCrowd_GZ1.pdf`](../pdfs/articulos/2026_Sucar_DeepLearningCrowd_GZ1.pdf) (`15` págs., `1115` KB)
- **SHA-256:** `2caa9fe41e610575c7ec292d0ba40e8976498029683187bfb997821e97b1fb75`
- **Referencia APA 7.ª edición:**
  > Sucar, L. E., del Burgo, C. y Serrano-Pérez, J. (2026). Deep learning from the crowd: Fundamentals of morphological galaxy classification. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/202660502

## 2. Propósito y Problema Abordado

Investigar sistemáticamente cómo el esquema de entrenamiento (ajuste completo vs última capa), el nivel de acuerdo entre voluntarios, la estructura jerárquica de clases, el aprendizaje curricular por etapas y los ensambles afectan la exactitud y eficiencia de CNNs entrenadas con anotaciones crowdsourced.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Galaxy Zoo 1 (imágenes SDSS con anotaciones de voluntarios y distintos umbrales de acuerdo entre anotadores: desde agr < 0.4 hasta agr >= 0.7 y agr = 1.0).
- **Taxonomía / Variables:** Taxonomía jerárquica de clases de Galaxy Zoo 1 (clases principales y subclases con distintos grados de consenso entre anotadores), evaluada mediante exactitud de coincidencia exacta (exact match), métricas jerárquicas y matrices de confusión por tipo galáctico.
- **Modelo / Metodología:** Diseño experimental controlado comparando CNN estándar frente a BCNN (CNN + red bayesiana jerárquica) bajo cinco factores: (i) fine-tuning solo de la última capa vs toda la red, (ii) clasificación plana vs jerárquica, (iii) volumen de datos vs umbral de acuerdo humano, (iv) entrenamiento por etapas (curriculum/transfer learning) y (v) ensambles de modelos (Abstract, p. 1; Secc. 6, p. 9).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Reentrenar todas las capas mejora la coincidencia exacta en ~10 puntos porcentuales frente a ajustar únicamente la última capa (Abstract, p. 1). Bajo umbral de acuerdo agr >= 0.7 con reentrenamiento completo (Tabla 2, p. 9), se alcanza hasta 99.75% de exact match (y >90% incluso incluyendo casos difíciles con acuerdo <0.4). Además, explotar la jerarquía y el entrenamiento curricular por etapas eleva la exactitud cuando el volumen de datos etiquetados es limitado.

## 5. Limitaciones y Brechas Identificadas

La experimentación se limita al banco de pruebas clásico Galaxy Zoo 1 (imágenes SDSS y taxonomía gruesa) sin evaluar modelos fundacionales astronómicos como Zoobot ni la transferencia a relevamientos más profundos o espaciales.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_4_metricas_catalogos`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: artículo Q1 reciente (A&A 2026) que analiza sistemáticamente los fundamentos del aprendizaje profundo entrenado con votos ciudadanos (Galaxy Zoo 1): fine-tuning completo vs última capa (+10% en exact match), equilibrio volumen de datos vs acuerdo entre anotadores, uso de jerarquía morfológica, aprendizaje por etapas y ensambles.
- **Citas / datos clave verificados (con sección/página):** El Abstract (p. 1) y la Secc. 6.2.5 / Tabla 2 (p. 9) demuestran cuantitativamente la compensación ('tradeoff') entre cantidad de datos y nivel de consenso humano, y que descongelar toda la red (+10% exact match) supera ampliamente al ajuste restringido a la capa final, hallazgo metodológico directo para protocolos de evaluación y fine-tuning.
