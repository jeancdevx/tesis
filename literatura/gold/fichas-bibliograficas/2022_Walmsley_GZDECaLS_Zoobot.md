# Ficha Bibliográfica: `walmsley2022gzdecals`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-043` / `REC-0014`
- **Clave BibTeX:** `walmsley2022gzdecals`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Mike Walmsley; Chris J. Lintott; Tobias Géron; Sandor Kruk; Coleman Krawczyk; Kyle Willett; S. P. Bamford; L. S. Kelvin; L. Fortson; Yarin Gal; William C. Keel; Karen L. Masters; Vihang Mehta; Brooke D. Simmons; Rebecca J. Smethurst; Lewis Smith; Elisabeth Baeten; Christine Macmillan
- **Año:** 2022
- **Título:** Galaxy Zoo DECaLS: Detailed visual morphology measurements from volunteers and deep learning for 314 000 galaxies
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stab2093
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `hybrid;green_arxiv`
- **Archivo PDF en Gold:** [`2022_Walmsley_GZDECaLS_Zoobot.pdf`](../pdfs/articulos/2022_Walmsley_GZDECaLS_Zoobot.pdf) (`32` págs., `7639` KB)
- **SHA-256:** `b01addceb120368d8f02e2195e04215e15df9b2f210f2e924e3c77042c449524`
- **Referencia APA 7.ª edición:**
  > Walmsley, M., Lintott, C. J., Géron, T., Kruk, S., Krawczyk, C., Willett, K., Bamford, S. P., Kelvin, L. S., Fortson, L., Gal, Y., Keel, W. C., Masters, K. L., Mehta, V., Simmons, B. D., Smethurst, R. J., Smith, L., Baeten, E. y Macmillan, C. (2022). Galaxy Zoo DECaLS: Detailed visual morphology measurements from volunteers and deep learning for 314 000 galaxies. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stab2093

## 2. Propósito y Problema Abordado

Publicar el catálogo visual y automatizado Galaxy Zoo DECaLS para ~314 000 galaxias en la intersección DECaLS–SDSS DR8, analizando el impacto de la mayor profundidad fotométrica y del nuevo árbol de decisión, e introducir el clasificador bayesiano de aprendizaje profundo Zoobot con aprendizaje activo.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** DECaLS (DR1/DR2 y DR5, profundidad r = 23.6) sobre la huella SDSS DR8 (profundidad r = 22.2): 314 000 galaxias (7.5 millones de votos ciudadanos; gz_decals_volunteers_ab con 92 960 galaxias y 33 124 en común con GZ2; gz_decals_volunteers_c con 253 286 galaxias en GZD-5).
- **Taxonomía / Variables:** Árbol de decisión GZD-5 revisado (10 preguntas principales: smooth/featured, disco de canto, brazos espirales, barra fuerte/débil, tamaño de bulbo, redondez, forma de bulbo de canto, enrollamiento, número de brazos y fusiones/perturbaciones), con fracciones de voto crudas, desesgadas por corrimiento al rojo y distribuciones posteriores predictivas.
- **Modelo / Metodología:** Ensamble de redes neuronales convolucionales bayesianas (repositorio abierto Zoobot) entrenado con pérdida de verosimilitud Dirichlet-multinomial para predecir distribuciones posteriores de votos ciudadanos, acoplado con aprendizaje activo (40 votos para galaxias informativas vs ~5 para el resto) y evaluación de entropía de Shannon y calibración posterior (Secc. 5.2, p. 11–13).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En la Tabla 1a (p. 13, todas las galaxias de prueba), el modelo alcanza exactitud/F1 ponderado de 0.9352/0.9356 en Smooth or Featured (N=11 346), 0.9871/0.9871 en Disk Edge On (N=3 803), 0.9349/0.9356 en Has Spiral Arms (N=2 859), 0.8185/0.8110 en Bar y 0.7742/0.7560 en Spiral Arm Count. En galaxias de alta confianza (>0.8, Tabla 1b, p. 13), la exactitud alcanza 0.9863–1.0000 en todas las preguntas (0.9997 en Smooth/Featured). Las predicciones del modelo equivalen en error cuadrático medio a consultar ~10 voluntarios humanos (p. 13).

## 5. Limitaciones y Brechas Identificadas

La Discusión (Secc. 7, p. 15) advierte explícitamente que las clasificaciones dependen tanto de la profundidad de imagen (galaxias clasificadas como 'smooth' en SDSS/GZ2 revelan brazos espirales o barras débiles en DECaLS) como del árbol de decisión empleado, por lo que no son directamente comparables entre esquemas distintos ni equivalen a una taxonomía T-Type clásica.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: trabajo fundacional que establece el catálogo Galaxy Zoo DECaLS (314 000 galaxias), libera la biblioteca abierta Zoobot con aprendizaje profundo bayesiano y aprendizaje activo, y demuestra empíricamente cómo la mayor profundidad de DECaLS (r=23.6) frente a SDSS (r=22.2) altera los rasgos morfológicos observables.
- **Citas / datos clave verificados (con sección/página):** En el Abstract (p. 1) y Secc. 7 (p. 15) se documenta que las imágenes más profundas de DECaLS (r = 23.6 frente a r = 22.2 de SDSS) revelan brazos espirales, barras débiles y colas de marea ausentes en SDSS; además, la Secc. 5.2 (p. 13) muestra que la entropía de Shannon de las posteriores de Zoobot detecta galaxias mal escaladas, inclinadas o ambiguas.
