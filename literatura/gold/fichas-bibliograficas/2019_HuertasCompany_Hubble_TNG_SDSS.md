# Ficha Bibliográfica: `huertascompany2019hubble`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-013` / `REC-0355`
- **Clave BibTeX:** `huertascompany2019hubble`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Huertas-Company, M; Rodriguez-Gomez, V; Nelson, D; Pillepich, A; Bottrell, C; Bernardi, M; Domínguez-Sánchez, H; Genel, S; Palunor, R; Snyder, GF; Vogelsberger, M
- **Año:** 2019
- **Título:** The Hubble Sequence at z ∼ 0 in the IllustrisTNG simulation with deep learning
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stz2191
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze`
- **Archivo PDF en Gold:** [`2019_HuertasCompany_Hubble_TNG_SDSS.pdf`](../pdfs/articulos/2019_HuertasCompany_Hubble_TNG_SDSS.pdf) (`19` págs., `11435` KB)
- **SHA-256:** `4370c4ca8e88344980e8350cb960e5d59c3de212acb22d325079e363cd3ae7eb`
- **Referencia APA 7.ª edición:**
  > Huertas-Company, M., Rodriguez-Gomez, V., Nelson, D., Pillepich, A., Bottrell, C., Bernardi, M., Domínguez-Sánchez, H., Genel, S., Palunor, R., Snyder, G. y Vogelsberger, M. (2019). The Hubble Sequence at z ∼ 0 in the IllustrisTNG simulation with deep learning. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stz2191

## 2. Propósito y Problema Abordado

Transferir CNN entrenadas en clasificaciones visuales expertas de la secuencia de Hubble (SDSS NA10) hacia galaxias simuladas de IllustrisTNG y un catálogo SDSS más amplio (M15), diagnosticando la confiabilidad entre dominios mediante incertidumbre bayesiana (MC Dropout) y comparación de representaciones t-SNE.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Dominio fuente: ~14 000 galaxias SDSS DR7 banda r en FITS (recortes 128x128 px, ~50x50 kpc a z=0.05) con T-Types visuales de Nair & Abraham (2010, N10). Dominio destino observacional ampliado: 328 709 galaxias SDSS DR7 (z<0.1, 14<mr<17.77) de Meert et al. (2015, M15). Dominio destino simulado: 12 468 galaxias de IllustrisTNG (snapshot z=0.0485, log M*>9.5) procesadas con transferencia radiativa SKIRT, PSF SDSS (promedio ~1 000 estrellas) y ruido real de SDSS DR7.
- **Taxonomía / Variables:** Secuencia de Hubble en 4 clases definidas mediante cortes exactos de T-Type de N10 (rango -5 a 10; Secc. 4, p. 4): Model-1 Early (T<=0) vs Late (T>=1); Model-2 Ellipticals (T<=-3) vs S0/a (-3<T<1); Model-3 Sab/Sb (1<=T<4) vs Scd/Irr (T>=4). Métricas: curvas ROC, Precision-Recall (pureza y completitud), fracción de outliers de incertidumbre (>3 sigma en MC Dropout) y solapamiento t-SNE.
- **Modelo / Metodología:** Tres CNN binarias jerárquicas (arquitectura de Domínguez Sánchez et al. 2018 sobre FITS banda r con sustracción de fondo y normalización lineal [0,1]); cuantificación bayesiana aproximada de incertidumbre mediante Monte Carlo Dropout (500 pasadas estocásticas por galaxia descartando 30%–50% de neuronas en todas las capas, incluidas convolucionales) y proyección t-SNE del vector de características de la última capa convolucional (~100 000 dimensiones, 500 galaxias por dominio).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En el conjunto de prueba SDSS N10 (Fig. 1 y Secc. 4, pp. 4–5): Model-1 (Early vs Late) alcanza ~90% de pureza y completitud; Model-2 (E vs S0/a) y Model-3 (Sab vs Scd) superan el 80% en pureza y completitud alrededor de umbral 0.5. En el diagnóstico de incertidumbre inter-dominio con MC Dropout (Fig. 6 y Secc. 5.1, pp. 5 y 10): la fracción de outliers (>3 sigma respecto a la distribución de prueba N10) es ~4% en IllustrisTNG pero asciende sorprendentemente a ~12% en el catálogo observacional M15 (debido a objetos más débiles y compañeros brillantes ausentes en la muestra limpia y brillante N10), lo que también se refleja en el ligero desplazamiento del cúmulo M15 en t-SNE (Fig. 8, p. 11).

## 5. Limitaciones y Brechas Identificadas

Las imágenes simuladas de TNG excluyen galaxias vecinas/compañeras y usan una sola banda (r) con arquitectura CNN clásica de 2018, sin comparar contra modelos preentrenados modernos ni evaluar adaptación de dominio para corregir el sesgo de selección brillante->débil observado en M15 (Secc. 5 y 8, pp. 10 y 18).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 2.1 Marco histórico; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Entrena clasificadores CNN jerárquicos basados explícitamente en la secuencia de Hubble T-Type (Nair & Abraham 2010: E, S0/a, Sab, Scd) sobre SDSS FITS y diagnostica el cambio de dominio al inferir en un catálogo SDSS más profundo/amplio (M15) y en mocks IllustrisTNG mediante incertidumbre epistémica por MC Dropout (500 pasadas) y proyección t-SNE del espacio latente.
- **Citas / datos clave verificados (con sección/página):** 1) El sesgo de selección entre catálogos del mismo telescopio (muestra brillante y limpia N10 frente al catálogo más amplio y débil M15 con compañeros brillantes) eleva los outliers de incertidumbre epistémica por MC Dropout al ~12% (triple que el ~4% observado en mocks TNG) y desplaza su representación en el espacio latente t-SNE (Secc. 5.1–5.2, Figs. 6 y 8, pp. 5, 10–11). 2) Justifica metodológicamente el uso de catálogos con T-Type experto (Nair & Abraham 2010) frente a árboles de Galaxy Zoo para reproducir la secuencia de Hubble estándar (E, S0/a, Sab, Scd; Secc. 4, pp. 3–4).
