# Ficha Bibliográfica: `mohale2024byol`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-026` / `REC-0053`
- **Clave BibTeX:** `mohale2024byol`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Koketso Mohale; Michelle Lochner
- **Año:** 2024
- **Título:** Enabling unsupervised discovery in astronomical images through self-supervised representations
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stae926
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold`
- **Archivo PDF en Gold:** [`2024_Mohale_BYOL_Pretraining_DomainTransfer.pdf`](../pdfs/articulos/2024_Mohale_BYOL_Pretraining_DomainTransfer.pdf) (`22` págs., `15289` KB)
- **SHA-256:** `e73d744730645af3197e87b4e4e3fb0cf653b139b39abc88b9542186fd96216e`
- **Referencia APA 7.ª edición:**
  > Mohale, K. y Lochner, M. (2024). Enabling unsupervised discovery in astronomical images through self-supervised representations. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stae926

## 2. Propósito y Problema Abordado

Explorar el aprendizaje auto-supervisado (BYOL) para extraer representaciones morfológicas útiles en clasificación, agrupamiento no supervisado (BGMM) y detección de anomalías (Astronomaly), evaluando explícitamente el efecto de la inicialización de pesos (aleatorios, ImageNet, Galaxy Zoo óptico y Radio Galaxy Zoo) en dominios óptico y radio.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Dos dominios observacionales de distinta longitud de onda: (1) Galaxy Zoo DECaLS DR5 (269,760 imágenes totales; 65,290 con etiquetas de voluntarios v1/v2; subconjunto limpio de evaluación de 13,609 galaxias); (2) MiraBest (1,256 radiogalaxias etiquetadas del VLA en clases FRI y FRII).
- **Taxonomía / Variables:** En óptico (GZ DECaLS): subconjunto de evaluación de 3 clases morfológicas confiables derivadas de fracciones de voto (>0.8, ≥5 votos, merging < 0.2): elípticas redondas (4,231), espirales (4,034) y galaxias de canto/edge-on (5,344), además de 20 clústeres BGMM. En radio (MiraBest): clasificación morfológica Fanaroff-Riley (FRI vs FRII).
- **Modelo / Metodología:** Red ResNet entrenada mediante el algoritmo auto-supervisado no contrastivo BYOL (20 épocas en óptico, espacio latente de 512 dimensiones) con preprocesamiento de recorte por sigma-clipping (4σ) y remoción de artefactos con CNN preentrenada + UMAP; evaluación con KNN (k=5, 50 particiones 75%/25%), reducción PCA (95% varianza) + BGMM (hasta 20 componentes) y aprendizaje activo con Astronomaly.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En GZ DECaLS (Sección 5.2, Fig. 5, p. 7 y Tabla D1, p. 21): BYOL inicializado con ImageNet arranca con +13% de accuracy respecto a pesos aleatorios, alcanza ~95% de accuracy KNN y supera en F1 en las 3 clases (Espirales: 0.9637 ± 0.0008 vs 0.9531 ± 0.0009; Elípticas redondas: 0.9526 ± 0.0007 vs 0.9283 ± 0.0010; Edge-on: 0.9464 ± 0.0008 vs 0.9161 ± 0.0011). En transferencia a MiraBest radio (Sección 8.2–8.3, Figs. 17–18, pp. 16–17 y Tabla D2, p. 21): accuracy de clustering BGMM = 82% (Radio GZ), 79% (ImageNet), 69% (BYOL GZ óptico) y 67% (aleatorio); F1 KNN FRI/FRII = 0.856 ± 0.004 / 0.870 ± 0.004 (Radio GZ), 0.831 ± 0.004 / 0.834 ± 0.005 (ImageNet), 0.775 ± 0.005 / 0.792 ± 0.005 (BYOL GZ óptico) y 0.695 ± 0.006 / 0.722 ± 0.005 (aleatorio).

## 5. Limitaciones y Brechas Identificadas

No emplea la taxonomía fina de Hubble/T-Type ni el modelo supervisado Zoobot (evalúa solo 3 clases gruesas en óptico mediante KNN); el recorte basado en contornos introduce artefactos de borde/pixelación y el clustering sigue siendo sensible a fuentes compañeras/blending y al tamaño aparente del recorte (Sección 5.2, p. 7; Apéndice B, p. 22).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Aporte único y altamente verificado a texto completo (MNRAS 2024): evalúa representaciones auto-supervisadas (BYOL) sobre 269,760 imágenes ópticas de Galaxy Zoo DECaLS y ejecuta un experimento controlado de transferencia de dominio extremo hacia radiogalaxias (MiraBest, FRI/FRII), comparando cuatro inicializaciones (pesos aleatorios, BYOL óptico Galaxy Zoo, ImageNet y BYOL Radio Galaxy Zoo). Aporta un matiz empírico crucial complementario a Rehemtulla/Walmsley (2026): bajo cambio de dominio severo, los pesos de ImageNet (79% clustering; F1 0.831/0.834) superan a los de Galaxy Zoo óptico (69%; F1 0.775/0.792), mientras que el preentrenamiento astronómico in-domain (Radio Galaxy Zoo) alcanza el mejor desempeño (82%; F1 0.856/0.870).
- **Citas / datos clave verificados (con sección/página):** 1) Sección 8.2 (p. 16) y Fig. 18 (p. 17): «fine-tuning an ImageNet-trained network outperforms that of our Galaxy Zoo-trained network» en MiraBest (79% vs 69%), sugiriendo que la escala y diversidad de clases del preentrenamiento pesan críticamente cuando el dominio destino difiere fuertemente del dominio fuente. 2) Sección 5.2 (p. 7): las representaciones no supervisadas pueden agrupar propiedades no físicas como el nivel de zoom o la presencia de compañeras cercanas (blending).
