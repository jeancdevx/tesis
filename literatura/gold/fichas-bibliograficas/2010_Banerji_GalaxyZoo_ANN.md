# Ficha Bibliográfica: `banerji2010ann`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-059` / `REC-0392`
- **Clave BibTeX:** `banerji2010ann`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `libros-y-fundamentos`
- **Autor(es):** Banerji, M; Lahav, O; Lintott, CJ; Abdalla, FB; Schawinski, K; Bamford, SP; Andreescu, D; Murray, P; Raddick, MJ; Slosar, A; Szalay, A; Thomas, D; Vandenberg, J
- **Año:** 2010
- **Título:** Galaxy Zoo: reproducing galaxy morphologies via machine learning☆
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1111/j.1365-2966.2010.16713.x
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze;green_arxiv`
- **Archivo PDF en Gold:** [`2010_Banerji_GalaxyZoo_ANN.pdf`](../pdfs/libros-y-fundamentos/2010_Banerji_GalaxyZoo_ANN.pdf) (`13` págs., `273` KB)
- **SHA-256:** `b3c930efc0dd88106eff2ef7056796bc8761ee7ec0678c4a5863d0dbca721b69`
- **Referencia APA 7.ª edición:**
  > Banerji, M., Lahav, O., Lintott, C., Abdalla, F., Schawinski, K., Bamford, S., Andreescu, D., Murray, P., Raddick, M., Slosar, A., Szalay, A., Thomas, D. y Vandenberg, J. (2010). Galaxy Zoo: reproducing galaxy morphologies via machine learning☆. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1111/j.1365-2966.2010.16713.x

## 2. Propósito y Problema Abordado

Evaluar si una red neuronal artificial (ANN) entrenada sobre parámetros fotométricos y estructurales independientes de la distancia puede reproducir las clasificaciones visuales humanas de Galaxy Zoo a escala de ~1 millón de galaxias en SDSS DR6.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** SDSS Data Release 6 (DR6) con etiquetas visuales de Galaxy Zoo (~1 millón de objetos; entrenamiento con 75 000 galaxias y evaluación sobre el resto de la muestra, incluyendo pruebas con conjuntos de entrenamiento incompletos en magnitud; Abstract p. 1, Secc. 6 p. 10).
- **Taxonomía / Variables:** Tres clases morfológicas principales de Galaxy Zoo (galaxias tempranas/elípticas, espirales y fuentes puntuales/artefactos) predichas a partir de colores (g-r, r-i), parámetros de ajuste de perfiles (de Vaucouleurs/exponencial), concentración Petrosiana (r90/r50) y momentos adaptativos de forma/textura (Tablas 1–2, p. 3–4).
- **Modelo / Metodología:** Red neuronal artificial supervisada (arquitectura tipo perceptrón multicapa basada en Lahav et al. 1995 / Collister & Lahav 2004) comparando distintos conjuntos de atributos de entrada y analizando robustez frente a muestras de entrenamiento incompletas en magnitud aparente (Secc. 3–5, p. 3–7).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Con colores y ajuste de perfiles, la ANN acierta en 87% de tempranas, 86% de espirales y 95% de fuentes puntuales/artefactos; al incorporar parámetros adaptativos de forma y textura, el rendimiento sube a 92% en tempranas, 92% en espirales y 96% en artefactos (>90% en las tres clases, p. 7), manteniéndose estable incluso cuando el entrenamiento es incompleto en magnitud (Abstract, p. 1).

## 5. Limitaciones y Brechas Identificadas

Opera sobre atributos tabulares extraídos de SDSS (no sobre píxeles crudos), se restringe a tres categorías muy gruesas y no aborda subtipos de Hubble/T-Type ni transferencia entre distintos telescopios.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `fundacional`
- **Sección(es) destino:** 2.1 Marco histórico; 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Texto completo verificado: estudio pionero pre-2016 que demuestra la viabilidad de reproducir clasificaciones ciudadanas de Galaxy Zoo en SDSS DR6 mediante redes neuronales artificiales entrenadas en 75 000 objetos (>90% de acuerdo en las 3 clases), estableciendo el puente histórico entre ciencia ciudadana y aprendizaje automático masivo.
- **Citas / datos clave verificados (con sección/página):** En la p. 7 y Secc. 6 (p. 10) se demuestra históricamente por primera vez que el aprendizaje automático entrenado sobre etiquetas de Galaxy Zoo supera el 90% de concordancia con humanos (92%/92%/96%), aunque su éxito depende críticamente de la selección de atributos morfológicos estructurales más allá del color.
