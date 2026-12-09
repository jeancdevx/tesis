# Ficha Bibliográfica: `huertascompany2025cosmosweb`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-038` / `REC-0024`
- **Clave BibTeX:** `huertascompany2025cosmosweb`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Marc Huertas-Company; Marko Shuntov; Yaxue Dong; Mike Walmsley; Olivier Ilbert; Henry Joy McCracken; Hollis B. Akins; N. Allen; Caitlin M. Casey; Luca Costantin; Emanuele Daddi; Avishai Dekel; Maximilien Franco; Izzy L. Garland; Tobias Géron; G. Gozaliasl; Michaela Hirschmann; Jeyhan S. Kartaltepe; Anton M. Koekemoer; Chris J. Lintott; Daizhong Liu; Ray A. Lucas; Karen L. Masters; Fabio Pacucci; Louise Paquereau; Pablo G. Pérez‐González; Jason D. Rhodes; Brant E. Robertson; Brooke D. Simmons; Rebecca J. Smethurst; Sune Toft; Lilan Yang
- **Año:** 2025
- **Título:** COSMOS-Web: The emergence of the Hubble sequence
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/202553782
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2025_HuertasCompany_COSMOSWeb_Hubble.pdf`](../pdfs/articulos/2025_HuertasCompany_COSMOSWeb_Hubble.pdf) (`33` págs., `7160` KB)
- **SHA-256:** `cee13b37630e51fe0e03ee032340b01252e5a91cba9c1455a5fa526963485fe2`
- **Referencia APA 7.ª edición:**
  > Huertas-Company, M., Shuntov, M., Dong, Y., Walmsley, M., Ilbert, O., McCracken, H. J., Akins, H. B., Allen, N., Casey, C. M., Costantin, L., Daddi, E., Dekel, A., Franco, M., Garland, I. L., Géron, T., Gozaliasl, G., Hirschmann, M., Kartaltepe, J. S., Koekemoer, A. M., ... Yang, L. (2025). COSMOS-Web: The emergence of the Hubble sequence. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/202553782

## 2. Propósito y Problema Abordado

Cuantificar la abundancia y evolución de tipos morfológicos de la secuencia de Hubble (esferoides, discos, bulbos, peculiares y barras estelares) hasta z ~ 7 sobre ~400 000 galaxias del relevamiento JWST COSMOS-Web mediante aprendizaje profundo y Zoobot.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** JWST/NIRCam COSMOS-Web (filtros F150W, F277W, F444W hasta F150W = 27 sobre 0.54 deg²; ~400 000 galaxias en 0.2 <= z <= 7, un aumento de dos órdenes de magnitud sobre estudios previos de JWST; Abstract p. 1, Secc. 7 p. 11).
- **Taxonomía / Variables:** Cuatro clases morfológicas globales vinculadas a la secuencia de Hubble (esferoides, dominadas por disco, dominadas por bulbo y peculiares/perturbadas) más probabilidad de barra estelar resuelta y funciones de masa estelar (SMF) por tipo morfológico.
- **Modelo / Metodología:** Ensamble de 10 modelos profundos independientes por cada filtro (F150W, F277W, F444W) para estimar incertidumbres en la clasificación morfológica global (p. 3), complementado con un modelo fundacional Zoobot (EfficientNetB0 preentrenado en campañas Galaxy Zoo, Walmsley et al. 2023) ajustado por fine-tuning para detectar barras estelares (Secc. 2, p. 3).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

A z > 4.5, las galaxias masivas (log M*/M_sun > 10) están dominadas por morfologías perturbadas (~70%) y objetos muy compactos (~30%, R_e < 500 pc); las galaxias con morfología clásica de Hubble (bulbos y discos) emergen rápidamente por debajo de z ~ 4 y dominan la diversidad masiva ya a z ~ 3, mientras que los discos estelares rotantes (trazados por barras mediante Zoobot) superan el 50% en épocas tempranas (Abstract p. 1, Secc. 7 p. 11).

## 5. Limitaciones y Brechas Identificadas

Las clases globales agrupan la secuencia de Hubble en 4 categorías amplias sin resolución de T-Type fino, y Zoobot se emplea específicamente tras fine-tuning para la detección de barras en JWST sin medir transferencia cero-disparo inter-catálogo de clases Hubble.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Texto completo verificado: construye el catálogo morfológico de ~400 000 galaxias en JWST COSMOS-Web (z ~ 0.2 a 7) analizando el surgimiento de la secuencia de Hubble y empleando explícitamente una versión ajustada del modelo fundacional Zoobot (EfficientNetB0) para barras estelares, documentando el dominio NIR de alto corrimiento al rojo.
- **Citas / datos clave verificados (con sección/página):** La Secc. 2 (p. 3) ilustra la adopción de Zoobot (EfficientNetB0) como modelo fundacional transferible al dominio espacial infrarrojo JWST, mientras que la Secc. 7 (p. 11) delimita físicamente el rango cósmico (z < 3–4) en el cual la taxonomía clásica de Hubble resulta plenamente representativa.
