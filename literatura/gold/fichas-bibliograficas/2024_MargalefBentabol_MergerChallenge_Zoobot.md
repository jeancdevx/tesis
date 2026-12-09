# Ficha Bibliográfica: `margalefbentabol2024merger`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-008` / `REC-0008`
- **Clave BibTeX:** `margalefbentabol2024merger`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Berta Margalef-Bentabol; Lingyu Wang; Antonio La Marca; Carmen Blanco-Prieto; D. M. Chudy; H. Domínguez Sánchez; Andy D. Goulding; Alejandro Guzmán-Ortega; M. Huertas-Company; Garreth Martin; William Pearson; Vicente Rodríguez-Gómez; Mike Walmsley; Robert W. Bickley; Connor Bottrell; C. J. Conselice; David O’Ryan
- **Año:** 2024
- **Título:** Galaxy merger challenge: A comparison study between machine learning-based detection methods
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/202348239
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2024_MargalefBentabol_MergerChallenge_Zoobot.pdf`](../pdfs/articulos/2024_MargalefBentabol_MergerChallenge_Zoobot.pdf) (`25` págs., `5481` KB)
- **SHA-256:** `51ccfe1f5db3b765517d314ab392ff383ab5dbf7ccdada507007e46af474042d`
- **Referencia APA 7.ª edición:**
  > Margalef-Bentabol, B., Wang, L., La Marca, A., Blanco-Prieto, C., Chudy, D. M., Sánchez, H. D., Goulding, A. D., Guzmán-Ortega, A., Huertas-Company, M., Martin, G., Pearson, W., Rodríguez-Gómez, V., Walmsley, M., Bickley, R. W., Bottrell, C., Conselice, C. J. y O’Ryan, D. (2024). Galaxy merger challenge: A comparison study between machine learning-based detection methods. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/202348239

## 2. Propósito y Problema Abordado

Evaluar comparativamente seis métodos representativos de aprendizaje automático y profundo (incluyendo Zoobot) para la detección de fusiones galácticas en igualdad de condiciones de entrenamiento (IllustrisTNG) y cuantificar su degradación por domain shift al inferir sobre otra simulación (Horizon-AGN) y sobre observaciones reales (HSC-SSP).

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Dominio de entrenamiento/prueba fuente: mocks sintéticos tipo HSC de IllustrisTNG (TNG100 y TNG300; 504 741 imágenes de entrenamiento y 56 765 de prueba en 4 intervalos de z entre 0.1 y 1.0). Dominio destino 1 (cross-simulation): Horizon-AGN (196 835 galaxias mock). Dominio destino 2 (real): Subaru HSC-SSP (123 873 galaxias reales totales; submuestra visual de Goulding et al. 2018 con 1 095 no-fusiones, 1 243 fusiones y galaxias perturbadas; Tabla 1, p. 10).
- **Taxonomía / Variables:** Clasificación binaria (fusión mayor vs no-fusión) y multiclase por etapa de fusión (pre-merger, ongoing/post-merger, non-merger) en 4 intervalos de corrimiento al rojo (0.1<z<1.0) y masa estelar. Métricas: Accuracy, Precision, Recall, F1-score y AUC-ROC.
- **Modelo / Metodología:** Comparación estandarizada de 6 métodos (Tabla B.1, p. 22): Method-1 (Random Forest sobre 32 parámetros statmorph), Method-2 (Swin Transformer preentrenado en ImageNet-1K), Method-3 (Zoobot: EfficientNetB0 de 5.3M parámetros preentrenado en GZ Evo, imágenes 200x200 con escalado arcsinh), y tres CNN personalizadas (CNN1, CNN2, CNN3). Todos entrenados en TNG-Training y evaluados sin adaptación de dominio sobre TNG-Test, Horizon-AGN y HSC-SSP.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En TNG-Test in-domain binario (Tabla 2, p. 12): Zoobot logra el mejor rendimiento global con Acc 77.7%, Precision 80.1%, Recall 73.8%, F1 76.8% y AUC 85.1% (superando a Swin F1 74.9%, CNN1 F1 72.8% y RF F1 69.8%). Al transferir a Horizon-AGN sin adaptación (Tabla 3, p. 14): todos los modelos colapsan en recall; Zoobot cae a Acc 57.6%, Precision 72.0%, Recall 24.8% (-49 pp), F1 36.9% (-39.9 pp) y AUC 63.1% (-22 pp). En observaciones reales HSC-SSP claras (Tabla 4, p. 15): Zoobot alcanza la mayor precisión (84.6%), con Acc 74.1%, Recall 58.8%, F1 69.4% y AUC 83.4% (vs CNN1 F1 72.4%, RF F1 74.5%); al incluir galaxias perturbadas como no-fusiones (Tabla 5, p. 16), Zoobot baja a Acc 69.6%, P 75.1%, R 58.7%, F1 65.9% y AUC 78.3%.

## 5. Limitaciones y Brechas Identificadas

La tarea evaluada se restringe a detección de fusiones en imágenes monocromáticas (una sola banda) sin cubrir la secuencia de Hubble/T-Type; además, no aplica técnicas de adaptación de dominio (mencionándolas como trabajo futuro) y las fracciones de fusión inferidas en HSC difieren en más de un orden de magnitud entre métodos (Secc. 6, pp. 17–18).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 4. Marco metodológico
- **Justificación de congelación Gold:** Benchmark comunitario de seis métodos ML/DL —incluyendo explícitamente Zoobot (EfficientNetB0 preentrenado en GZ Evo)— evaluados bajo cambio de dominio a través de tres dominios distintos (IllustrisTNG, Horizon-AGN y observaciones reales Subaru HSC-SSP). Aporta evidencia cuantitativa directa del liderazgo in-domain de Zoobot y de su drástico colapso de recall (73.8% a 24.8%) ante cambio de dominio.
- **Citas / datos clave verificados (con sección/página):** 1) Aunque Zoobot preentrenado en GZ Evo lidera en el dominio de entrenamiento TNG-Test (F1 76.8%, AUC 85.1%), al transferirse sin adaptación a Horizon-AGN su recall colapsa de 73.8% a 24.8% y su F1 cae a 36.9%, evidenciando severa sensibilidad al cambio de dominio (Tablas 2 y 3, pp. 12 y 14). 2) En observaciones reales HSC-SSP, Zoobot exhibe un perfil conservador con la mayor precisión (84.6%) pero menor completitud (58.8%), y es el único método que no sobreestima la fracción observada de fusiones mayores respecto a la literatura (Tabla 4 y Secc. 6, pp. 15 y 17).
