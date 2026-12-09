# Ficha Bibliográfica: `goncalves2026euclid`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-002` / `REC-0464`
- **Clave BibTeX:** `goncalves2026euclid`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Gonçalves, Gustavo F.; Machado, Rubens E. G.; Valença, Raquel R.; Athanassoula, E.; Menéndez-Delmestre, Karín; Bueno-Dalpiaz, Thiago
- **Año:** 2026
- **Título:** The detectability of bars at high redshift: a case study using Euclid-like mock observations of TNG50 simulated galaxies
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stag263
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2026_Goncalves_Euclid_Zoobot_Bars.pdf`](../pdfs/articulos/2026_Goncalves_Euclid_Zoobot_Bars.pdf) (`12` págs., `1059` KB)
- **SHA-256:** `381ae33da948e044233e2e6b959b74a3a9e0efd18e8bc8d553b3d17fa25b4bd8`
- **Referencia APA 7.ª edición:**
  > Gonçalves, G. F., Machado, R. E. G., Valença, R. R., Athanassoula, E., Menéndez-Delmestre, K. y Bueno-Dalpiaz, T. (2026). The detectability of bars at high redshift: a case study using Euclid-like mock observations of TNG50 simulated galaxies. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stag263

## 2. Propósito y Problema Abordado

Cuantificar el impacto de las condiciones observacionales e instrumentales tipo Euclid (transmisión de filtros VIS IE y NISP YE, PSF, muestreo de píxel, ruido y composición RGB) sobre la detectabilidad de barras galácticas a z=0.5 usando Zoobot frente a diagnósticos físicos clásicos (amplitud de Fourier A2 y ajuste de elipses).

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Simulación cosmológica IllustrisTNG50 (z=0.5, 141 galaxias intrínsecamente barradas de Rosas-Guevara et al. 2022, masa estelar 10^10–10^11.2 M_sol; caso de estudio detallado subhalo ID184179 con barra de 2.1 kpc) procesada con transferencia radiativa SKIRT+THEMIS hacia múltiples dominios sintéticos tipo Euclid: mapa de masa ideal, VIS IE monocromático, NISP YE monocromático, media pixel-a-pixel(IE, YE) y compuesto RGB VIS-NISP.
- **Taxonomía / Variables:** Presencia/ausencia de barra galáctica (rasgo clave de la bifurcación SA vs SB en la secuencia de Hubble–de Vaucouleurs): probabilidad de barra en Zoobot P_bar = p_bar,strong + p_bar,weak >= 0.5 frente a Fourier A2,max >= 0.2 y criterio isofotal (pico de elipticidad y meseta de PA). Variables estructurales: longitud de barra (kpc) y fuerza de barra (A2).
- **Modelo / Metodología:** Aplicación directa (sin reentrenamiento en TNG50) del modelo Zoobot análogo al empleado en la entrega Euclid Q1 (Euclid Collaboration et al. 2025a) sobre mocks con convolución de PSF, remuestreo angular y ruido sintético realistas por banda, contrastando sus recuperaciones contra Fourier A2 y ajuste de elipses sobre las mismas 141 imágenes VIS IE y sobre las cuatro variantes de filtro/RGB del caso de estudio.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En el caso de estudio ID184179 (barra típica de 2.1 kpc a z=0.5, Figs. 2 y 4, Secc. 3.1 y 4.1, pp. 4, 6 y 8): Zoobot detecta la barra únicamente en el filtro de mayor resolución VIS IE monocromático, pero falla (clasifica como 'unbarred') en NISP YE, en la media(IE, YE) y en el compuesto RGB VIS-NISP debido al suavizado de PSF y escala de píxel introducido por YE. En la muestra completa de 141 galaxias barradas a z=0.5 en VIS IE (Tabla 1, p. 9): Zoobot recupera solo 31/141 (~22.0%), frente a 80/141 (~56.7%) de Fourier A2 y 67/141 (~47.5%) de ajuste de elipses (107/141 en combinación prioritaria).

## 5. Limitaciones y Brechas Identificadas

Se concentra en un solo rasgo morfológico (barras) a un único corrimiento al rojo (z=0.5) sobre mocks simulados TNG50 proyectados de frente (face-on) y no ejecuta el fine-tuning de Zoobot sobre mocks Euclid (propuesto como trabajo futuro; Secc. 5, p. 12).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Evalúa directamente el desempeño del modelo preentrenado Zoobot (versión Euclid Q1) en detección de barras galácticas (bifurcación SA/SB de Hubble) sobre mocks radiativos realistas tipo Euclid (bandas VIS IE, NISP YE y RGB compuesto) de TNG50, cuantificando una recuperación de apenas 31/141 barras (~22%) y exponiendo su sensibilidad a PSF, muestreo, banda y dominio de entrenamiento Galaxy Zoo.
- **Citas / datos clave verificados (con sección/página):** 1) En mocks realistas Euclid VIS IE (z=0.5), Zoobot recupera apenas 31/141 galaxias barradas frente a 80/141 con Fourier A2 y 67/141 con ajuste de elipses, debido a que el dominio de entrenamiento basado en Galaxy Zoo, los umbrales y los parámetros instrumentales (banda, PSF y muestreo) priorizan precisión sobre completitud y omiten barras cortas o de bajo contraste (Tabla 1 y Secc. 4.3, pp. 9–10). 2) Incluso en imágenes RGB compuestas VIS+NISP, el suavizado introducido por la banda YE de menor resolución suprime la detección de barras por parte de Zoobot, demostrando la alta sensibilidad del modelo al preprocesamiento y combinación de bandas (Secc. 3.1 y 4.1, pp. 6 y 8).
