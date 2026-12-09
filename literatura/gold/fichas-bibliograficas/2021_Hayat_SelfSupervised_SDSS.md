# Ficha Bibliográfica: `hayat2021selfsupervised`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-031` / `REC-0349`
- **Clave BibTeX:** `hayat2021selfsupervised`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Hayat, MA; Stein, G; Harrington, P; Lukic, Z; Mustafa, M
- **Año:** 2021
- **Título:** Self-supervised Representation Learning for Astronomical Images
- **Revista / Publicación:** The Astrophysical Journal Letters
- **DOI:** https://doi.org/10.3847/2041-8213/abf2c7
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `hybrid`
- **Archivo PDF en Gold:** [`2021_Hayat_SelfSupervised_SDSS.pdf`](../pdfs/articulos/2021_Hayat_SelfSupervised_SDSS.pdf) (`15` págs., `2984` KB)
- **SHA-256:** `56692d4a9d615baf82e0618e2a89d3ed204f34a70f703f600dbb9072ea46666f`
- **Referencia APA 7.ª edición:**
  > Hayat, M., Stein, G., Harrington, P., Lukic, Z. y Mustafa, M. (2021). Self-supervised Representation Learning for Astronomical Images. *The Astrophysical Journal Letters*. https://doi.org/10.3847/2041-8213/abf2c7

## 2. Propósito y Problema Abordado

Desarrollar un marco de aprendizaje de representaciones auto-supervisado contrastivo con transformaciones físicamente motivadas para imágenes multibanda de galaxias y evaluar su transferencia eficiente en etiquetas hacia clasificación morfológica y estimación de redshift fotométrico.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** SDSS DR9/DR12 en 5 bandas fotométricas (u, g, r, i, z; escala 0.396 arcsec/píxel, recortes 107×107 con entrada 64×64): 517 190 galaxias con espectroscopía (r <= 17.8, z <= 0.4) más 845 254 galaxias sin etiquetar (total ~1.36 millones para preentrenamiento SSL); evaluación morfológica sobre Galaxy Zoo 2 (304 122 galaxias SDSS, r < 17).
- **Taxonomía / Variables:** Preguntas binarias del árbol de decisión de Galaxy Zoo 2 (incluyendo Smooth vs Features/Disk y preguntas secundarias del Apéndice C), evaluadas con exactitud, precisión, recall, AUC y tasa de outliers sobre etiquetas de alta calidad (P > 0.80 o P < 0.20) aunque entrenadas con todas las galaxias con >=5 votos.
- **Modelo / Metodología:** Aprendizaje contrastivo InfoNCE (estilo MoCo/SimCLR sobre codificador ResNet-50 de representaciones 2048-D) con 5 augmentaciones astrofísicamente diseñadas para invarianza a extinción galáctica (E(B-V) ~ U(0,0.5)), PSF gaussiana dependiente de longitud de onda, rotación aleatoria, jitter/recorte y ruido gaussiano. Se compara CNN supervisada desde cero, clasificador lineal sobre representaciones SSL y codificador SSL con fine-tuning.

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Sec. 3.2 (pp. 3–4) y Apéndice C (p. 10): Tanto el clasificador lineal (entrenado en ~0.5–10 s en GPU frente a ~2 h en 8 GPUs de la CNN supervisada) como el modelo SSL ajustado superan ampliamente a la CNN supervisada desde cero en regímenes de pocas etiquetas, incluso donde la red supervisada no logra converger. Para alcanzar el mismo desempeño morfológico en la pregunta inicial de GZ2, la red supervisada requiere aproximadamente un factor de 16× más etiquetas que el modelo SSL ajustado (y convergen hacia desempeño óptimo al acercarse a 65 000 etiquetas). A diferencia de métodos supervisados previos (DS+18, W+20), no requiere filtrar etiquetas inciertas ni exigir >=10 votos mínimos para entrenar con éxito.

## 5. Limitaciones y Brechas Identificadas

Tanto el preentrenamiento auto-supervisado como la evaluación morfológica ocurren exclusivamente dentro de SDSS (mismo dominio observacional) y sobre tareas binarias de GZ2 sin taxonomía multiclase de Hubble / T-Type ni validación inter-catálogo.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Artículo seminal de aprendizaje auto-supervisado contrastivo para imágenes astronómicas multibanda (SDSS) con augmentaciones físicamente motivadas (extinción galáctica, PSF, ruido gaussiano), demostrando reducción de 16× en etiquetas necesarias para GZ2 y robustez ante cambios de distribución entre datos etiquetados y no etiquetados.
- **Citas / datos clave verificados (con sección/página):** 1) Sec. 2 (p. 2): Las augmentaciones contrastivas deben preservar la semántica astrofísica; modelar explícitamente extinción galáctica, variación de PSF y ruido gaussiano induce invarianza frente a variaciones observacionales. 2) Sec. 3.2 (p. 4): La red supervisada desde cero requiere ~16× más etiquetas que el modelo auto-supervisado ajustado para lograr igual desempeño en GZ2, y en Sec. 4 (p. 6) destacan que las representaciones SSL ofrecen mejor robustez fuera de distribución entre conjuntos etiquetados y de inferencia.
