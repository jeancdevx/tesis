# Ficha Bibliográfica: `sampaio2026galmex`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-037` / `REC-0174`
- **Clave BibTeX:** `sampaio2026galmex`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Sampaio, VM; Jaffé, Y; Lima-Dias, C; Astudillo, SV; Martínez-Marín, M; Méndez-Hernández, H; Herrera-Camus, R; Monachesi, A
- **Año:** 2026
- **Título:** Morphologies for DECaLS galaxies through a combination of nonparametric indices and machine learning methods A comprehensive catalog using the Galaxy Morphology Extractor (galmex) code
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/202558260
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold`
- **Archivo PDF en Gold:** [`2026_Sampaio_DECaLS_Galmex.pdf`](../pdfs/articulos/2026_Sampaio_DECaLS_Galmex.pdf) (`20` págs., `8219` KB)
- **SHA-256:** `78be7379c40a9602356167a73e967194da7f54cc7986c40114e602d8338c8f51`
- **Referencia APA 7.ª edición:**
  > Sampaio, V., Jaffé, Y., Lima-Dias, C., Astudillo, S., Martínez-Marín, M., Méndez-Hernández, H., Herrera-Camus, R. y Monachesi, A. (2026). Morphologies for DECaLS galaxies through a combination of nonparametric indices and machine learning methods A comprehensive catalog using the Galaxy Morphology Extractor (galmex) code. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/202558260

## 2. Propósito y Problema Abordado

Construir y liberar el primer catálogo homogéneo de índices morfológicos no paramétricos (CA[AS]S+MEGG) para galaxias de DECaLS DR10 mediante el paquete abierto galmex, evaluar su poder discriminante frente a T-Type por CNN y Galaxy Zoo DECaLS, y entrenar un clasificador probabilístico LightGBM.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** DESI Legacy Survey / DECaLS DR10 (galaxias con radio efectivo > 2 arcsec y m_r < 18.5; >1 millón de galaxias con índices completos y ~1.7 millones de clasificaciones probabilísticas a z <= 0.15), calibrado con muestras de control de Galaxy Zoo 1 y contrastado con T-Types de Domínguez Sánchez et al. (2018) y Galaxy Zoo DECaLS (Secc. 4.2 y 6, p. 4, 11).
- **Taxonomía / Variables:** Índices no paramétricos CAS (concentración C, asimetría A, suavidad S) y MEGG (M20, entropía H, Gini, segundo momento de gradiente G2), probabilidad calibrada espiral/elíptica P(Sp) y contraste continuo frente al índice T-Type y fracciones de voto de GZ DECaLS.
- **Modelo / Metodología:** Paquete modular en Python galmex para preprocesamiento, segmentación y cálculo de índices calibrado en simulaciones realistas DECam, seguido de clasificación con LightGBM (partición 60% pool / 15% calibración / 25% prueba, SMOTE solo en entrenamiento para desbalance de clases, Secc. 5.1–5.2, p. 10).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En el conjunto de prueba (Fig. 8, p. 9), LightGBM sobre índices no paramétricos alcanza ROC-AUC = 0.996 ± 0.001, Average Precision = 0.999 ± 0.000, Brier score = 0.022 [0.021, 0.024], y tasas de acierto en matriz de confusión de 98.6% ± 0.1% en espirales (16 415/16 643) y 87.5% ± 0.6% en elípticas (2 301/2 631); por magnitud banda r, AUC desciende gradualmente de 0.994 ± 0.003 (14–15 mag) a 0.977 ± 0.016 (17–18 mag) (Fig. 9b, p. 9). Entropía, concentración y Gini dominan la discriminación y trazan un gradiente continuo con T-Type.

## 5. Limitaciones y Brechas Identificadas

La clasificación ML se restringe a la dicotomía espiral/elíptica a bajo corrimiento al rojo (z <= 0.15) y excluye sistemas perturbados/fusiones (dejados a un trabajo futuro, p. 2); además muestra degradación de AUC en galaxias más débiles (r = 17–18 mag) y no evalúa transferencia entre telescopios.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: publica un catálogo homogéneo de >1 millón de galaxias DECaLS DR10 (y ~1.7M clasificaciones probabilísticas) mediante galmex (índices CAS + MEGG + LightGBM calibrado) y contrasta explícitamente su desempeño con T-Type por CNN (DS18) y etiquetas de Galaxy Zoo DECaLS, aportando métricas calibradas (AUC, AP, Brier) y evidencia de qué rasgos físicos separan la secuencia T-Type en DECaLS.
- **Citas / datos clave verificados (con sección/página):** La Fig. 8 y Fig. 9 (p. 9) demuestran simultáneamente la alta calibración probabilística (Brier = 0.022) y la sensibilidad dependiente de magnitud aparente (AUC cae de 0.994 a 0.977 entre r=14–15 y r=17–18) en el dominio DECaLS, reforzando la necesidad de evaluar desempeño estratificado por brillo y calidad observacional.
