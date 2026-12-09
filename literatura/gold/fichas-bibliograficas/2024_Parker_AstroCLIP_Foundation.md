# Ficha Bibliográfica: `parker2024astroclip`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-027` / `REC-0019`
- **Clave BibTeX:** `parker2024astroclip`
- **Cohorte:** `ambos`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Liam Parker; François Lanusse; Siavash Golkar; Leopoldo Sarra; Miles Cranmer; Alberto Bietti; Michael Eickenberg; Geraud P. Krawezik; Michael McCabe; Rudy Morel; Ruben Ohana; M. Pettee; Bruno Régaldo-Saint Blancard; Kyunghyun Cho; Shirley Ho
- **Año:** 2024
- **Título:** AstroCLIP: a cross-modal foundation model for galaxies
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stae1450
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2024_Parker_AstroCLIP_Foundation.pdf`](../pdfs/articulos/2024_Parker_AstroCLIP_Foundation.pdf) (`21` págs., `16880` KB)
- **SHA-256:** `d8ce5bbf2aee7fcf658b5107c73faf5e08552712c09936117e78b5efc988635d`
- **Referencia APA 7.ª edición:**
  > Parker, L., Lanusse, F., Golkar, S., Sarra, L., Cranmer, M., Bietti, A., Eickenberg, M., Krawezik, G. P., McCabe, M., Morel, R., Ohana, R., Pettee, M., Blancard, B. R. S., Cho, K. y Ho, S. (2024). AstroCLIP: a cross-modal foundation model for galaxies. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stae1450

## 2. Propósito y Problema Abordado

Construir AstroCLIP, un modelo fundacional multimodal auto-supervisado capaz de proyectar imágenes ópticas y espectros de galaxias en un espacio latente compartido físicamente significativo y evaluar sus embeddings sin fine-tuning en tareas downstream incluyendo clasificación morfológica.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Preentrenamiento de imágenes en DESI Legacy Imaging Surveys DR9 (DESI-LS: BASS/MzLS en NGC y DECaLS en SGC, 76 446 849 galaxias con 20 < mag_z < 21, bandas g, r, z a 0.262 arcsec/píxel, recortes 144×144); espectros de DESI Early Data Release (EDR); evaluación morfológica downstream sobre Galaxy Zoo DECaLS (GZD-5, galaxias con >34 votos voluntarios).
- **Taxonomía / Variables:** 10 preguntas morfológicas de Galaxy Zoo DECaLS GZD-5 (smooth, disk-edge-on, spiral-arms, bar, bulge-size, how-rounded, edge-on-bulge, spiral-winding, spiral-arm-count, merging), evaluadas mediante exactitud y F1 ponderados por soporte de clase.
- **Modelo / Metodología:** Codificador de imágenes Vision Transformer preentrenado con DINOv2 y codificador de espectros Transformer preentrenado con modelado enmascarado, alineados mediante pérdida contrastiva CLIP con atención cruzada hacia un espacio latente compartido de 512 dimensiones. Para morfología (Sec. 6.5), se entrena únicamente un MLP de 4 capas (ancho 128) sobre los embeddings congelados sin fine-tuning del backbone, comparado contra DINOv2 sin alinear, Stein et al. (2021b) y Zoobot supervisado (Walmsley et al. 2022b).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Sec. 6.5 (p. 11) y Tabla E1 (p. 18): En clasificación morfológica sobre GZD-5, AstroCLIP alcanza exactitud entre 0.97 (disk-edge-on) y 0.44 (spiral-arm-count) [0.83 smooth, 0.92 spiral-arms, 0.56 bar, 0.79 bulge-size, 0.74 how-rounded, 0.80 merging] y F1 de 0.97 en disk-edge-on, 0.83 smooth, 0.94 spiral-arms, 0.54 bar, 0.41 spiral-arm-count. Alcanza >=90% del desempeño de Zoobot en 6 de 10 preguntas, pero queda claramente por debajo de Zoobot en precisión global y rasgos finos (Zoobot logra 0.94 smooth, 0.99 disk-edge-on, 0.82 bar, 0.93 how-rounded, 0.77 spiral-arm-count en exactitud; F1 0.81 en bar y 0.76 en spiral-arm-count).

## 5. Limitaciones y Brechas Identificadas

Evalúa clasificación morfológica únicamente en un dominio terrestre (DESI-LS / GZD-5) y bajo taxonomía GZ (sin T-Type/Hubble); demuestra que los embeddings SSL congelados aún presentan una brecha notable frente a Zoobot supervisado en estructuras finas como barras (0.56 vs 0.82) y conteo de brazos espirales (0.44 vs 0.77).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Modelo fundacional astronómico multimodal (AstroCLIP) que compara explícitamente sus embeddings auto-supervisados (CLIP, DINOv2, Stein) contra Zoobot en Galaxy Zoo DECaLS GZD-5 (Sec. 6.5 y Tabla E1), aportando un marco comparativo clave para situar a Zoobot frente a modelos fundacionales auto-supervisados.
- **Citas / datos clave verificados (con sección/página):** 1) Sec. 6.5 (p. 11) y Tabla E1 (p. 18): Frente al modelo fundacional auto-supervisado AstroCLIP (sin fine-tuning), Zoobot mantiene ventaja sustancial en morfología detallada sobre GZD-5 (exactitud 0.94 vs 0.83 en smooth, 0.82 vs 0.56 en bar y 0.77 vs 0.44 en spiral-arm-count). 2) Sec. 6.5 (p. 11): Los autores adoptan explícitamente al clasificador bayesiano supervisado Zoobot como cota superior práctica alcanzable dada la incertidumbre intrínseca de las etiquetas voluntarias.
