# Ficha Bibliográfica: `cavanagh2023cosmos`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-009` / `REC-0079`
- **Clave BibTeX:** `cavanagh2023cosmos`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Mitchell K Cavanagh; Kenji Bekki; Brent A Groves
- **Año:** 2023
- **Título:** The redshift evolution of the S0 fraction for z < 1 in COSMOS
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stad476
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `hybrid`
- **Archivo PDF en Gold:** [`2023_Cavanagh_COSMOS_SDSS_HubbleS0.pdf`](../pdfs/articulos/2023_Cavanagh_COSMOS_SDSS_HubbleS0.pdf) (`18` págs., `4391` KB)
- **SHA-256:** `0bfbdddac576514dfaeb7dfd050d4fd7be8510638699e7302eb485a19b6ad905`
- **Referencia APA 7.ª edición:**
  > Cavanagh, M. K., Bekki, K. y Groves, B. A. (2023). The redshift evolution of the S0 fraction for z < 1 in COSMOS. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stad476

## 2. Propósito y Problema Abordado

Adaptar mediante transfer learning y aumento de datos con ruido artificial modelos CNN entrenados en morfologías Hubble T-Type de SDSS para clasificar 85 378 galaxias HST-ACS de COSMOS (z<1) en E, S0, Sp e IrrM, y analizar la evolución de la fracción de lenticulares S0.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Dominio fuente: 14 034 imágenes SDSS DR7 en banda g (escala física fija 50x50 kpc, redimensionadas a 100x100 px) del catálogo visual experto Nair & Abraham (2010, NA10, g<16, 0.01<z<0.1). Dominio destino: 85 378 imágenes espaciales HST-ACS en banda F814W (i) del relevamiento COSMOS (z<1, 94% de la submuestra objetivo, recortes de 50x50 kpc redimensionados a 100x100 px y normalizados linealmente a [0,1]).
- **Taxonomía / Variables:** Tipos morfológicos numéricos Hubble T-Type de NA10 agrupados en dos esquemas: modelo de 3 clases (E, S0, Sp) y modelo de 4 clases (E, S0, Sp, IrrM). Métricas: matrices de confusión por clase (recall/exactitud por clase), distribuciones de confianza predictiva (P_M) y concordancia entre modelos de 3 y 4 clases.
- **Modelo / Metodología:** CNN de 5 bloques Conv2D+BatchNorm+ReLU+MaxPool (1.28 millones de parámetros entrenables, hiperparámetros optimizados con Optuna, split 80:20 en NA10), seguida de transfer learning con aumento de ruido artificial gaussiano calibrado para imitar el perfil SNR de COSMOS y agregación en ensambles de 5 modelos independientes (Fig. 2–4, pp. 3–5).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En el conjunto de prueba NA10 (Fig. 4 y Secc. 2.2, pp. 4–5): el modelo base de 4 clases obtiene exactitudes por clase de E 82%, S0 63%, Sp 91% e IrrM 32% (en 3 clases: E 83%, S0 60%, Sp 93%); al incorporar aumento de ruido para transferir a COSMOS, la exactitud de S0 sube de 60% a 73% (3 clases) y de 63% a 75% (4 clases), pero la de espirales cae notablemente de 91% a 68% porque hasta el 30% de espirales verdaderas pasan a clasificarse como S0 al borrarse los brazos espirales por el ruido (mientras solo 5% de S0 se confunden con espirales) y las elípticas bajan de 82% a 77%. En COSMOS (85 378 galaxias, Secc. 3.1 y 4, pp. 5 y 13): los modelos de 3 y 4 clases coinciden en >96% de los casos no irregulares, pero la confianza predictiva cae sistemáticamente respecto a SDSS (especialmente en elípticas con P_E<0.65).

## 5. Limitaciones y Brechas Identificadas

La adaptación atiende exclusivamente la diferencia de ruido entre SDSS y HST-ACS sin corregir explícitamente diferencias de PSF ni corrimiento de banda espectral en reposo (banda g en SDSS vs F814W en COSMOS hasta z=1; Secc. 4, p. 14), y no cuenta con verdad terreno etiquetada de COSMOS para validar exactitud real en destino.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Transfiere ensambles de CNN entrenados en SDSS DR7 con etiquetas numéricas de Hubble T-Type (Nair & Abraham 2010) hacia 85 378 galaxias espaciales de HST-ACS COSMOS en 4 clases de Hubble (E, S0, Sp, IrrM), cuantificando explícitamente cómo el ruido inter-dominio degrada la clasificación de espirales y las confunde con lenticulares S0.
- **Citas / datos clave verificados (con sección/página):** 1) El ruido observacional actúa como un proceso destructivo que corrompe los brazos espirales y provoca que hasta un 30% de espirales reales sean mal clasificadas como lenticulares S0 en modelos adaptados por ruido, alterando la frontera física entre clases vecinas de Hubble (Fig. 4 y Secc. 2.2, pp. 4–5). 2) Aunque el ruido domina la degradación de la primera capa convolucional, la transferencia SDSS->COSMOS conlleva una caída generalizada de confianza predictiva (ej. P_E<0.65 en elípticas de COSMOS; Secc. 4, pp. 13–14).
