# Ficha Bibliográfica: `barchi2020comparative`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-032` / `REC-0351`
- **Clave BibTeX:** `barchi2020comparative`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Barchi, P. H.; de Carvalho, R. R.; Rosa, R. R.; Sautter, R. A.; Soares-Santos, M.; Marques, B. A. D.; Clua, E.; Gonçalves, T. S.; de Sá-Freitas, C.; Moura, T. C.
- **Año:** 2020
- **Título:** Machine and Deep Learning applied to galaxy morphology - A comparative study
- **Revista / Publicación:** Astronomy and Computing
- **DOI:** https://doi.org/10.1016/j.ascom.2019.100334
- **Cuartil verificado (SCImago SJR):** `Q2`
- **Estado Open Access:** `green;green_arxiv`
- **Archivo PDF en Gold:** [`2020_Barchi_SDSS_HubbleGranularity_TType.pdf`](../pdfs/articulos/2020_Barchi_SDSS_HubbleGranularity_TType.pdf) (`19` págs., `6237` KB)
- **SHA-256:** `506e28de27949b0f8c27d4be4febf08bc22d0c6ed5c2895b58334f6bfded4bb1`
- **Referencia APA 7.ª edición:**
  > Barchi, P. H., de Carvalho, R. R., Rosa, R. R., Sautter, R. A., Soares-Santos, M., Marques, B. A. D., Clua, E., Gonçalves, T. S., de Sá-Freitas, C. y Moura, T. C. (2020). Machine and Deep Learning applied to galaxy morphology - A comparative study. *Astronomy and Computing*. https://doi.org/10.1016/j.ascom.2019.100334

## 2. Propósito y Problema Abordado

Comparar sistemáticamente el aprendizaje automático tradicional (TML sobre morfometría no paramétrica CyMorph) frente al aprendizaje profundo (CNN GoogLeNet Inception) en la clasificación morfológica de galaxias SDSS-DR7 bajo distintos niveles de granularidad taxonómica, resolución angular relativa a la PSF (K) y desbalance de clases, validando los resultados mediante espectroscopía y catálogos externos en escala T-Type.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** SDSS-DR7 banda r (0.396"/px, PSF FWHM ~1.5", 0.03 < z < 0.1, r_Petrosian < 17.78, |b| ≥ 30°; catálogo final de 670,560 galaxias), cruzado con etiquetas de GZ1 (104,787 con K ≥ 5; 89,829 con K ≥ 10; 58,030 con K ≥ 20) y GZ2 (138,430 / 110,163 / 67,637). Validación externa directa frente a Nair & Abraham (2010; 14,034 galaxias con T-Type visual) y Domínguez Sánchez et al. (2018; 670,722 galaxias con T-Type y P_S0).
- **Taxonomía / Variables:** Cinco niveles progresivos de granularidad taxonómica inspirados en Hubble: 2 clases GZ1 (E, S); 3 clases GZ2 (E, S no barradas, SB barradas); 7 clases GZ2 (E, Sa, Sb, Sc, SBa, SBb, SBc); 9 clases GZ2 (incluye Sd y SBd); y 11 clases GZ2 (divide E en Er, Ei, Ec). Variable de control observacional K = área de elipse Petrosiana / área FWHM de PSF (umbrales K ≥ 5, 10, 20) y escala externa de comparación T-Type.
- **Modelo / Metodología:** Enfoque TML con 5 parámetros no paramétricos de CyMorph (C, A, S, Entropía H y Gradiente G2) clasificados con Decision Tree (DT), SVM y MLP; enfoque DL basado en CNN GoogLeNet Inception (22 capas, elegida frente a ResNet) en particiones 80-10-10. Estudio controlado de desbalance de clases (dataset original, undersampling, oversampling y SMOTE) y validación física independiente en galaxias 'Undefined' de GZ1 con parámetros espectroscópicos (edad, masa estelar, metalicidad y dispersión de velocidad).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En 2 clases GZ1 (Tabla 3, p. 8): CNN logra OA = 98.7% (K ≥ 5), 99.1% (K ≥ 10) y 99.5% (K ≥ 20) con AUC > 0.97, superando a DT/SVM/MLP (94.6–94.8% en K ≥ 5 hasta 98.5–98.6% en K ≥ 20); además DL muestra mucha menor sensibilidad a la resolución K (ΔAUC = 0.014) que TML (ΔAUC = 0.075) (Sección 6.2, p. 9). Al aumentar granularidad en GZ2 (Tabla 4, p. 8): CNN cae de 80.8–82.7% (3 clases) a 70.0–77.6% (7 clases), 67.4–75.7% (9 clases) y 63.0–65.2% (11 clases), frente a 48.8–57.7% en TML (11 clases). El balanceo con SMOTE eleva la clase minoritaria SB de P=51%/R=69% a P=76%/R=79% (p. 9). En comparación T-Type (Sección 7, pp. 13–14): concordancia global de 87% con Nair & Abraham (2010) y 77% con Domínguez Sánchez et al. (2018), revelando que 27.96% (64,380) de las 230,217 galaxias clasificadas como S0 en Domínguez Sánchez tienen K < 5.

## 5. Limitaciones y Brechas Identificadas

Evalúa imágenes de un único relevamiento (SDSS-DR7 banda r) con una CNN clásica (GoogLeNet, 2015) sin modelos fundacionales como Zoobot; tampoco modela explícitamente la clase lenticular S0, lo que genera confusión sistemática en torno a T-Type ~ -2 (Sección 7, p. 14).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_2_zoobot_dl`
- **Sección(es) destino:** 2.1 Marco histórico; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Estudio comparativo de referencia verificado a texto completo (Astronomy and Computing 2020, 670,560 galaxias SDSS-DR7) con valor metodológico y teórico insustituible para la tesis: cuantifica directamente cómo colapsa el desempeño de CNN al aumentar la granularidad taxonómica derivada de Hubble/GZ2 (de 2 a 3, 7, 9 y 11 clases), demuestra la sensibilidad de los modelos al cociente tamaño angular/PSF (parámetro K), evalúa mitigación de desbalance de clases (SMOTE) y contrasta sus predicciones contra los dos catálogos T-Type de referencia (Nair & Abraham 2010: 87% acuerdo; Domínguez Sánchez et al. 2018: 77% acuerdo), aislando el problema fronterizo de las lenticulares S0.
- **Citas / datos clave verificados (con sección/página):** 1) Tabla 4 (p. 8): demuestra cuantitativamente la caída abrupta del desempeño de las CNN al pasar de clasificación binaria (~99%) a taxonomía detallada de Hubble en 11 clases (63.0%–65.2%), justificando la elección cuidadosa de la granularidad taxonómica y métricas macro/balanceadas. 2) Sección 7 (p. 14): 27.96% de las galaxias S0 en Domínguez Sánchez et al. (2018) corresponden a objetos muy pequeños (K < 5), ilustrando cómo la resolución angular relativa a la PSF y la ambigüedad de la clase S0 distorsionan la concordancia entre catálogos T-Type.
