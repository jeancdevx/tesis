# Ficha Bibliográfica: `kolesnikov2024hybrid`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-025` / `REC-0164`
- **Clave BibTeX:** `kolesnikov2024hybrid`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** I Kolesnikov; V M Sampaio; R. R. de Carvalho; Christopher J. Conselice; Sandro B Rembold; Celso Mendes; Reinaldo Roberto Rosa
- **Año:** 2024
- **Título:** Unveiling galaxy morphology through an unsupervised-supervised hybrid approach
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stad3934
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `hybrid;green_arxiv`
- **Archivo PDF en Gold:** [`2024_Kolesnikov_Hybrid_EGG_CNN.pdf`](../pdfs/articulos/2024_Kolesnikov_Hybrid_EGG_CNN.pdf) (`27` págs., `5441` KB)
- **SHA-256:** `4765ba5b2d19a00950e7251fe105f942d16d2e2074ffd59bd542af95dd489c6a`
- **Referencia APA 7.ª edición:**
  > Kolesnikov, I., Sampaio, V. M., de Carvalho, R. R., Conselice, C. J., Rembold, S. B., Mendes, C. y Rosa, R. R. (2024). Unveiling galaxy morphology through an unsupervised-supervised hybrid approach. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stad3934

## 2. Propósito y Problema Abordado

Proponer y validar un enfoque híbrido no supervisado-supervisado basado en el sistema morfométrico EGG (Entropía, Gini y Gradient Pattern Analysis), mapas autoorganizados (SOMbrero) y CNN (Xception) para replicar clasificaciones T-Type y visuales en SDSS y extender la metodología a imágenes espaciales de HST.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** SDSS DR7 (intersección de Domínguez Sánchez et al. 2018 y GZ1; evaluación en 661 598 galaxias del catálogo T-Type de Domínguez Sánchez 2018 y catálogo GZ1) y catálogo de demostración emparejado de 654 galaxias comparadas directamente en dos dominios observacionales: resolución SDSS (SDSS-res) frente a Hubble Space Telescope (HST).
- **Taxonomía / Variables:** Separación morfológica Early-Type / Elliptical vs Late-Type / Spiral mapeada desde la secuencia de Hubble T-Type (Domínguez Sánchez et al. 2018) y GZ1, junto con descriptores morfométricos no paramétricos (sistema EGG: Entropía H, Gini G y Gradient Pattern Analysis G2 frente al sistema CAS clásico).
- **Modelo / Metodología:** Pipeline híbrido en dos fases: (1) extracción de métricas morfométricas EGG y agrupamiento no supervisado con SOMbrero para seleccionar clústeres morfológicos puros como conjunto de entrenamiento; (2) entrenamiento de un ensamble CNN basado en Xception (con transfer learning y augmentación) sobre esas etiquetas no supervisadas y evaluación sin reentrenamiento sobre catálogos masivos SDSS y comparación controlada SDSS-res vs HST.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Abstract y Sec. 4.5.2–4.5.3, Figs. 15–16 (pp. 1, 16–18): En clasificación puramente no supervisada sobre SDSS alcanza ~95% de exactitud global (OA). Al replicar sin reentrenamiento el catálogo T-Type de Domínguez Sánchez et al. (2018, 661 598 galaxias) logra OA = 88% (ROC AUC = 0.948), y sobre GZ1 alcanza OA = 89% (ROC AUC = 0.958). En la comparación controlada entre dominios observacionales (Sec. 5.5.1, Figs. 24–25, pp. 21–22), el mismo método aplicado a 654 galaxias pasa de OA = 76.0% (ROC AUC = 0.816) en imágenes SDSS-res a OA = 82.0% (ROC AUC = 0.884) en imágenes de HST, demostrando ganancias directas por mayor resolución y detalle estructural.

## 5. Limitaciones y Brechas Identificadas

Reduce la taxonomía T-Type a una dicotomía binaria (Elíptica vs Espiral) sin distinguir subtipos intermedios (S0, Sa–Sd, Irr), no evalúa modelos fundacionales de pesos abiertos como Zoobot y la comparación inter-dominio SDSS vs HST se restringe a un catálogo demostrativo pequeño (654 galaxias).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Antecedente 2024 de alto rigor que replica explícitamente el catálogo T-Type de Domínguez Sánchez et al. (2018) y clasificaciones visuales GZ1 en SDSS (~661k galaxias) mediante un enfoque híbrido (métricas morfométricas EGG + SOM + CNN Xception) y evalúa directamente el efecto del dominio observacional al comparar las mismas galaxias con resolución SDSS vs HST (Sec. 5).
- **Citas / datos clave verificados (con sección/página):** 1) Sec. 4.5.2–4.5.3 y Figs. 15–16 (pp. 16–18): Un ensamble CNN entrenado con etiquetas no supervisadas derivadas de métricas EGG replica el catálogo T-Type de SDSS (661 598 galaxias) con OA = 88% (AUC = 0.948) y GZ1 con OA = 89% (AUC = 0.958). 2) Sec. 5.5.1 y Figs. 24–25 (pp. 21–22): Evaluar exactamente las mismas galaxias bajo resolución SDSS frente a HST eleva la exactitud global de 76.0% (AUC 0.816) a 82.0% (AUC 0.884), evidenciando el efecto directo de la calidad y resolución observacional sobre el desempeño de las CNN.
