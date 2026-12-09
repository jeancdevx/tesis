# Ficha Bibliográfica: `cheng2021beyond`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-044` / `REC-0032`
- **Clave BibTeX:** `cheng2021beyond`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** T. -Y. Cheng; M. Huertas-Company; C. J. Conselice; A. Aragón-Salamanca; B. E. Robertson; N. Ramachandra
- **Año:** 2021
- **Título:** Beyond the hubble sequence - exploring galaxy morphology with unsupervised machine learning
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stab734
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `hybrid`
- **Archivo PDF en Gold:** [`2021_Cheng_BeyondHubble_VQVAE.pdf`](../pdfs/articulos/2021_Cheng_BeyondHubble_VQVAE.pdf) (`22` págs., `10697` KB)
- **SHA-256:** `eec1560f14d1abcd86e256c2510788ffb3cbbe782cb85a319a9f398479d884ad`
- **Referencia APA 7.ª edición:**
  > Cheng, T. Y., Huertas-Company, M., Conselice, C. J., Aragón-Salamanca, A., Robertson, B. E. y Ramachandra, N. (2021). Beyond the hubble sequence - exploring galaxy morphology with unsupervised machine learning. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stab734

## 2. Propósito y Problema Abordado

Explorar la morfología galáctica mediante aprendizaje no supervisado (VQ-VAE combinado con agrupamiento jerárquico) sin etiquetas previas de Hubble y contrastar los grupos emergentes con la taxonomía clásica de Hubble y las propiedades físicas de las galaxias.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Imágenes ópticas SDSS con etiquetas de referencia T-Type de Domínguez Sánchez et al. (2018) (conjunto desbalanceado realista con 22.7% galaxias tempranas y 77.3% tardías), complementado con etiquetas de irregulares de Fukugita et al. (2007), Nair & Abraham (2010) y Oh et al. (2013) (Tabla 2, p. 6).
- **Taxonomía / Variables:** 27 conglomerados morfológicos descubiertos de forma no supervisada contrastados frente a 5 macro-clases de Hubble mapeadas a T-Type (Tabla 2, p. 6: E = -3, S0 = -2/-1, eSp [S0/a–Sab] = 0–2, lSp [Sb–Sdm] = 3–8, Irr = 10) y parámetros estructurales (índice de Sérsic, concentración, asimetría, Gini, color y masa-tamaño).
- **Modelo / Metodología:** Extractor de características Vector-Quantised Variational Autoencoder (VQ-VAE con 4 capas convolucionales + bloques ResNet, Tabla 1, p. 5) optimizado considerando simultáneamente el desempeño de agrupamiento, acoplado a Hierarchical Clustering (HC) con múltiples umbrales de distancia y orientación galáctica para fijar el número de conglomerados.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Al fusionar los 27 conglomerados en dos grandes grupos binarios (tempranas vs tardías) sobre el conjunto desbalanceado realista (22.7% ETG, 77.3% LTG), el enfoque no supervisado alcanza ~87% de exactitud (Abstract, p. 1). Los 27 grupos muestran separación consistente en índice de Sérsic, concentración, asimetría, coeficiente Gini y diagrama color-magnitud, pero exhiben mezcla sustancial al proyectarse sobre clases visuales transicionales (S0 y espirales tempranas).

## 5. Limitaciones y Brechas Identificadas

El estudio opera exclusivamente sobre imágenes ópticas de un único relevamiento (SDSS), sin evaluar estabilidad frente a cambios de dominio observacional (PSF, profundidad o banda) ni modelos preentrenados como Zoobot.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Texto completo verificado: investiga el aprendizaje no supervisado (VQ-VAE + clustering jerárquico en 27 grupos) frente a los tipos clásicos de Hubble y T-Type de Domínguez Sánchez+18 / Nair & Abraham / Fukugita, aportando evidencia sólida de la ambigüedad intrínseca de las clases visuales transicionales (S0 y espirales tempranas).
- **Citas / datos clave verificados (con sección/página):** En el Abstract (p. 1) y Tabla 2 (p. 6), los autores demuestran que existe una vaguedad intrínseca ('intrinsic vagueness') en los sistemas visuales basados en Hubble, especialmente en galaxias con rasgos transicionales como lenticulares (S0) y espirales tempranas (S0/a–Sab).
