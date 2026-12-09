# Ficha Bibliográfica: `lastufka2025foundation`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-022` / `REC-0044`
- **Clave BibTeX:** `lastufka2025foundation`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Erica Lastufka; Omkar Bait; Mariia Drozdova; Vitaliy Kinakh; Davide Piras; M. Audard; Miroslava Dessauges-Zavadsky; Taras Holotyak; D. Schaerer; S. Voloshynovskiy
- **Año:** 2025
- **Título:** Examining vision foundation models for classification and detection in optical and radio astronomy
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/202553691
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold`
- **Archivo PDF en Gold:** [`2025_Lastufka_Vision_Foundation_Astro.pdf`](../pdfs/articulos/2025_Lastufka_Vision_Foundation_Astro.pdf) (`17` págs., `13067` KB)
- **SHA-256:** `654e8cd3dcede471dd5876ed2b16a9f222cea2ae9816debd6d6f4fd430d69c16`
- **Referencia APA 7.ª edición:**
  > Lastufka, E., Bait, O., Drozdova, M., Kinakh, V., Piras, D., Audard, M., Dessauges-Zavadsky, M., Holotyak, T., Schaerer, D. y Voloshynovskiy, S. (2025). Examining vision foundation models for classification and detection in optical and radio astronomy. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/202553691

## 2. Propósito y Problema Abordado

Evaluar sistemáticamente el desempeño de modelos fundacionales de visión de propósito general (preentrenados en imágenes naturales) y diversas estrategias de adaptación en tareas de clasificación morfológica y detección de fuentes en astronomía óptica y de radio.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Dominio óptico: GalaxyMNIST (10 000 recortes de galaxias ópticas de Galaxy Zoo DECaLS, split 80/20); dominio radio: Radio Galaxy Zoo (RGZ, 4 692 imágenes de entrenamiento y 1 189 de prueba) y MeerKAT Galaxy Cluster Legacy Survey (MGCLS, detección de fuentes).
- **Taxonomía / Variables:** Clasificación morfológica óptica de 4 clases en GalaxyMNIST (derivadas de GZ DECaLS) y clasificación morfológica de fuentes de radio en RGZ; evaluación mediante F1-score macro variando la fracción de etiquetas de entrenamiento (10%, 30%, 50%, 100%).
- **Modelo / Metodología:** Comparación de backbones congelados con cabeza lineal y estrategias de optimización (MLP, modelos más grandes ViT-L/ViT-H, preprocesamiento/recorte específico, full fine-tuning y LoRA) evaluando modelos SSL (DINOv2, MSN, MAE), multimodales (SigLIP), destilados multimaestro (AM-RADIO) y baselines supervisados desde cero (ResNet-18, ResNet-50, ViT-Base).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Sec. 3.1–3.2, Tabla 4 y Sec. 6 (pp. 6–12): En el dominio óptico GalaxyMNIST, usar modelos fundacionales mejora el F1 hasta un 15% respecto al entrenamiento supervisado desde cero; SigLIP y AM-RADIO lideran logrando F1 ~0.87 con solo 10% de etiquetas (800 imágenes) y superando en 0.20–0.25 F1 a otros backbones (MAE falla en capturar rasgos morfológicos). En cambio, bajo el fuerte cambio de distribución de RGZ (imágenes dominadas por ruido y fuentes pequeñas), ResNet-50 supervisado supera a todos los modelos fundacionales congelados salvo SigLIP y AM-RADIO; aplicar optimizaciones (Tabla 4, p. 8) eleva AM-RADIO hasta F1 = 0.721 (+0.132) y combinaciones con recorte/ajuste mejoran sustancialmente el desempeño. Escalar AM-RADIO a ViT-Large incrementa el F1 en 8.1% (Sec. 3.2.2, p. 8).

## 5. Limitaciones y Brechas Identificadas

Evalúa modelos fundacionales preentrenados en imágenes naturales (ImageNet/WebLI) sin incluir modelos fundacionales nativos de astronomía como Zoobot, y en óptica se limita a un único dataset simplificado de 4 clases (GalaxyMNIST) sin taxonomía detallada de Hubble/T-Type ni comparación multi-catálogo óptico.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Evaluación sistemática 2025 de modelos fundacionales de visión (SSL, WSL y destilados) ante cambios de distribución entre dominios astronómicos (óptico GalaxyMNIST derivado de GZ DECaLS vs radio RGZ/MGCLS), estableciendo evidencia directa sobre cómo el distribution shift y las estrategias de fine-tuning (frozen, LoRA, full FT) alteran el desempeño.
- **Citas / datos clave verificados (con sección/página):** 1) Sec. 6 (p. 12): Las características del dominio observacional condicionan drásticamente el desempeño de los modelos fundacionales: mientras en GalaxyMNIST (óptico bien centrado) alcanzan F1 ~0.87 con 800 etiquetas (+15% sobre supervisado), el cambio de distribución y ruido en RGZ degrada a casi todos los backbones congelados por debajo de un modelo supervisado. 2) Sec. 3.1 (p. 7): Los modelos fundacionales congelados reducen el entrenamiento de horas a decenas de segundos frente a redes supervisadas entrenadas desde cero.
