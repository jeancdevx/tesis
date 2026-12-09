# Ficha Bibliográfica: `lahav1996neural`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-062` / `REC-0422`
- **Clave BibTeX:** `lahav1996neural`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `libros-y-fundamentos`
- **Autor(es):** Lahav, O.; Naim, A.; Sodré, Jr., L.; Storrie-Lombardi, M. C.
- **Año:** 1996
- **Título:** Neural computation as a tool for galaxy classification: Methods and examples
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/283.1.207
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze;green_arxiv`
- **Archivo PDF en Gold:** [`1996_Lahav_NeuralComputation_TType.pdf`](../pdfs/libros-y-fundamentos/1996_Lahav_NeuralComputation_TType.pdf) (`29` págs., `195` KB)
- **SHA-256:** `b700838f813bdee22cfc7451d2f44c80672eb893dab9bc6dc812d9fe18cf17b9`
- **Referencia APA 7.ª edición:**
  > Lahav, O., Naim, A., Sodré, J. L. y Storrie-Lombardi, M. C. (1996). Neural computation as a tool for galaxy classification: Methods and examples. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/283.1.207

## 2. Propósito y Problema Abordado

Formalizar matemáticamente el uso de Redes Neuronales Artificiales (ANN) y Análisis de Componentes Principales (PCA) como extensiones no lineales de métodos estadísticos para la clasificación morfológica automatizada de galaxias en escala T-Type y probabilidades bayesianas.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Catálogo ESO-LV (placas fotográficas con parámetros medidos automáticamente y clasificaciones visuales humanas): 5 217 galaxias con los 13 parámetros independientes de la distancia completos (divididas aleatoriamente en 1 700 de entrenamiento y 3 517 de prueba; p. 4–5), con referencia al conjunto APM de 830 galaxias (Naim et al. 1995a, p. 3).
- **Taxonomía / Variables:** Escala numérica continua T-Type de Hubble–de Vaucouleurs (salida analógica) y probabilidades bayesianas a posteriori por clase morfológica, modeladas a partir de 13 parámetros fotométricos/geométricos (color B-R, exponente de de Vaucouleurs, razones de diámetros, brillo superficial; p. 4–6).
- **Modelo / Metodología:** Comparación sistemática de (i) PCA (95% de la varianza de los 7 log-diámetros en la primera componente, Tabla 1, p. 6), (ii) redes encoder no lineales no supervisadas y (iii) ANN supervisadas (Backpropagation y Quasi-Newton) evaluando reproducibilidad, escalamiento de entradas e información de corrimiento al rojo.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Pese a que los parámetros fotográficos de ESO-LV son subóptimos, la ANN reproduce las clasificaciones humanas con un error rms de ~2 unidades T-Type (y ~1.8 unidades T-Type en estudios paralelos sobre imágenes digitales APM), comparable al grado de acuerdo intrínseco entre dos astrónomos expertos inspeccionando el mismo material fotográfico (Abstract p. 1, Introducción p. 2).

## 5. Limitaciones y Brechas Identificadas

Basado en placas fotográficas y 13 parámetros escalares preextraídos del catálogo ESO-LV (no imágenes CCD digitales ni convoluciones) y clasificaciones humanas heterogéneas realizadas por distintos observadores (p. 3).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `fundacional`
- **Sección(es) destino:** 2.1 Marco histórico; 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Texto completo verificado: obra fundacional de 1996 que formaliza matemáticamente las redes neuronales artificiales y PCA para la clasificación morfológica automática en escala continua T-Type y probabilidades bayesianas a posteriori (ESO-LV, 5 217 galaxias), alcanzando ~2 unidades T-Type rms comparable al acuerdo entre dos expertos humanos.
- **Citas / datos clave verificados (con sección/página):** En el Abstract (p. 1) e Introducción (p. 2) se sientan dos cimientos históricos de nuestra tesis: la interpretación de salidas neuronales como T-Type continuo o probabilidades bayesianas a posteriori, y el referente histórico de ~1.8–2.0 unidades T-Type como acuerdo base entre expertos humanos.
