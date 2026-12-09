# Ficha Bibliográfica: `dominguezsanchez2018sdss`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-034` / `REC-0252`
- **Clave BibTeX:** `dominguezsanchez2018sdss`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** H. Domínguez Sánchez; M Huertas-Company; Mariangela Bernardi; Diego Tuccillo; J. L. Fischer
- **Año:** 2018
- **Título:** Improving galaxy morphologies for SDSS with Deep Learning
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/sty338
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `green;green_arxiv`
- **Archivo PDF en Gold:** [`2018_DominguezSanchez_SDSS_TType_DL.pdf`](../pdfs/articulos/2018_DominguezSanchez_SDSS_TType_DL.pdf) (`18` págs., `2353` KB)
- **SHA-256:** `91602cbcc434e7814d942d62074e06cb5f17bd7d2aa44c70ee7ab6032e02ee4d`
- **Referencia APA 7.ª edición:**
  > Sánchez, H. D., Huertas-Company, M., Bernardi, M., Tuccillo, D. y Fischer, J. L. (2018). Improving galaxy morphologies for SDSS with Deep Learning. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/sty338

## 2. Propósito y Problema Abordado

Generar y liberar un catálogo morfológico de alta precisión para ~670 000 galaxias de SDSS DR7 mediante CNN entrenadas para predecir tanto el parámetro numérico T-Type de la secuencia de Hubble (y probabilidad E vs S0) como las preguntas morfológicas de Galaxy Zoo 2.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** SDSS DR7 (muestra de ~670 000 galaxias de Meert et al. 2015, 2016; imágenes RGB a color) entrenadas sobre los catálogos de clasificación visual experta de Nair & Abraham (2010, ~14 000 galaxias con T-Type) y Galaxy Zoo 2 (GZ2), con validación adicional contra Cheng et al. (2011).
- **Taxonomía / Variables:** Doble esquema taxonómico: (1) Secuencia de Hubble numérica continua T-Type (de Vaucouleurs 1963: E = -5, S0 entre -3 y 0, espirales Sa–Sm/Irr > 0) más probabilidad auxiliar P_S0 para separar elípticas puras (E) de lenticulares (S0) cuando T-Type <= 0; y (2) 7 preguntas binarias de GZ2 (disk/features, edge-on, bar, bulge prominence, roundness, mergers) más barras de Nair & Abraham (2010).
- **Modelo / Metodología:** Redes neuronales convolucionales (CNN) entrenadas sobre recortes a color de SDSS; regresión continua para T-Type sobre Nair & Abraham (2010), clasificación binaria con transferencia de pesos desde el modelo T-Type para P_S0 (4 000 galaxias con T-Type <= 0), y clasificadores binarios sobre muestras limpias de GZ2 (P > 0.8 o P > 0.7 y >=5 votos).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Abstract (p. 1), Sec. 5.1–5.2 (pp. 12–13) y Conclusions (p. 15): Para T-Type en regresión, alcanza sesgo promedio b = 0.03 y dispersión media sigma = 1.1 (menor que clasificadores SVM previos de Meert et al. 2015 con sigma = 1.4, y comparable o menor que la dispersión entre expertos humanos). En separación E vs S0 (681 galaxias de prueba con T-Type <= 0), solo 6% de las elípticas puras (T-Type = -5) reciben P_S0 > 0.5 y 90% de S0/a reciben P_S0 > 0.5; contra Cheng et al. (2011), 95% de BC=3 (Sa) y solo 11% de BC=1 (E) obtienen P_S0 > 0.5. En preguntas GZ2 sobre muestra de prueba equivalente al entrenamiento logra exactitud >97% y precisión/recall >90%.

## 5. Limitaciones y Brechas Identificadas

Entrenado y evaluado exclusivamente en un dominio (SDSS DR7); la precisión se reporta sobre muestras limpias con las mismas características observacionales del entrenamiento, la separación T-Type se vuelve ruidosa en T-Type altos por escasez estadística y en T-Type = 0 requiere un segundo modelo especializado P_S0, y no utiliza calibración probabilística bayesiana ni modelos fundacionales.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 1.1 Planteamiento; 2.1 Marco histórico; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Pilar fundacional de la clasificación profunda de la secuencia de Hubble / T-Type (~670 000 galaxias SDSS DR7 entrenadas con Nair & Abraham 2010 y GZ2), referencia ineludible para operacionalizar la taxonomía de Hubble–de Vaucouleurs (T-Type y separación E vs S0) mediante redes convolucionales.
- **Citas / datos clave verificados (con sección/página):** 1) Sec. 5.1 y Conclusions (pp. 12, 15): La CNN entrenada en Nair & Abraham (2010) predice el T-Type de la secuencia de Hubble con sesgo b = 0.03 y dispersión sigma = 1.1, inferior a métodos SVM previos (sigma = 1.4) y comparable a la concordancia inter-experto. 2) Sec. 5.2 (pp. 12–13): La transición E/S0 presenta la mayor dispersión en T-Type=0, por lo que requiere modelado dedicado (P_S0) aplicable solo a galaxias con T-Type <= 0.
