# Ficha Bibliográfica: `ye2025decals`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-005` / `REC-0005`
- **Clave BibTeX:** `ye2025decals`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Ye, Renhao; Shen, Shiyin; de Souza, Rafael S.; Xu, Quanfeng; Chen, Mi; Chen, Zhu; Ishida, Emille E. O.; Krone-Martins, Alberto; Durgesh, Rupesh
- **Año:** 2025
- **Título:** From Galaxy Zoo DECaLS to BASS/MzLS: detailed galaxy morphology classification with unsupervised domain adaption
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/staf025
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2025_Ye_DECaLS_BMz_UDA.pdf`](../pdfs/articulos/2025_Ye_DECaLS_BMz_UDA.pdf) (`11` págs., `8285` KB)
- **SHA-256:** `011aa120d3f36756682a3a4e0011dfdb846761d923055267f911fa2026d968c2`
- **Referencia APA 7.ª edición:**
  > Ye, R., Shen, S., de Souza, R. S., Xu, Q., Chen, M., Chen, Z., Ishida, E. E. O., Krone-Martins, A. y Durgesh, R. (2025). From Galaxy Zoo DECaLS to BASS/MzLS: detailed galaxy morphology classification with unsupervised domain adaption. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/staf025

## 2. Propósito y Problema Abordado

Cuantificar la degradación por cambio de dominio al aplicar un clasificador morfológico entrenado en DECaLS (GZD-5) directamente sobre imágenes de BASS/MzLS (BMz), mitigar dicho sesgo mediante adaptación de dominio no supervisada (UDA) sin etiquetas destino y publicar un catálogo morfológico detallado de 248 088 galaxias BMz.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Dominio fuente: DESI-LIS DR9 DECaLS (Blanco 4m/DECam, bandas g,r,z, 0.262"/px, 249 581 galaxias con >3 votos de GZD-5). Dominio destino: DESI-LIS BMz compuesto por BASS (Bok 2.3m/90Prime, bandas g,r, 0.454"/px remuestreadas a 0.262"/px) y MzLS (Mayall 4m/MOSAIC-3, banda z, 0.262"/px), con 248 088 galaxias no etiquetadas (z<0.15, mr<17.77, R_Pet>3"). Prueba independiente: 3 618 galaxias BMz en la zona de solapamiento excluidas del entrenamiento (835 con >30 votos) y 227 262 galaxias BMz comparadas contra Zoobot (Walmsley et al. 2023).
- **Taxonomía / Variables:** Árbol de decisión de Galaxy Zoo DECaLS-5 (GZD-5): 10 preguntas morfológicas y 34 respuestas/rasgos (Smooth or featured, Disc edge on, Has spiral arms, Bar, Bulge size, How rounded, Edge on bulge, Spiral winding, Spiral arm count, Merging) modelados mediante parámetros de distribución de Dirichlet (probabilidad esperada y varianza). Métricas: Accuracy, Precision, Recall y F1 por pregunta.
- **Modelo / Metodología:** Entrenamiento en dos etapas sobre recortes FITS crudos 256x256 (bandas g,r,z sin estiramiento) con EfficientNet-v2-s y pérdida Multinomial-Dirichlet + MC Dropout (100 pasadas): (1) modelo fuente entrenado en DECaLS (split 80:20); (2) UDA modificada de Wang et al. (2023) congelando el clasificador Ws y ajustando el extractor ft sobre 248 088 imágenes BMz no etiquetadas mediante pseudo-etiquetas por K-means esférico en el espacio latente con umbral conservador (0.9 - epoch*0.02) y temperatura tau=0.05.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En validación fuente DECaLS (Tabla 2, p. 4): Smooth or featured Acc 0.948 (F1 0.945), Disc edge on 0.988, Has spiral arms 0.910, Bar 0.821, Bulge size 0.774, Spiral winding 0.791, Spiral arm count 0.749. Al aplicar directamente el modelo fuente a las imágenes BMz de prueba (Tabla 3a, p. 5): Smooth or featured cae ~11 pp a 0.834 (F1 0.828), Disc edge on a 0.867 (F1 0.924), Bar a 0.759 (F1 0.798), Bulge size a 0.744, Spiral winding a 0.755. Tras UDA (Tabla 3b, p. 5): Smooth or featured sube a 0.875 (F1 0.872), Disc edge on a 0.926 (F1 0.957), Has spiral arms a 0.933 (F1 0.952), Bar a 0.834 (F1 0.849), Bulge size a 0.798 (F1 0.805), Spiral winding a 0.795. Frente a las predicciones de Zoobot GZD-8 en 227 262 galaxias BMz (Tabla 4, p. 5): concordancia Acc 0.966 en Smooth or featured, 0.910 en Disc edge on, 0.908 en Has spiral arms y 0.872 en Bar.

## 5. Limitaciones y Brechas Identificadas

La UDA depende críticamente del supuesto de que ambos dominios comparten la misma distribución física subyacente (galaxias brillantes de bajo z<0.15, mr<17.77; Secc. 6, p. 8), por lo que no se generaliza directamente a dominios más débiles o de mayor z. En BMz persiste mayor concentración en el centro del símplex de probabilidad para barras debido a la menor resolución intrínseca de BASS (Secc. 4, p. 6), y la UDA redujo levemente la exactitud en How rounded (0.905->0.877).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Demuestra empíricamente el domain shift real entre sub-relevamientos ópticos (DECaLS vs BASS/MzLS en DESI-LIS) causado por diferencias de escala de píxel, filtro y ruido, cuantificando caídas de hasta ~11% en exactitud al transferir directamente y su recuperación mediante UDA sin etiquetas ni galaxias comunes, con validación directa frente a las predicciones de Zoobot (Walmsley et al. 2023).
- **Citas / datos clave verificados (con sección/página):** 1) Diferencias instrumentales sutiles dentro de un mismo programa (escala de píxel 0.454" vs 0.262" y eficiencia de filtro g entre BASS y DECaLS) producen caídas directas de ~11% en Smooth/Featured y ~7% en Bar al transferir sin adaptación (Secc. 2 y 4.2, Tablas 1 y 3, pp. 2 y 5). 2) El enfoque complementa directamente a la serie Zoobot al abordar el cambio de dominio mediante una estrategia libre de etiquetas que alcanza alta consistencia (Acc 0.872–0.979) con Zoobot ajustado en GZD-8 (Tabla 4 y Secc. 6, pp. 5 y 8).
