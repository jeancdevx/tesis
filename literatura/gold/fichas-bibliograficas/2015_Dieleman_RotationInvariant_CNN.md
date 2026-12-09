# Ficha Bibliográfica: `dieleman2015rotation`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-055` / `REC-0369`
- **Clave BibTeX:** `dieleman2015rotation`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `libros-y-fundamentos`
- **Autor(es):** Dieleman, Sander; Willett, Kyle W.; Dambre, Joni
- **Año:** 2015
- **Título:** Rotation-invariant convolutional neural networks for galaxy morphology prediction
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stv632
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze;green_arxiv`
- **Archivo PDF en Gold:** [`2015_Dieleman_RotationInvariant_CNN.pdf`](../pdfs/libros-y-fundamentos/2015_Dieleman_RotationInvariant_CNN.pdf) (`20` págs., `7760` KB)
- **SHA-256:** `6b048dc51ffbe3c490cee1528352a8cae9324b584add842157205cb680257d1e`
- **Referencia APA 7.ª edición:**
  > Dieleman, S., Willett, K. W. y Dambre, J. (2015). Rotation-invariant convolutional neural networks for galaxy morphology prediction. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stv632

## 2. Propósito y Problema Abordado

Desarrollar una arquitectura de red neuronal convolucional que explote la invariancia rotacional y traslacional directamente sobre imágenes crudas de galaxias para predecir probabilidades morfológicas detalladas de Galaxy Zoo 2.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Galaxy Zoo 2 / SDSS (Kaggle Galaxy Challenge): 61 578 imágenes RGB JPEG (424x424 píxeles) de entrenamiento con 37 probabilidades de respuesta del árbol de decisión y 79 975 imágenes de evaluación (Secc. 3 y Tabla 1, p. 3–4).
- **Taxonomía / Variables:** Vector continuo de 37 probabilidades correspondientes a las 11 preguntas del árbol de decisión de Galaxy Zoo 2 (Tabla 1, p. 4), evaluado mediante error cuadrático medio (RMSE, Ec. 1, p. 3) y exactitud discreta en casos de alto consenso ciudadano.
- **Modelo / Metodología:** CNN profunda con múltiples vistas rotadas/recortadas alimentando ramas convolucionales con pesos compartidos para imponer invariancia a rotación y traslación sin ingeniería manual de características, combinada mediante promedio sobre 60 transformaciones en prueba y ensamble de 17 redes (Secc. 6–8, Tabla 3, p. 12).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En la Tabla 3 (p. 12), la mejor red individual logra RMSE = 0.07671, el promedio sobre 60 transformaciones reduce el error a 0.07579 y el ensamble ganador de 17 redes alcanza RMSE = 0.07467 en el tablero público. En imágenes con alto consenso entre voluntarios de Galaxy Zoo, el modelo reproduce el consenso con exactitud >99% en la mayoría de las preguntas (Abstract, p. 1).

## 5. Limitaciones y Brechas Identificadas

Entrenado y evaluado únicamente sobre imágenes JPEG procesadas de SDSS (GZ2) sin evaluar robustez ante cambio de relevamiento, incertidumbre bayesiana calibrada ni mapeo a la secuencia T-Type de Hubble–de Vaucouleurs.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `fundacional`
- **Sección(es) destino:** 2.1 Marco histórico; 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Texto completo verificado: trabajo seminal pre-2016 ganador del Kaggle Galaxy Challenge que introduce CNNs invariantes a rotación sobre píxeles crudos de Galaxy Zoo 2 (61 578 entrenamiento, 79 975 evaluación), logrando RMSE = 0.07467 (Tabla 3, p. 12) y >99% de acuerdo en alto consenso, inaugurando la era moderna del aprendizaje profundo en morfología galáctica.
- **Citas / datos clave verificados (con sección/página):** La Tabla 3 (p. 12) y la Secc. 10 (p. 15) consolidan el hito histórico del paso de características artesanales a aprendizaje profundo directo sobre píxeles en morfología galáctica, demostrando además el valor crítico de explotar simetrías rotacionales en imágenes astronómicas.
