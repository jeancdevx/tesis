# Ficha Bibliográfica: `berman2026calibration`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-050` / `REC-0129`
- **Clave BibTeX:** `berman2026calibration`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** E. Berman; Jacob Ginesin; Pacini, Marco; Robin Walters
- **Año:** 2026
- **Título:** On Uncertainty Calibration for Equivariant Functions
- **Revista / Publicación:** Transactions on machine learning research
- **DOI:** https://doi.org/10.48550/arxiv.2510.21691
- **Cuartil verificado (SCImago SJR):** `Q2`
- **Estado Open Access:** `diamond`
- **Archivo PDF en Gold:** [`2026_Berman_Calibration_Equivariant_Galaxy.pdf`](../pdfs/articulos/2026_Berman_Calibration_Equivariant_Galaxy.pdf) (`46` págs., `2010` KB)
- **SHA-256:** `0c1a3e7ff02297c200042abd24b73d6f885e2f82487b7b9fdecfff8dfb94c2de`
- **Referencia APA 7.ª edición:**
  > Berman, E., Ginesin, J., Pacini, M. y Walters, R. (2026). On Uncertainty Calibration for Equivariant Functions. *Transactions on machine learning research*. https://doi.org/10.48550/arxiv.2510.21691

## 2. Propósito y Problema Abordado

Establecer cotas teóricas y evidencia experimental sobre cómo la invariancia y equivariancia grupal afectan los errores de calibración de incertidumbre (ECE en clasificación y ENCE en regresión), evaluando su comportamiento real en clasificación morfológica de galaxias bajo degradación por PSF.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Datos reales de clasificación morfológica de galaxias de los relevamientos DESI y SDSS (Galaxy Zoo) sometidos a niveles progresivos de convolución de función de dispersión de punto (PSF, ε = 0.0 a 2.5; Secc. 4.7.2, p. 17–18 y Apéndice F), junto con conjuntos sintéticos de verificación teórica.
- **Taxonomía / Variables:** Exactitud de clasificación y Expected Calibration Error (ECE) como función del orden del grupo de simetría (cíclico C_n y diedral D_n aproximando invariancia E(2)) y del nivel de desenfoque PSF ε, más Expected Normalized Calibration Error (ENCE) en regresión.
- **Modelo / Metodología:** Demostración matemática de cotas inferiores y superiores para ECE y ENCE bajo equivariancia exacta y desajustada, complementada con experimentos empíricos entrenando CNNs equivariantes (capas convolucionales C_n y D_n con n = 1 a 12) sobre imágenes de galaxias de DESI y SDSS bajo ruido PSF variable (Secc. 4.7.2, p. 17–18).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En galaxias DESI bajo convolución PSF (Fig. 4, p. 18), la exactitud aumenta de forma casi monótona con el orden del grupo cíclico (de ~0.70–0.80 hasta ~0.85 con bajo ruido PSF ε = 0.0), pero el ECE (~0.065–0.085) varía abruptamente y NO mejora de manera monótona con mayor simetría ni bajo cambio de PSF; tendencias análogas se confirman en SDSS y grupos diedrales (Apéndice F). En datos con desajuste de simetría (Fig. 3, p. 17), una equivariancia incorrecta eleva el ECE hasta 25%.

## 5. Limitaciones y Brechas Identificadas

Se centra en CNNs equivariantes desde cero y métricas globales de clasificación sin evaluar modelos fundacionales preentrenados como Zoobot ni la taxonomía completa de Hubble–de Vaucouleurs.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_4_metricas_catalogos`
- **Sección(es) destino:** 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: aporta un marco teórico y empírico riguroso (TMLR 2026) sobre calibración de incertidumbre (ECE y ENCE) en redes neuronales equivariantes, probado directamente en clasificación morfológica de galaxias de DESI y SDSS (Galaxy Zoo) bajo distintos niveles de convolución PSF (Secc. 4.7.2, Fig. 4, p. 17–18 y Apéndice F), demostrando que exactitud y ECE se desacoplan ante variaciones de PSF.
- **Citas / datos clave verificados (con sección/página):** La Secc. 4.7.2 y Fig. 4 (p. 17–18) demuestran un resultado crucial para el diseño metodológico de nuestra tesis: al variar el dominio observacional (convolución PSF y cambio entre DESI y SDSS), la exactitud y la calibración probabilística (ECE) se comportan de forma desacoplada, haciendo obligatorio reportar métricas de calibración junto con exactitud y F1.
