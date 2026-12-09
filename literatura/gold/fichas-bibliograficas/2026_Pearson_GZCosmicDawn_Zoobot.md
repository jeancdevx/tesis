# Ficha Bibliográfica: `pearson2026gzcd`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-036` / `REC-0035`
- **Clave BibTeX:** `pearson2026gzcd`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Pearson, James; Dickinson, Hugh; Serjeant, Stephen; Walmsley, Mike; Fortson, Lucy; Kruk, Sandor; Masters, Karen L.; Simmons, Brooke D.; Smethurst, R. J.; Lintott, Chris; et al.
- **Año:** 2026
- **Título:** Galaxy Zoo: Cosmic Dawn─morphological classifications for over 41 000 galaxies in the Euclid Deep Field North from the Hawaii Two-0 Cosmic Dawn survey
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/staf2250
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2026_Pearson_GZCosmicDawn_Zoobot.pdf`](../pdfs/articulos/2026_Pearson_GZCosmicDawn_Zoobot.pdf) (`23` págs., `6625` KB)
- **SHA-256:** `ab636aa59591b56f1ba260780df9cfd59f38a14caa430f502a7d6e81db9fdef1`
- **Referencia APA 7.ª edición:**
  > Pearson, J., Dickinson, H., Serjeant, S., Walmsley, M., Fortson, L., Kruk, S., Masters, K. L., Simmons, B. D., Smethurst, R. J., Lintott, C. y al., E. (2026). Galaxy Zoo: Cosmic Dawn─morphological classifications for over 41 000 galaxies in the Euclid Deep Field North from the Hawaii Two-0 Cosmic Dawn survey. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/staf2250

## 2. Propósito y Problema Abordado

Presentar y liberar públicamente las clasificaciones morfológicas de voluntarios y del modelo fundacional Zoobot para >41 000 galaxias en imágenes ultraprofundas HSC del campo Euclid Deep Field North (EDFN), evaluando el ciclo de aprendizaje activo y su coherencia con parámetros estructurales cuantitativos.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Hawaii Two-0 / Cosmic Dawn survey con Subaru Hyper Suprime-Cam (HSC bandas g, r, i hasta m_HSC-i = 21.5 sobre 6 deg² del Euclid Deep Field North; z_phot hasta 2.5, mediana 0.42; >45 000 sujetos, >41 000 galaxias centrales).
- **Taxonomía / Variables:** Árbol de decisión Galaxy Zoo actualizado (13 preguntas, 44 respuestas excluyendo rasgos raros: smooth/featured, redondez, disco de canto, bulbo, barra, brazos espirales, enrollamiento, número de brazos, tamaño de bulbo, fusión, grumos, problema, artefacto), fracciones de voto ponderadas y predicciones probabilísticas de Zoobot, contrastadas con razón de ejes b/a e índice de Sérsic n.
- **Modelo / Metodología:** Clasificación colaborativa en Zooniverse (>10 000 voluntarios con ponderación iterativa tipo Willett et al. 2013) acoplada con el modelo fundacional de aprendizaje profundo Zoobot en un ciclo de aprendizaje activo para priorizar galaxias informativas, más pruebas cuantitativas de validación contra ajustes de Sérsic y razón de ejes.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En sujetos con >=40 votos y alta confianza (>0.8) (Secc. 4.2, Tabla 2, p. 17), Zoobot alcanza macro-F1 de 1.00 en Smooth/Featured y How Rounded, 0.99 en Disk Edge On, 0.98 en Has Spiral Arms, 0.97 en Clumps y Artifact, 0.94 en Spiral Arm Count, 0.89 en Bulge Size, 0.84 en Edge On Bulge, 0.82 en Spiral Winding, 0.78 en Bar y 0.67 en Merging. Sobre las 44 opciones de respuesta (Fig. 12, p. 14), 19, 30 y 38 presentan desviación media absoluta <0.1, <0.2 y <0.3 respectivamente. Validación estructural (p. 17): galaxias con n=1.00–2.00 vs 2.01–4.00 muestran distribuciones marcadamente distintas en redondez predicha por Zoobot (0.33/0.55/0.18 vs 0.57/0.40/0.03).

## 5. Limitaciones y Brechas Identificadas

La evaluación de Zoobot en Tabla 2 se realiza sobre un subconjunto de la propia muestra de entrenamiento con alta confianza (>0.8) y >=40 votos (p. 14), y el modelo muestra menor desempeño en clases subjetivas o con pocos ejemplos positivos (barras débiles, bulbos boxy, fusiones con macro-F1 = 0.67); no proporciona mapeo directo a la escala T-Type ni transferencia cero-disparo inter-relevamiento.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 2.2 Antecedentes; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: libera el catálogo Galaxy Zoo: Cosmic Dawn (>45 000 sujetos y >41 000 galaxias centrales en HSC ultraprofundo del Euclid Deep Field North) usando Zoobot en aprendizaje activo y reporta métricas completas por pregunta en la Tabla 2 (p. 17) y validación cuantitativa frente a parámetros de Sérsic, constituyendo evidencia directa de desempeño de Zoobot en un dominio observacional profundo tipo HSC/Euclid.
- **Citas / datos clave verificados (con sección/página):** En la Secc. 4.2 (p. 14), los autores señalan que los errores de predicción de Zoobot se concentran cuando la fracción de votos humana se ubica en 0.4–0.6, mientras que la exactitud es casi perfecta en consenso >0.8; además, la Tabla 2 (p. 17) ofrece un referente directo de métricas macro-F1 de Zoobot sobre imágenes HSC profundas.
