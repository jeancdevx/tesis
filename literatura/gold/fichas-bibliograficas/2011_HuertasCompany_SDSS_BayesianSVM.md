# Ficha Bibliográfica: `huertascompany2011svm`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-057` / `REC-0387`
- **Clave BibTeX:** `huertascompany2011svm`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `libros-y-fundamentos`
- **Autor(es):** Huertas-Company, M.; Aguerri, J. A. L.; Bernardi, M.; Mei, S.; Sánchez Almeida, J.
- **Año:** 2011
- **Título:** Revisiting the Hubble sequence in the SDSS DR7 spectroscopic sample: a publicly available Bayesian automated classification
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/201015735
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze;green_arxiv`
- **Archivo PDF en Gold:** [`2011_HuertasCompany_SDSS_BayesianSVM.pdf`](../pdfs/libros-y-fundamentos/2011_HuertasCompany_SDSS_BayesianSVM.pdf) (`15` págs., `868` KB)
- **SHA-256:** `1ff80d577ab7225512d589caaba2f35bd27ee729280207fba900dc17208a30c6`
- **Referencia APA 7.ª edición:**
  > Huertas-Company, M., Aguerri, J. A. L., Bernardi, M., Mei, S. y Sánchez Almeida, J. (2011). Revisiting the Hubble sequence in the SDSS DR7 spectroscopic sample: a publicly available Bayesian automated classification. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/201015735

## 2. Propósito y Problema Abordado

Construir y publicar una clasificación morfológica automatizada probabilística basada en Máquinas de Vectores de Soporte (SVM) en cuatro clases de la secuencia de Hubble para ~700 000 galaxias espectroscópicas de SDSS DR7.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Muestra espectroscópica SDSS DR7 (698 420 galaxias hasta m_r ~ 18, Secc. 2, p. 2), entrenada con el catálogo visual de Fukugita et al. (2007, 2 253 galaxias brillantes m_r < 16) y validada contra Nair & Abraham (2010, ~14 000 galaxias) y Galaxy Zoo 1 (Secc. 5, p. 5–7).
- **Taxonomía / Variables:** Cuatro probabilidades continuas que reflejan la transición a lo largo de la secuencia de Hubble —P(E), P(S0), P(Sab), P(Scd)— mapeadas desde los índices T de Fukugita (2007) (E: T<1, S0: T=1, Sab: 2<T<4, Scd: 4<=T<7 incluyendo irregulares, p. 2) y contrastadas con los T-Types de NA10.
- **Modelo / Metodología:** Clasificación supervisada mediante SVM probabilístico (libSVM / enfoque galSVM) sobre parámetros fotométricos y morfológicos (concentración r90/r50, razón de ejes b/a, color g-r en banda i), con análisis de sensibilidad al conjunto de entrenamiento mediante 10 reentrenamientos aleatorios de 500 galaxias (Secc. 3–4, p. 2–5).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Clasifica 698 420 galaxias con una dispersión media de probabilidad de ~12% al variar el conjunto de entrenamiento (comparable o menor a la dispersión entre clasificadores humanos, Secc. 4.2, p. 4–5); solo 3 013 galaxias (0.4% de la muestra) caen en región incierta (rango máximo-mínimo de probabilidad < 0.15, Secc. 4.3, p. 5) y las distribuciones de probabilidad muestran fuerte concordancia con los T-Types de Nair & Abraham (2010, Fig. 6, p. 7).

## 5. Limitaciones y Brechas Identificadas

Depende de descriptores fotométricos y de color (g-r) precalculados sobre SDSS —lo cual acopla parcialmente morfología y población estelar— y extrapola un entrenamiento brillante (m_r < 16) a galaxias más débiles (m_r ~ 18) en solo 4 clases gruesas.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `fundacional`
- **Sección(es) destino:** 2.1 Marco histórico; 2.3 Base teórica
- **Justificación de congelación Gold:** Texto completo verificado: hito fundacional pre-DL que introduce la clasificación morfológica probabilística bayesiana automatizada (SVM) en 4 clases de Hubble (E, S0, Sab, Scd) para 698 420 galaxias de SDSS DR7, entrenada sobre Fukugita (2007) y validada frente a Nair & Abraham (2010) y GZ1.
- **Citas / datos clave verificados (con sección/página):** En la Secc. 7 (p. 8) se formula el principio teórico clave de que asignar probabilidades continuas por clase en lugar de etiquetas rígidas se adapta mejor a la transición continua de la secuencia de Hubble; la Secc. 4.2 (p. 4–5) cuantifica una variabilidad base de ~12% debida al muestreo de entrenamiento.
