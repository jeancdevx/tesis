# Ficha Bibliográfica: `willett2017gzh`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-045` / `REC-0363`
- **Clave BibTeX:** `willett2017gzh`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `articulos`
- **Autor(es):** Willett, KW; Galloway, MA; Bamford, SP; Lintott, CJ; Masters, KL; Scarlata, C; Simmons, BD; Beck, M; Cardamone, CN; Cheung, E; Edmondson, EM; Fortson, LF; Griffith, RL; Häussler, B; Han, A; Hart, R; Melvin, T; Parrish, M; Schawinski, K; Smethurst, RJ; Smith, AM
- **Año:** 2017
- **Título:** Galaxy Zoo: morphological classifications for 120 000 galaxies in HST legacy imaging
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stw2568
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze;green_arxiv`
- **Archivo PDF en Gold:** [`2017_Willett_GZHubble_HST.pdf`](../pdfs/articulos/2017_Willett_GZHubble_HST.pdf) (`32` págs., `4381` KB)
- **SHA-256:** `860c77ef61c927c709ff97bef79ef5757e923e68befe9995e5437b3c2f2bb89b`
- **Referencia APA 7.ª edición:**
  > Willett, K., Galloway, M., Bamford, S., Lintott, C., Masters, K., Scarlata, C., Simmons, B., Beck, M., Cardamone, C., Cheung, E., Edmondson, E., Fortson, L., Griffith, R., Häussler, B., Han, A., Hart, R., Melvin, T., Parrish, M., Schawinski, K., ... Smith, A. (2017). Galaxy Zoo: morphological classifications for 120 000 galaxies in HST legacy imaging. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stw2568

## 2. Propósito y Problema Abordado

Publicar el catálogo morfológico crowdsourced Galaxy Zoo: Hubble (GZH) para ~120 000 galaxias en imágenes espaciales HST/ACS Legacy e introducir una metodología de calibración frente a sesgos de luminosidad y corrimiento al rojo.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Relevamientos legados del Hubble Space Telescope (HST/ACS-GC: AEGIS, GEMS, GOODS, COSMOS; 0.03''/píxel; límite principal m_I814W < 23.5 hasta 26.8 en 5 épocas; 119 849 galaxias, mediana <z> = 0.9 ± 0.6 con cola hasta z ~ 4), complementado con SDSS Stripe 82 e imágenes simuladas por FERENGI (Tabla 1, p. 4–5).
- **Taxonomía / Variables:** Árbol de decisión morfológico GZH adaptado a alto corrimiento al rojo (galaxias dominadas por bulbo vs disco, estructura espiral, barras, grumos estelares), reportando fracciones de voto crudas, ponderadas y calibradas/desesgadas por corrimiento al rojo y brillo superficial.
- **Modelo / Metodología:** Clasificación visual masiva en línea con ponderación de usuarios y calibración estadística del sesgo observacional por corrimiento al rojo utilizando galaxias locales de SDSS desplazadas artificialmente a mayores z y condiciones de PSF/ruido de HST mediante el código FERENGI (Secc. 2 y 4, p. 3–5).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

Libera fracciones de voto crudas y calibradas para 119 849 galaxias espaciales (Tabla 1, p. 5) cubriendo AEGIS (8 507), COSMOS (84 954), GEMS (9 087), GOODS (hasta 14 750 entre profundidades) y muestras simuladas, demostrando cuantitativamente la pérdida aparente de rasgos de disco y brazos espirales al aumentar z y el efecto correctivo de la calibración basada en FERENGI.

## 5. Limitaciones y Brechas Identificadas

La calibración FERENGI depende de supuestos paramétricos sobre la evolución de brillo superficial galáctico (p. 5), y los propios autores advierten en la Introducción (p. 2) que el diapasón clásico de Hubble pierde aplicabilidad directa en galaxias perturbadas y grumosas a alto corrimiento al rojo (z > 1).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 2.1 Marco histórico; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: publica el catálogo de referencia espacial Galaxy Zoo: Hubble (119 849 galaxias observadas con HST/ACS hasta z ~ 4) e introduce un método riguroso de desesgado por luminosidad y corrimiento al rojo usando imágenes artificialmente desplazadas con FERENGI, constituyendo el referente canónico del dominio espacial HST dentro del ecosistema Galaxy Zoo.
- **Citas / datos clave verificados (con sección/página):** En la Introducción (p. 2) se plantea que la secuencia clásica de Hubble no caracteriza adecuadamente la morfología a alto corrimiento al rojo, mientras que la Tabla 1 (p. 4–5) y el método FERENGI establecen el estándar de cómo el cambio de dominio espacial (HST vs SDSS) y el corrimiento al rojo sesgan la detección de discos y espirales.
