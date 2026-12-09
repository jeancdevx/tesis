# Ficha Bibliográfica: `walmsley2020bayesian`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-033` / `REC-0350`
- **Clave BibTeX:** `walmsley2020bayesian`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Walmsley, M; Smith, L; Lintott, C; Gal, Y; Bamford, S; Dickinson, H; Fortson, L; Kruk, S; Masters, K; Scarlata, C; Simmons, B; Smethurst, R; Wright, D
- **Año:** 2020
- **Título:** Galaxy Zoo: probabilistic morphology through Bayesian CNNs and active learning
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stz2816
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze;green_arxiv`
- **Archivo PDF en Gold:** [`2020_Walmsley_Bayesian_CNN_GZ.pdf`](../pdfs/articulos/2020_Walmsley_Bayesian_CNN_GZ.pdf) (`23` págs., `8329` KB)
- **SHA-256:** `0ac990b74b3d9111f00a24c80d170980c385b6791e06d0dafa67c7451c565354`
- **Referencia APA 7.ª edición:**
  > Walmsley, M., Smith, L., Lintott, C., Gal, Y., Bamford, S., Dickinson, H., Fortson, L., Kruk, S., Masters, K., Scarlata, C., Simmons, B., Smethurst, R. y Wright, D. (2020). Galaxy Zoo: probabilistic morphology through Bayesian CNNs and active learning. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stz2816

## 2. Propósito y Problema Abordado

Combinar redes neuronales convolucionales bayesianas (vía Monte Carlo Dropout), un modelo generativo probabilístico de respuestas voluntarias y aprendizaje activo (BALD) para inferir posteriores calibrados de morfología visual a gran escala reduciendo el número de galaxias etiquetadas requeridas.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Galaxy Zoo 2 sobre imágenes de SDSS (r < 17, petroR90_r > 3 arcsec): 176 328 galaxias de entrenamiento para 'Smooth or Featured' y 56 048 galaxias con N_bar >= 10 para 'Bar', más subconjuntos de prueba de 2 500 galaxias por pregunta.
- **Taxonomía / Variables:** Votos k de N voluntarios en preguntas clave del árbol GZ2 ('Smooth or Featured' y 'Bar'), modelando la probabilidad latente de respuesta típica rho y distribuciones posteriores p(k | N, D) en lugar de etiquetas deterministas limpias.
- **Modelo / Metodología:** CNN bayesiana aproximada con 30 pasadas estocásticas de Monte Carlo Dropout (tasa 0.5) marginalizadas sobre redes y augmentaciones rotacionales/de orientación, entrenada mediante verosimilitud binomial sobre todas las galaxias (incluidas las de alta incertidumbre de voto) y acoplada a selección activa por información mutua (BALD).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Abstract (p. 1), Sec. 2.7 y Tablas 1–2 (pp. 6–8): Marginalizar con MC Dropout reduce drásticamente el error de cobertura de calibración frente a una red determinista única: en 'Smooth' (Tabla 1, p. 7), el error de cobertura baja de 49.6% a 16.5% (error máximo eps=0.02), de 38.5% a 13.4% (eps=0.05), de 26.1% a 9.4% (eps=0.10) y de 7.9% a 5.4% (eps=0.20); en 'Bar' (Tabla 2, p. 8), cae de 92.2% a 45.5% (eps=0.02) y de 22.6% a 11.8% (eps=0.20). El aprendizaje activo BALD requiere entre 35% y 60% menos galaxias etiquetadas según el rasgo morfológico. En Apéndice A (p. 19) demuestra que las probabilidades CNN estándar no calibradas (ej. Domínguez Sánchez et al. 2018) sobreestiman sistemáticamente la prevalencia de barras.

## 5. Limitaciones y Brechas Identificadas

Evalúa un modelo independiente por pregunta (aún no multitarea ni Dirichlet-Multinomial como en Zoobot posterior), se restringe a imágenes de SDSS/GZ2 y presenta reticencia a predecir probabilidades extremas (cercanas a 0 o 1) por la estrechez del modelo binomial y la reproducción intencional de sesgos de redshift/color de los voluntarios.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.1 Marco histórico; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Obra fundacional y precursora directa de Zoobot: introduce las CNN bayesianas con Monte Carlo Dropout, el modelo generativo probabilístico de votos de Galaxy Zoo (posterior calibrado ante etiquetas inciertas) y el aprendizaje activo BALD, constituyendo la base teórica indispensable del funcionamiento probabilístico de Zoobot.
- **Citas / datos clave verificados (con sección/página):** 1) Tablas 1–2 (pp. 7–8) y Apéndice A (p. 19): Las predicciones de CNN estándar no son probabilidades calibradas; la marginalización con MC Dropout reduce el error de cobertura en 'Bar' (eps=0.20) de 22.6% a 11.8% y en 'Smooth' de 7.9% a 5.4%. 2) Sec. 4 (p. 18): Al entrenar para predecir votos voluntarios crudos, el modelo hereda y reproduce las sistemáticas de redshift y color presentes en el dominio observacional.
