# Ficha Bibliográfica: `marchuk2026egide`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-016` / `REC-0465`
- **Clave BibTeX:** `marchuk2026egide`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Marchuk, Alexander A.; Savchenko, Sergey S.; Makarov, Dmitry I.; Reshetnikov, Vladimir P.; Chugunov, Ilia V.; Kozlov, Matvey D.; Antipova, Aleksandra V.; Sypkova, Anastasia M.; Rubtsov, Evgenii V.; Bizyaev, Dmitry V.
- **Año:** 2026
- **Título:** The Edge-On Galaxies in the DESI Survey (EGIDE): Sample Building and Photometry
- **Revista / Publicación:** Galaxies
- **DOI:** https://doi.org/10.3390/galaxies14030061
- **Cuartil verificado (SCImago SJR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2026_Marchuk_EGIDE_Zoobot_DESIDR10.pdf`](../pdfs/articulos/2026_Marchuk_EGIDE_Zoobot_DESIDR10.pdf) (`38` págs., `11406` KB)
- **SHA-256:** `d3d6e9b3add59b428ed62244430bc0741343a956e0740ba6026640c7ab186cd7`
- **Referencia APA 7.ª edición:**
  > Marchuk, A. A., Savchenko, S. S., Makarov, D. I., Reshetnikov, V. P., Chugunov, I. V., Kozlov, M. D., Antipova, A. V., Sypkova, A. M., Rubtsov, E. V. y Bizyaev, D. V. (2026). The Edge-On Galaxies in the DESI Survey (EGIDE): Sample Building and Photometry. *Galaxies*. https://doi.org/10.3390/galaxies14030061

## 2. Propósito y Problema Abordado

Construir el catálogo EGIDE de galaxias de canto (edge-on) sobre toda la huella de DESI Legacy Imaging Surveys DR10 mediante ajuste fino de ensambles del modelo Zoobot (convnext_nano), analizar sus fallos de detección a gran escala, obtener fotometría homogénea SExtractor (griz) y validar parámetros físicos cruzando múltiples relevamientos.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** DESI Legacy Imaging Surveys DR10 (366,898 bricks, >20,000 deg², 0.262"/px, PSF FWHM ~1.29"/1.18"/1.11" en grz, profundidad ~28.5–29 mag/arcsec², cobertura banda i limitada al 72%): preselección SExtractor de 1.4×10^6 objetos (A_IMAGE > 10 px, 0.4 ≤ ELLIPTICITY ≤ 0.95) → 192,593 candidatos de red → 149,215 galaxias finales en EGIDE. Muestras de entrenamiento procedentes de catálogos externos (EGIPS/Pan-STARRS, RFGC y negativos de HyperLEDA); validación cruzada en Apéndice B con DESI DR1, HyperLEDA, REGALADE y RCSEDv2.
- **Taxonomía / Variables:** Clasificación binaria morfológica de orientación/geometría de disco (edge-on vs not edge-on) más clasificación secundaria binaria de artefactos instrumentales (fugas horizontales de CCD de estrellas brillantes vs discos reales); análisis posterior de relaciones color-aplanamiento (q = b/a) y masa-espesor.
- **Modelo / Metodología:** Ajuste fino de Zoobot (arquitectura convnext_nano preentrenada en ~92 millones de etiquetas de Galaxy Zoo) en tres ensambles independientes de 9 modelos cada uno para las combinaciones de bandas disponibles en DESI DR10: gri (1,226 positivos/negativos), grz (2,543 positivos/negativos) y gi (1,229 positivos/negativos). Criterio de selección por votación mayoritaria (≥5/9 modelos), más un segundo clasificador Zoobot entrenado con 5,000 artefactos de fuga CCD de DESI y verificación visual completa de todos los candidatos.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Los clasificadores individuales del ensamble alcanzan 97% de accuracy en el conjunto de prueba balanceado (Sección 2, p. 5; Fig. A1, p. 25). Sin embargo, al desplegarse sobre 1.4×10^6 objetos reales de DESI DR10 (Sección 2, pp. 5–6), la contaminación por líneas horizontales de fuga CCD obligó a introducir un segundo filtro Zoobot (5,000 artefactos) y la inspección visual posterior eliminó 43,378 de 192,593 candidatos seleccionados por la red (~22.5% de falsos positivos/casos no válidos sobre las detecciones de la red, equivalentes al ~3% de la preselección inicial), produciendo el catálogo final de 149,215 galaxias (98% con redshift; 72% con banda i).

## 5. Limitaciones y Brechas Identificadas

Se restringe a clasificación binaria de galaxias de canto y no evalúa la taxonomía multiclase de Hubble/T-Type; evidencia que el desempeño de Zoobot en pruebas curadas (97%) no garantiza pureza equivalente en inferencia abierta sobre un catálogo completo sin filtrado de artefactos propios del relevamiento y supervisión humana, y que galaxias demasiado grandes no son detectadas por la red y deben añadirse manualmente (Sección 4, p. 11; Fig. A2, p. 25).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes
- **Justificación de congelación Gold:** Evidencia empírica crítica verificada a texto completo (Galaxies 2026) sobre el despliegue a escala de todo el cielo de Zoobot (convnext_nano) en DESI Legacy Imaging Surveys DR10 (>20,000 deg², 1.4 millones de candidatos iniciales): documenta que, pese a alcanzar 97% de accuracy en conjuntos curados de prueba, la aplicación real en el dominio DESI DR10 exige entrenar 3 ensambles separados por cobertura incompleta de bandas (gri, grz, gi), entrenar un segundo Zoobot para filtrar falsos positivos por fugas de CCD alrededor de estrellas brillantes, y aun así descartar manualmente el 22.5% (43,378 de 192,593) de los candidatos seleccionados por la red.
- **Citas / datos clave verificados (con sección/página):** 1) Sección 2 (p. 5): «From the 192593 net-selected objects, we remove 43378 or roughly 25% of the initial sample» pese a obtener 97% de accuracy en validación, mostrando la brecha entre evaluación en banco de pruebas y despliegue en el dominio real DESI DR10. 2) Apéndice A (p. 26): la cobertura desigual de bandas en DESI DR10 (i-band solo 72%) impide usar un único clasificador Zoobot de dimensión fija y obliga a entrenar tres ensambles independientes (gri, grz, gi).
