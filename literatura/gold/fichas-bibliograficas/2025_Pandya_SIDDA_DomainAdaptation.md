# Ficha Bibliográfica: `pandya2025sidda`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-004` / `REC-0190`
- **Clave BibTeX:** `pandya2025sidda`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Pandya, Sneh; Patel, Purvik; Nord, Brian D.; Walmsley, Mike; Ćiprijanović, Aleksandra
- **Año:** 2025
- **Título:** SIDDA: SInkhorn Dynamic Domain Adaptation for image classification with equivariant neural networks
- **Revista / Publicación:** Machine Learning: Science and Technology
- **DOI:** https://doi.org/10.1088/2632-2153/adf701
- **Cuartil verificado (SCImago SJR):** `Q2`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2025_Pandya_SIDDA_DomainAdaptation.pdf`](../pdfs/articulos/2025_Pandya_SIDDA_DomainAdaptation.pdf) (`29` págs., `4444` KB)
- **SHA-256:** `feebf93d2117191f2825c47f14810f489ce5df3ffdddd65a99623e634ae78203`
- **Referencia APA 7.ª edición:**
  > Pandya, S., Patel, P., Nord, B. D., Walmsley, M. y Ćiprijanović, A. (2025). SIDDA: SInkhorn Dynamic Domain Adaptation for image classification with equivariant neural networks. *Machine Learning: Science and Technology*. https://doi.org/10.1088/2632-2153/adf701

## 2. Propósito y Problema Abordado

Introducir SIDDA (SInkhorn Dynamic Domain Adaptation) combinando transporte óptimo regularizado (divergencia de Sinkhorn con hiperparámetros dinámicos entrenables) y redes neuronales equivariantes al grupo diedral (ENN) para mitigar el covariate shift entre telescopios, niveles de ruido y PSF, mejorando exactitud y calibración probabilística.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Benchmark astronómico real principal: Galaxy Zoo Evo — dominio fuente GZ2 SDSS (bandas gri, mr<17, z<0.25) hacia dominio destino GZ DESI (DECaLS/MzLS/BASS/DES, bandas grz, mr<19, z<0.4), con 40 000 imágenes por dominio (32 000 entrenamiento/validación, 8 000 prueba, 100x100x3). Benchmarks controlados adicionales: objetos astronómicos simulados (DeepBench: espirales, elípticas y estrellas con ruido Poisson), Shapes y MNIST-M con ruido Poisson y desenfoque PSF, más MRSSC2.
- **Taxonomía / Variables:** En Galaxy Zoo Evo: 6 clases morfológicas discretas agregadas de conteos de votos ('smooth-round', 'smooth-cigar', 'unbarred spiral', 'edge-on-disk', 'barred spiral' y 'featured'). Métricas: Exactitud (Source y Target), Expected Calibration Error (ECE), Brier score y Silhouette score en espacio latente.
- **Modelo / Metodología:** Comparación sistemática entre CNN estándar y redes equivariantes al grupo diedral (D4, hasta D8), con y sin adaptación de dominio SIDDA (divergencia de Sinkhorn S_sigma en espacio latente con escala sigma dinámica y pesos de pérdida entrenables eta_1, eta_2 optimizados conjuntamente sin ajuste manual), además de comparación frente a MMD gaussiano y distancia Wasserstein exacta (Tabla 5, p. 17).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En Galaxy Zoo Evo (SDSS -> DESI, Tabla 1 p. 13 y Tabla 4 p. 17): una CNN sin DA cae de 81.49±0.32% (fuente) a 70.65±2.26% (destino) con Target ECE 0.324±0.0078 y Brier 0.0538±0.0015; CNN+SIDDA eleva Target Acc a 77.54±0.62% (ECE 0.301, Brier 0.051); D4 sin DA logra 86.65% fuente / 79.48±1.52% destino (ECE 0.271, Brier 0.0411); y D4+SIDDA alcanza 87.58±0.06% fuente y 83.13±0.53% destino (+12.48 pp sobre CNN sin DA), reduciendo Target ECE a 0.241±0.0026 y Brier a 0.0382±0.00048. En benchmarks de ruido/PSF (Tabla 1, p. 13): en Astronomical Objects D4+SIDDA eleva Target Acc de 68.32% (CNN) a 97.19% y en MNIST-M PSF de 75.00% a 93.00%.

## 5. Limitaciones y Brechas Identificadas

SIDDA asume espacio de clases cerrado e idéntico entre dominio fuente y destino (no maneja clases abiertas o desconocidas como DeepAstroUDA; Secc. 6, p. 20), emplea arquitecturas CNN/ENN sin conexiones residuales sobre imágenes reducidas a 100x100 px y no evalúa transferencia hacia taxonomías continuas T-Type ni hacia modelos fundacionales como Zoobot.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Coautorizado por Mike Walmsley (creador de Zoobot) y Aleksandra Ćiprijanović, evalúa directamente el cambio de dominio real en Galaxy Zoo Evo (GZ2 SDSS gri -> GZ DESI grz, 6 clases) cuantificando tanto la caída en exactitud como la degradación en calibración probabilística (ECE y Brier score) y su mitigación mediante redes equivariantes D4 y adaptación dinámica de Sinkhorn (SIDDA).
- **Citas / datos clave verificados (con sección/página):** 1) El cambio de dominio real entre GZ2 SDSS (gri, mr<17) y GZ DESI (grz, mr<19) reduce la exactitud de una CNN en casi 11 puntos (81.49% -> 70.65%) y deteriora severamente la calibración (Target ECE 0.324), lo cual se mitiga combinando simetrías equivariantes D4 y SIDDA hasta 83.13% y ECE 0.241 (Tablas 1 y 4, pp. 13 y 17). 2) La generalización entre relevamientos depende tanto del aprendizaje de representaciones robustas (simetrías rotacionales/reflexivas) como de la alineación explícita de distribuciones latentes (Secc. 6, p. 20).
