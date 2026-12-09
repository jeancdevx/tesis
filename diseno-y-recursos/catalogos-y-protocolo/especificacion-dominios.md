# Especificación de Dominios Observacionales y Protocolo de Evaluación

Documento técnico de referencia para mantener consistencia absoluta a lo largo del Capítulo II (*Planteamiento del estudio*, *Marco teórico*, *Hipótesis y variables*, *Marco metodológico* y *Matriz de consistencia*).

## 1. Tres Dominios Observacionales Graduados (Catálogos Públicos)

| Dominio | Relevamiento / Telescopio | Profundidad aproximada | Resolución (*seeing* / PSF) | Escala de píxel | Rol en el estudio | Respaldo en Corpus Gold |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Dominio 1 (Fuente / Referencia)** | **SDSS** (*Sloan Digital Sky Survey*, telescopio Sloan 2.5 m, terrestre óptico somero) | `r ~ 22.2 mag` | `~1.3"–1.4"` | `0.396"/px` | Dominio de referencia para calibrar la sonda lineal de Zoobot y establecer el desempeño base *in-domain*. | Nair y Abraham (2010); Baillard et al. (2011); Willett et al. (2013); Domínguez Sánchez et al. (2018, 2022) |
| **Dominio 2 (Destino terrestre profundo)** | **DESI Legacy Imaging Surveys / DECaLS** (Blanco 4 m / Mayall 4 m / Bok 2.3 m, terrestre óptico profundo) | `r ~ 23.4–23.9 mag` (~1.5–2 mag más profundo que SDSS; ~27.2 mag arcsec⁻² a 5σ en mosaicos) | `~1.1"–1.2"` | `0.262"/px` | Dominio terrestre profundo con **objetos pareados** (mismas galaxias físicas que SDSS vía cruce RA/Dec) y cercanía al preentrenamiento GZ DECaLS/DESI de Zoobot. | Walmsley, Lintott, et al. (2022); Walmsley, Géron, et al. (2023); Holwerda et al. (2024); Vázquez-Mata et al. (2025); Ye et al. (2025); Marchuk et al. (2026) |
| **Dominio 3 (Destino alta resolución / gran apertura)** | **HSC-SSP** (*Hyper Suprime-Cam Subaru Strategic Program*, telescopio Subaru 8.2 m, terrestre ultraprofundo de alta resolución) | `i ~ 26.0 mag` (Wide) | `~0.6"` | `0.168"/px` | Dominio de alta resolución angular y elevada profundidad con solapamiento ecuatorial respecto a SDSS/DESI, permitiendo evaluar cambio de dominio severo bajo verdad terreno homogénea. | Ghosh et al. (2023); Margalef-Bentabol et al. (2024); Pearson et al. (2026); Popp et al. (2026) |

## 2. Verdad Terreno (*Ground Truth*) en Taxonomía Hubble–de Vaucouleurs / T-Type

- **Catálogos expertos de etiquetas visuales (acceso público):**
  - **Nair y Abraham (2010):** `14 034` galaxias en SDSS DR4 clasificadas en escala numérica T-Type (`−5` a `+10`).
  - **EFIGI** (Baillard et al., 2011): `4 458` galaxias cercanas con 18 etapas RC3 de Hubble–de Vaucouleurs.
  - **MaNGA Visual Morphology (MVM-VAC)** (Vázquez-Mata et al., 2025) y **MDLM-VAC-DR17** (Domínguez Sánchez et al., 2022): `10 059` / `10 127` galaxias con 13 tipos detallados de Hubble y escala T-Type, inspeccionadas combinando SDSS y DESI Legacy Surveys.
- **Armonización de etiquetas en doble granularidad:**
  1. **Nivel macro (4 clases canónicas de Hubble):** Elípticas (`E`: `T ≤ −4`), Lenticulares (`S0`: `−3 ≤ T ≤ 0`), Espirales (`Sp`: `1 ≤ T ≤ 9`) e Irregulares (`Irr`: `T ≥ 10`), alineado con Cavanagh et al. (2021, 2023) y Huertas-Company et al. (2011, 2024).
  2. **Nivel detallado (escala Hubble–de Vaucouleurs / T-Type):** Agrupación fina en 6 subtipos (`E`, `S0`, `Sa–Sab`, `Sb–Sbc`, `Sc–Scd`, `Sd–Sm–Irr`) más evaluación ordinal/continua en unidades numéricas T-Type (`MAE` y `RMSE`), tomando como referencia el piso de dispersión humana reportado por Nair y Abraham (2010) (`<0.5` unidades intra-experto y `~1.2` inter-catálogo).

## 3. Modelo de Pesos Abiertos y Esquema de Evaluación Dual Descriptiva

- **Modelo evaluado:** Pesos abiertos preentrenados de **Zoobot** (`Walmsley, Allen, et al., 2023; Walmsley, Scaife, et al., 2022`; *Zoobot 2.0 / GZ-Evo*, `Euclid Collaboration, Walmsley, et al., 2026`; `Cai y Chen, 2026`), manteniendo congelado el codificador visual (*backbone* preentrenado que genera representaciones morfológicas de 512 dimensiones) y acoplando una sonda lineal ligera (*linear probe*) hacia las clases Hubble–de Vaucouleurs / T-Type.
- **Escenarios descriptivos comparados (sin manipulación causal):**
  1. **Base *in-domain* en SDSS:** Sonda lineal calibrada y evaluada sobre partición de prueba independiente en SDSS.
  2. **Inferencia *cross-domain* (sin reentrenamiento):** La misma sonda lineal calibrada en SDSS inferida directamente sobre recortes de DESI Legacy Imaging Surveys y HSC-SSP.
  3. **Línea base *in-domain* en dominios destino:** Sonda lineal calibrada y evaluada internamente en DESI Legacy Imaging Surveys y en HSC-SSP, únicamente como referencia descriptiva para cuantificar la **brecha de dominio** (`Δ = desempeño in-domain − desempeño cross-domain`).

## 4. Métricas de Desempeño (Variable Medida)

- **Desempeño discriminativo global y por clase:** Exactitud (*Accuracy*), Macro-F1, Precisión (*Precision*), Exhaustividad (*Recall*), matrices de confusión normalizadas y error en escala T-Type (`MAE`, `RMSE`).
- **Calibración probabilística:** Error Esperado de Calibración (*Expected Calibration Error*, ECE) y puntaje de Brier (*Brier score*), alineado con Ghosh et al. (2023), Pandya et al. (2025) y Berman et al. (2026).
