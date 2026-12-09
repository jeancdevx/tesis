# Ficha Bibliográfica: `dominguezsanchez2022manga`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-042` / `REC-0025`
- **Clave BibTeX:** `dominguezsanchez2022manga`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** H. Domínguez Sánchez; Berta Margalef-Bentabol; Mariangela Bernardi; Marc Huertas-Company
- **Año:** 2022
- **Título:** SDSS-IV DR17: final release of MaNGA PyMorph photometric and deep-learning morphological catalogues
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stab3089
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze;green_arxiv`
- **Archivo PDF en Gold:** [`2022_DominguezSanchez_MaNGA_DR17_TType.pdf`](../pdfs/articulos/2022_DominguezSanchez_MaNGA_DR17_TType.pdf) (`13` págs., `2406` KB)
- **SHA-256:** `e4f2db47e7d6098d6b094cc433e566afebe7f0b401d0f9acdfc1fa9b452b22f0`
- **Referencia APA 7.ª edición:**
  > Sánchez, H. D., Margalef-Bentabol, B., Bernardi, M. y Huertas-Company, M. (2022). SDSS-IV DR17: final release of MaNGA PyMorph photometric and deep-learning morphological catalogues. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stab3089

## 2. Propósito y Problema Abordado

Presentar y validar el lanzamiento final SDSS-IV DR17 de los catálogos fotométrico (MPP-VAC-DR17) y morfológico basado en aprendizaje profundo (MDLM-VAC-DR17) para toda la muestra MaNGA, reduciendo sesgos en T-Type e incorporando incertidumbres k-fold y validación visual.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** SDSS-IV MaNGA DR17 (10 293 observaciones correspondientes a 10 127 galaxias únicas en bandas g, r, i de SDSS), entrenado sobre el catálogo visual de Nair & Abraham (2010, N_train = 10 000, N_test = 1 348) y comparado con GZ2 y la versión anterior DR15 (Fischer et al. 2019).
- **Taxonomía / Variables:** Escala continua T-Type de Hubble–de Vaucouleurs (-4 a ~9), probabilidades binarias complementarias PLTG (separación ETG/LTG), PS0 (separación fina E vs S0 dentro de T-Type < 0), P_edge-on y P_bar, más clasificación visual experta VC (1=E, 2=S0, 3=S/Irr) y bandera de confiabilidad VF (0 confiable, 1 incierta).
- **Modelo / Metodología:** CNN de 4 capas convolucionales sobre recortes RGB (3, 69, 69) (~2.60M parámetros en clasificadores binarios; capa densa adicional en regresión T-Type para reducir sesgo en T-Type < 0), entrenada mediante validación cruzada k-fold (k = 15 para T-Type, k = 10 para modelos binarios) reportando media y desviación estándar como incertidumbre (Secc. 3.2 y Conclusiones, p. 5, 12).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

El clasificador PLTG recupera 98% de elípticas (TN) y 97% de espirales tardías S2 (TP), mientras que en clases intermedias clasifica 59%/41% (ETG/LTG) para S0 y 27%/73% para S1 (Secc. 3.3, p. 6). Frente a la inspección visual (Tabla 2, p. 7), la concordancia es del 95% en E (solo 4% S0 y 1% S) y 96% en S0. La selección más restrictiva combina T-Type, PLTG, PS0 y VC=VF=0 obteniendo 2 467 E, 891 S0 y 5 125 S, pero deja 1 810 galaxias (~18%) sin clase asignada (Secc. 3.4.1, p. 10).

## 5. Limitaciones y Brechas Identificadas

Se documenta una dispersión intrínseca elevada del modelo de T-Type en la zona transicional (-1 < T-Type < 2, Abstract p. 1 y Fig. 8 p. 7), donde cae bruscamente la fracción de clasificaciones visuales confiables y donde las galaxias S0 resultan altamente sensibles al criterio de selección (de 1 315 galaxias con T-Type > 0 y PLTG < 0.5, 44% son visualmente S0 pero solo 33 tienen VF=0, p. 10); además se limita al dominio óptico SDSS.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: libera la versión final DR17 de los catálogos MaNGA PyMorph (MPP-VAC-DR17) y MaNGA Deep Learning Morphology (MDLM-VAC-DR17) para 10 127 galaxias únicas, mejorando sustancialmente el release previo DR15 (REC-0487) en recuperación de T-Type, separación E/S0, clasificador binario PLTG, incertidumbres k-fold e inspección visual integral.
- **Citas / datos clave verificados (con sección/página):** En la Secc. 3.3 (p. 6–7) y Secc. 3.4.1 (p. 10) se evidencia empíricamente que la frontera E/S0/Sa (-1 < T-Type < 2) concentra la mayor dispersión tanto en CNN como en inspección visual experta, justificando métricas diferenciadas por clase y análisis de incertidumbre en tipos intermedios de Hubble.
