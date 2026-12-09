# Ficha Bibliográfica: `fraixburnet2023efigi`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-040` / `REC-0165`
- **Clave BibTeX:** `fraixburnet2023efigi`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Didier Fraix‐Burnet
- **Año:** 2023
- **Título:** Machine learning and galaxy morphology: for what purpose?
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stad1654
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze;green_arxiv`
- **Archivo PDF en Gold:** [`2023_FraixBurnet_ML_EFIGI_Hubble.pdf`](../pdfs/articulos/2023_FraixBurnet_ML_EFIGI_Hubble.pdf) (`18` págs., `889` KB)
- **SHA-256:** `ca76c344be2a8a9f24f6829134085ae09278bf86fb1f30d122c6794005091080`
- **Referencia APA 7.ª edición:**
  > Fraix‐Burnet, D. (2023). Machine learning and galaxy morphology: for what purpose?. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stad1654

## 2. Propósito y Problema Abordado

Examinar críticamente hasta qué punto los algoritmos de aprendizaje automático recuperan las 18 clases completas de Hubble–de Vaucouleurs del catálogo EFIGI e identificar qué características físicas y observacionales dominan realmente la partición algorítmica de imágenes galácticas.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Catálogo EFIGI (Baillard et al. 2011): 4 458 galaxias locales en SDSS (bandas r, g, i) clasificadas por astrónomos expertos en las 18 etapas de la secuencia revisada de Hubble–de Vaucouleurs (RC3) junto con atributos físicos y morfológicos.
- **Taxonomía / Variables:** Las 18 etapas de la secuencia de Hubble–de Vaucouleurs de EFIGI (de cE/E a Im/dE) contrastadas frente a 47 conglomerados latentes descubiertos por Fisher-EM y parámetros físicos (razón bulbo/total, color (B-V)_T, diámetro intrínseco, floculencia, polvo, fuerza de brazos, inclinación y estrellas de primer plano).
- **Modelo / Metodología:** Modelo de mezcla gaussiana en subespacio latente discriminante (Fisher-EM, aprendizaje automático no supervisado tradicional) aplicado directamente a imágenes preprocesadas con selección óptima del número de grupos mediante el criterio Integrated Complete Likelihood (ICL = 47 grupos) y análisis de tablas de contingencia (Fig. 3, p. 4).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

El criterio ICL selecciona 47 grupos que se agrupan en cinco grandes zonas en el mapa de calor de contingencia frente a los 18 tipos de EFIGI (Fig. 3, p. 4): p. ej., los tipos E, E+ y S0- se concentran en F1–F4, donde F1 contiene 50% de clase E pero también 7% de Sa y 5% de Sb debido a bulbos dominantes y brazos débiles (p. 4–5). El algoritmo discrimina parámetros físicos (B/T, color, tamaño, fuerza de brazos) de manera comparable a EFIGI, pero asigna gran peso a inclinación y contaminación por estrellas de primer plano.

## 5. Limitaciones y Brechas Identificadas

Se basa en un método tradicional no supervisado (Fisher-EM) sobre un solo catálogo local (EFIGI en SDSS) con imágenes PNG optimizadas para el ojo humano, sin evaluar redes profundas preentrenadas ni transferencia multi-relevamiento.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Texto completo verificado: primer análisis crítico que evalúa el aprendizaje automático (Fisher-EM) frente a las 18 etapas completas de Hubble–de Vaucouleurs del catálogo EFIGI (4 458 galaxias), demostrando teórica y empíricamente la difusividad intrínseca de las clases visuales y la sensibilidad algorítmica a distribución de luz, inclinación y estrellas de campo.
- **Citas / datos clave verificados (con sección/página):** En la Secc. 5.1 (p. 5), el autor concluye que debido a la incertidumbre inherente de las etiquetas expertas y la difusividad intrínseca ('intrinsic fuzziness') de las definiciones visuales de Hubble, ninguna herramienta automática puede reproducir de manera exacta el juicio humano sobre las 18 clases completas, fundamentando la necesidad de evaluar errores por clase y ambigüedad observacional.
