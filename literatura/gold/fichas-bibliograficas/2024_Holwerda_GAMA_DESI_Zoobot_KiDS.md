# Ficha Bibliográfica: `holwerda2024gama`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-006` / `REC-0021`
- **Clave BibTeX:** `holwerda2024gama`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Benne Willem Holwerda; Clayton Robertson; Kyle Cook; Kevin A. Pimbblet; Sarah Casura; Anne E. Sansom; Divya Patel; Trevor Alexander Butrum; David H W Glass; L. S. Kelvin; I. K. Baldry; Roberto De Propris; S. P. Bamford; Karen L. Masters; Maria Babakhanyan Stone; Tim Hardin; Mike Walmsley; J. Liske; S M Rafee Adnan
- **Año:** 2024
- **Título:** The Galaxy Zoo catalogues for Galaxy And Mass Assembly (GAMA) survey
- **Revista / Publicación:** Publications of the Astronomical Society of Australia
- **DOI:** https://doi.org/10.1017/pasa.2024.109
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `hybrid;green_arxiv`
- **Archivo PDF en Gold:** [`2024_Holwerda_GAMA_DESI_Zoobot_KiDS.pdf`](../pdfs/articulos/2024_Holwerda_GAMA_DESI_Zoobot_KiDS.pdf) (`20` págs., `4644` KB)
- **SHA-256:** `f413f87acef680bc33e04e1a549df41af3bbd6b7846d2feaa9290d0025afa8cb`
- **Referencia APA 7.ª edición:**
  > Holwerda, B. W., Robertson, C., Cook, K., Pimbblet, K. A., Casura, S., Sansom, A. E., Patel, D., Butrum, T. A., Glass, D. H. W., Kelvin, L. S., Baldry, I. K., De Propris, R., Bamford, S. P., Masters, K. L., Stone, M. B., Hardin, T., Walmsley, M., Liske, J. y Adnan, S. M. R. (2024). The Galaxy Zoo catalogues for Galaxy And Mass Assembly (GAMA) survey. *Publications of the Astronomical Society of Australia*. https://doi.org/10.1017/pasa.2024.109

## 2. Propósito y Problema Abordado

Validar y comparar cruzadamente los catálogos morfológicos de Galaxy Zoo en los campos ecuatoriales de GAMA obtenidos a partir de dos dominios observacionales distintos —KiDS (votación directa) y DESI Legacy Surveys (predicciones extrapoladas con Zoobot)— y contrastarlos contra clasificaciones visuales expertas.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Campos ecuatoriales G09, G12 y G15 del relevamiento GAMA (~35 000 fuentes emparejadas dentro de 2" entre KiDS-GZ y DESI-GZ Zoobot). Profundidades comparadas (Tabla 1, p. 5): KiDS (sdss-g 25.2, sdss-r 25.0, sdss-i 23.5 mag; seeing ~0.7") frente a DESI-LS (sdss-g 23.48–23.72, sdss-r 22.87–23.27, sdss-i 22.22–22.29 mag, al menos ~1–2 mag menos profundo y con peor resolución variable). Validación externa con clasificaciones visuales expertas de Driver et al. (2022) y Stone et al. (2023; 58 cuásares solapados).
- **Taxonomía / Variables:** Árbol de decisión Galaxy Zoo 4 (preguntas T00–T09: T00 Smooth vs Features, T01 Edge-on, T02 Bar, T03 Spiral arms, T04 Bulge prominence, T05/T06 Spiral winding y número de brazos m=1..4, T07 Edge-on bulge, T08 Roundness, T09 Mergers), contrastado con clases visuales expertas (E-S0, Sa/Sb, Sc o tardías en Stone et al. 2023; Elliptical, cBD, dBD, Disk en Driver et al. 2022). Métricas: correlación lineal de Pearson R, correlación de rangos de Spearman R, pruebas Kolmogorov-Smirnov (KS) y diferencias de fracción de voto.
- **Modelo / Metodología:** Emparejamiento posicional de catálogos (MATCH_COORDS_SKY en Astropy, radio 2") comparando votaciones ciudadanas directas sobre imágenes RGB KiDS (canal verde sintetizado) frente a fracciones de voto predichas por Zoobot (EfficientNetB0 entrenado en Galaxy Zoo DESI-LS, Walmsley et al. 2023) sobre imágenes RGB DESI-LS; análisis pregunta por pregunta, contraste con clasificaciones expertas y replicación astrofísica de la relación número de brazos–tasa de formación estelar (MAGPHYS).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Correlaciones globales entre KiDS-GZ y DESI-LS Zoobot (Tabla 3, p. 12): T00 Smooth/Features Pearson R=0.83 / Spearman R=0.80; T01 Edge-on R=0.97 / 0.78; T02 Bar R=0.79 / 0.78; T03 Spiral arms R=0.80 / 0.71; T04 Bulge R=0.84 / 0.62; T05 Spiral winding R=0.84 / 0.85; T07 Edge-on bulge R=0.87 / 0.83; T08 Roundness R=0.85–0.92; mientras el conteo de brazos muestra fuerte caída en T06-1 (R=0.56, Spearman R=0.27) y T06-4 (R=0.65). Pese al acuerdo poblacional global, existe alta dispersión por galaxia individual (varias decenas de puntos porcentuales, Secc. 8, p. 15) y un desplazamiento sistemático claro en T00 (Fig. 22, p. 15) donde DESI+Zoobot asigna mayor fracción a 'smooth' para galaxias que en KiDS muestran disco/rasgos; una vez detectados rasgos en T00, T03 se equilibra alrededor de diferencia cero.

## 5. Limitaciones y Brechas Identificadas

Las imágenes de DESI-LS y KiDS difieren simultáneamente en profundidad, seeing, generación de color RGB y método de etiquetado (voto directo vs extrapolación Zoobot), lo que impide aislar estadísticamente cada factor por separado; además, los autores advierten contra el uso de detalles morfológicos <1 kpc para z>0.1 debido a la resolución de ~0.7" (Secc. 7, p. 15).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Compara directamente las predicciones morfológicas de DESI+Zoobot frente a Galaxy Zoo KiDS y clasificaciones visuales expertas (tipo Hubble) en ~35 000 galaxias ecuatoriales de GAMA, demostrando cuantitativamente un sesgo sistemático de DESI+Zoobot hacia galaxias 'smooth' inducido por menor profundidad fotométrica (~1.7–2.1 mag menos en banda r) y peor seeing.
- **Citas / datos clave verificados (con sección/página):** 1) Las predicciones de DESI+Zoobot presentan un sesgo sistemático hacia la clase 'smooth' respecto a KiDS en la pregunta raíz T00 debido a que las imágenes más someras de DESI (r=22.87–23.27 vs KiDS r=25.0 mag) ocultan discos y brazos espirales de bajo brillo superficial, induciendo ese sesgo desde el entrenamiento de Zoobot (Resumen, Tabla 1 p. 5, Fig. 22 y Secc. 7–8, p. 15). 2) Aunque las correlaciones globales son altas (R=0.79–0.97 en preguntas principales), las fracciones individuales divergen en decenas de puntos porcentuales y caen en detalles finos como número de brazos (T06-1: Pearson R=0.56, Spearman R=0.27; Tabla 3, p. 12).
