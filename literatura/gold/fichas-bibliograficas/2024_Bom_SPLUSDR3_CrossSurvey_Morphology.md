# Ficha Bibliográfica: `bom2024splus`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-024` / `REC-0193`
- **Clave BibTeX:** `bom2024splus`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Bom, CR; Cortesi, A; Ribeiro, U; Dias, LO; Kelkar, K; Castelli, AVS; Santana-Silva, L; Lopes-Silva,; Gonçalves, TS; Abramo, LR; Lima, EVR; Almeida-Fernandes, F; Espinosa, L; Li, L; Buzzo, ML; de Oliveira, CM; Sodré, L Jr; Ferrari, F; Alvarez-Candal, A; Grossi, M; Telles, E; Torres-Flores, S; Werner, S; Kanaan, A; Ribeiro, T; Schoenell, W
- **Año:** 2024
- **Título:** An extended catalogue of galaxy morphology using deep learning in southern photometric local universe survey data release 3
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stad3956
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `hybrid`
- **Archivo PDF en Gold:** [`2024_Bom_SPLUSDR3_CrossSurvey_Morphology.pdf`](../pdfs/articulos/2024_Bom_SPLUSDR3_CrossSurvey_Morphology.pdf) (`22` págs., `13745` KB)
- **SHA-256:** `2e755740ecad3d72da1ec2eb237e56a728275fd4a15dbcc62f80c51b6fb45942`
- **Referencia APA 7.ª edición:**
  > Bom, C., Cortesi, A., Ribeiro, U., Dias, L., Kelkar, K., Castelli, A., Santana-Silva, L., Lopes-Silva, Gonçalves, T., Abramo, L., Lima, E., Almeida-Fernandes, F., Espinosa, L., Li, L., Buzzo, M., de Oliveira, C., Sodré, L. J., Ferrari, F., Alvarez-Candal, A., ... Schoenell, W. (2024). An extended catalogue of galaxy morphology using deep learning in southern photometric local universe survey data release 3. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stad3956

## 2. Propósito y Problema Abordado

Construir un catálogo de valor agregado (VAC) de morfología galáctica en el hemisferio sur para S-PLUS DR3 mediante aprendizaje profundo, incorporando probabilidades independientes ETG/LTG (para capturar casos ambiguos) y un modelo auxiliar de calidad de recorte (Reliable Stamp), y validar la estabilidad inter-catálogo frente a relevamientos más profundos (DES DR1 y DESI Legacy).

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** S-PLUS DR3 (~1,800 deg², 12 bandas ópticas, escala 0.55"/px, profundidad S/N=10 r=19.6): entrenamiento/validación (4,192 objetos con etiquetas GZ1 debiased) y prueba (599), muestra ciega r_petro ≤ 17 (46,763) y muestra extendida r_petro ≤ 18 (161,635; catálogo total 164,314). Validación cruzada observacional con 36,183 galaxias en común con DES DR1 (Vega-Ferrero et al. 2021, 0.263"/px, r=24.08) e inspección visual contra DESI Legacy (~4 mag más profundo).
- **Taxonomía / Variables:** Clasificación binaria desacoplada mediante salida sigmoide independiente en Early-Type Galaxies (ETG: elípticas y lenticulares) y Late-Type Galaxies (LTG: espirales e irregulares), generando explícitamente dos regímenes de ambigüedad: Amb0 (baja probabilidad en ambas) y Amb1 (alta probabilidad en ambas, vinculada a S0 con B/T ~ 0.5 y espirales dominadas por bulbo), más clasificación binaria de calidad de imagen (Reliable vs Non-Reliable Stamp).
- **Modelo / Metodología:** Dos modelos EfficientNet-B2 con validación cruzada de 7 folds, optimizador RADAM, entropía cruzada ponderada por clase (71% LTG, 29% ETG) y activación sigmoide final: (1) clasificador morfológico ETG/LTG con 3 bandas anchas (g, r, i) y umbral óptimo t_B ≈ 0.60; (2) clasificador Reliable Stamp con las 12 bandas de S-PLUS para detectar artefactos, estrellas saturadas, campos densos y recortes incompletos.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En prueba S-PLUS DR3 (Abstract, p. 1; Sección 4.2.1–4.2.2, pp. 7–8): el modelo ETG/LTG alcanza precisión de 98.5% (y >94% de clasificaciones correctas en ambas clases en matriz de confusión con t_B ≈ 0.60) y el modelo Reliable Stamp logra ~90% de verdaderos positivos. En la validación inter-relevamientos sobre 36,183 galaxias solapadas S-PLUS DR3 vs DES DR1 (Sección 5.1, pp. 13–14): acuerdo promedio de ~92% para ETG (r < 18) y ~96% para LTG (r < 17), pero la discrepancia en ETG aumenta a 20% para objetos más débiles que r ≈ 17 debido al desvanecimiento de brazos espirales en S-PLUS; la discrepancia en LTG se concentra en S0 dominadas por disco o espirales rojas de canto (126 objetos con B/A ≤ 0.7 y r_petro < 17) y desaparece casi totalmente al restringir a q = B/A > 0.7 y r < 14.5.

## 5. Limitaciones y Brechas Identificadas

No implementa clasificación multiclase fina de Hubble/T-Type (solo ETG/LTG con salidas independientes) ni evalúa modelos fundacionales de pesos abiertos como Zoobot; la baja resolución (0.55"/px) y menor profundidad de S-PLUS degradan la detección de brazos espirales débiles en r > 17 respecto a DES/Legacy (Sección 4.3, pp. 9–10; Sección 5.1, pp. 13–14).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 4. Marco metodológico
- **Justificación de congelación Gold:** Aporte empírico excepcional verificado a texto completo (MNRAS 2024): presenta el catálogo morfológico extendido de S-PLUS DR3 (164,314 galaxias, ~1,800 deg²) y ejecuta una comparación directa multi-dominio sobre 36,183 galaxias solapadas entre S-PLUS DR3 (0.55"/px, profundidad r=19.6) y DES DR1 / Vega-Ferrero et al. (2021) (0.263"/px, profundidad r=24.08), más verificación visual con DESI Legacy (~4 mag más profundo). Cuantifica cómo la menor profundidad y resolución hacen disparar la discrepancia en ETGs hasta 20% para r ~ 17–18 por desvanecimiento de brazos espirales y diagnostica la ambigüedad de galaxias lenticulares S0 dominadas por disco y espirales rojas de canto.
- **Citas / datos clave verificados (con sección/página):** 1) Sección 5.1 (pp. 13–14): al comparar 36,183 galaxias entre S-PLUS DR3 y DES DR1, «The mismatch for ETG increases to 20% for objects fainter than r ≈ 17 as a result of the fading of the spiral arms in the S-PLUS images», demostrando cuantitativamente el sesgo inducido por profundidad y resolución entre dominios observacionales. 2) Sección 4.3 (pp. 9–10) y Sección 5.3 (p. 15): las lenticulares S0 (especialmente con B/T ~ 0.5 o vistas de canto con B/A ≤ 0.7) actúan como frontera híbrida responsable de gran parte de la ambigüedad y desacuerdo entre catálogos.
