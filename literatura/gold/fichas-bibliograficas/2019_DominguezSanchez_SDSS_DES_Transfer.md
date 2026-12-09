# Ficha Bibliográfica: `dominguezsanchez2019transfer`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-012` / `REC-0357`
- **Clave BibTeX:** `dominguezsanchez2019transfer`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Sánchez, HD; Huertas-Company, M; Bernardi, M; Kaviraj, S; Fischer, JL; Abbott, TMC; Abdalla, FB; Annis, J; Avila, S; Brooks, D; Buckley-Geer, E; Rosell, AC; Kind, MC; Carretero, J; Cunha, CE; D'Andrea, CB; da Costa, LN; Davis, C; De Vicente, J; Doel, P; Evrard, AE; Fosalba, P; Frieman, J; García-Bellido, J; Gaztanaga, E; Gerdes, DW; Gruen, D; Gruendl, RA; Gschwend, J; Gutierrez, G; Hartley, WG; Hollowood, DL; Honscheid, K; Hoyle, B; James, DJ; Kuehn, K; Kuropatkin, N; Lahav, O; Maia, MAG; March, M; Melchior, P; Menanteau, F; Miquel, R; Nord, B; Plazas, AA; Sanchez, E; Scarpine, V; Schindler, R; Schubnell, M; Smith, M; Smith, RC; Soares-Santos, M; Sobreira, F; Suchyta, E; Swanson, MEC; Tarle, G; Thomas, D; Walker, AR; Zuntz, J
- **Año:** 2019
- **Título:** Transfer learning for galaxy morphology from one survey to another
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/sty3497
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze`
- **Archivo PDF en Gold:** [`2019_DominguezSanchez_SDSS_DES_Transfer.pdf`](../pdfs/articulos/2019_DominguezSanchez_SDSS_DES_Transfer.pdf) (`9` págs., `1070` KB)
- **SHA-256:** `01429d7613f5f04c8df10ceb476dcc5afcd8e0b2bf047b63d80d056de5c6d0a3`
- **Referencia APA 7.ª edición:**
  > Sánchez, H., Huertas-Company, M., Bernardi, M., Kaviraj, S., Fischer, J., Abbott, T., Abdalla, F., Annis, J., Avila, S., Brooks, D., Buckley-Geer, E., Rosell, A., Kind, M., Carretero, J., Cunha, C., D'Andrea, C., da Costa, L., Davis, C., De Vicente, J., ... Zuntz, J. (2019). Transfer learning for galaxy morphology from one survey to another. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/sty3497

## 2. Propósito y Problema Abordado

Evaluar cuantitativamente cuánta información morfológica aprendida por una CNN en un relevamiento óptico (SDSS) puede transferirse a otro relevamiento más profundo y con distinta PSF (DES), comparando aplicación directa, ajuste fino total, ajuste fino solo de la capa densa y entrenamiento desde cero.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Dominio fuente: SDSS DR7 (etiquetas GZ2, hasta 10 000–15 000 galaxias entrenadas en DS18). Dominio destino: Dark Energy Survey (DES, misma distribución de corrimiento al rojo para aislar efectos instrumentales de profundidad, seeing y PSF; recortes RGB g,r,i de 424x424 remuestreados a 69x69x3 con campo de ~10 R90; 300–500 galaxias de ajuste fino y 86–2 851 galaxias de prueba según tarea).
- **Taxonomía / Variables:** Tres tareas binarias del esquema Galaxy Zoo 2: Q1 disco/rasgos vs lisa (smooth), Q2 de canto (edge-on) vs de frente (face-on) y Q3 barrada vs no barrada. Métricas: TPR (completitud/recall), Precision (pureza), Accuracy (a umbral P_th=0.5) y curvas ROC.
- **Modelo / Metodología:** CNN de 4 capas convolucionales + 1 capa densa (2 602 849 parámetros, Tabla 1, p. 4) evaluada bajo 4 regímenes experimentales (Secc. 3.2, p. 4): (a) aplicación directa de pesos SDSS sobre DES (N_train=0); (b) fine-tuning de todas las capas con 300–500 galaxias DES; (c) fine-tuning congelando capas convolucionales (solo FCL); (d) entrenamiento desde cero en DES con la misma muestra reducida.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En aplicación directa SDSS->DES sin adaptación (Tabla 2 y Secc. 4, pp. 5–6): en Q1 (disco/rasgos) la exactitud cae de 0.97 a 0.81 y la completitud (TPR) se desploma por debajo de 0.50 pese a Precision 0.92 (el umbral óptimo cambia de P_th=0.5 a 0.1); en Q2 (edge-on) Acc pasa de 0.96 a 0.93 (TPR 0.98->0.91, P 0.80->0.76); en Q3 (barras) TPR cae de 0.76 a 0.57 y la pureza colapsa de 0.79 a 0.35 (aunque Acc aparente sea 0.95 por desbalance). Tras fine-tuning completo con 300–500 galaxias DES (exp. b): Acc >=0.95 en las tres tareas; Q1 alcanza TPR>=0.95 y P 0.91; Q2 TPR 0.96 y P 0.86; Q3 TPR 0.89 y P 0.73, superando consistentemente tanto al ajuste solo de capa densa (exp. c) como al entrenamiento desde cero (exp. d).

## 5. Limitaciones y Brechas Identificadas

Se limita a tres preguntas binarias de GZ2 en una CNN simple de 4 capas a 69x69 px, con muestra de prueba muy pequeña para barras tras el split (9 casos positivos en exp. b–d) y restringida a igual distribución de z (sin evaluar evolución cosmológica ni tipos de Hubble completos; Secc. 5, p. 7).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 1.1 Planteamiento; 2.1 Marco histórico; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Estudio fundacional de transferencia morfológica cross-survey (SDSS -> DES) que demuestra con cifras verificables la caída severa en completitud, pureza y calibración de umbral al aplicar CNN sin adaptación entre relevamientos, y prueba que el ajuste fino completo (incluyendo capas convolucionales) con 300–500 galaxias destino recupera el desempeño original.
- **Citas / datos clave verificados (con sección/página):** 1) La exactitud global puede ser profundamente engañosa bajo cambio de dominio con clases desbalanceadas: al aplicar el modelo SDSS directamente a DES en detección de barras (Q3), la exactitud aparente es 0.95 pero la pureza colapsa a 0.35 y la completitud a 0.57, y en Q1 el umbral óptimo se desplaza de P_th=0.5 a 0.1 exigiendo recalibración (Secc. 4 y Tabla 2, pp. 5–6). 2) Ajustar también los filtros convolucionales supera a congelarlos y ajustar solo la capa densa, demostrando que las diferencias instrumentales entre relevamientos alteran las características de bajo nivel aprendidas por la red (Secc. 4, p. 5).
