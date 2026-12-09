# Ficha Bibliográfica: `willett2013gz2`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-046` / `REC-0267`
- **Clave BibTeX:** `willett2013gz2`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `libros-y-fundamentos`
- **Autor(es):** Kyle Willett; Chris J. Lintott; S. P. Bamford; Karen L. Masters; Brooke D. Simmons; Kevin R. V. Casteels; Edward M. Edmondson; L. Fortson; Sugata Kaviraj; William C. Keel; Thomas Melvin; Robert C. Nichol; M. Jordan Raddick; Kevin Schawinski; R. J. Simpson; Ramin Skibba; Arfon M. Smith; D. Thomas
- **Año:** 2013
- **Título:** Galaxy Zoo 2: detailed morphological classifications for 304 122 galaxies from the Sloan Digital Sky Survey
- **Revista / Publicación:** Monthly Notices of the Royal Astronomical Society
- **DOI:** https://doi.org/10.1093/mnras/stt1458
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `green;green_arxiv`
- **Archivo PDF en Gold:** [`2013_Willett_GalaxyZoo2_Catalog.pdf`](../pdfs/libros-y-fundamentos/2013_Willett_GalaxyZoo2_Catalog.pdf) (`30` págs., `4140` KB)
- **SHA-256:** `4e0862adbdf090b5492282f72159fe9b8250a9a8d6a5510fa105b8091f7f6b5f`
- **Referencia APA 7.ª edición:**
  > Willett, K., Lintott, C. J., Bamford, S. P., Masters, K. L., Simmons, B. D., Casteels, K. R. V., Edmondson, E. M., Fortson, L., Kaviraj, S., Keel, W. C., Melvin, T., Nichol, R. C., Raddick, M. J., Schawinski, K., Simpson, R. J., Skibba, R., Smith, A. M. y Thomas, D. (2013). Galaxy Zoo 2: detailed morphological classifications for 304 122 galaxies from the Sloan Digital Sky Survey. *Monthly Notices of the Royal Astronomical Society*. https://doi.org/10.1093/mnras/stt1458

## 2. Propósito y Problema Abordado

Publicar el catálogo morfológico detallado Galaxy Zoo 2 (GZ2) para 304 122 galaxias brillantes de SDSS DR7, detallando el árbol jerárquico de preguntas, el esquema de ponderación y desesgado por corrimiento al rojo y la validación frente a catálogos expertos.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** SDSS DR7 (imágenes compuestas gri, m_r < 17, radio Petrosiano r_90 > 3 arcsec, 0.0005 < z < 0.25; 304 122 galaxias totales, 283 971 en muestra principal con mediana de 44 clasificaciones por galaxia, 243 500 con espectroscopía en Tabla 5, más Stripe 82 normal y coadded; Tabla 1 p. 3 y Secc. 4.1 p. 10).
- **Taxonomía / Variables:** Árbol de decisión de 11 tareas / 37 respuestas que miden suavidad/disco, redondez, discos de canto, forma y prominencia del bulbo, barras, brazos espirales, enrollamiento, multiplicidad de brazos y rasgos peculiares (anillos, lentes, fusiones), expresados como fracciones de voto crudas, ponderadas y desesgadas (probabilidades condicionales).
- **Modelo / Metodología:** Ciencia ciudadana masiva (~16M clasificaciones de imágenes, casi 60M respuestas individuales) con ponderación iterativa de consistencia por usuario, extensión del método de desesgado por corrimiento al rojo de Bamford et al. (2009) y comparación directa frente a cuatro catálogos independientes sobre SDSS (GZ1, Nair & Abraham 2010, EFIGI y Huertas-Company 2011; Secc. 5, p. 12–14).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

La mayoría (>90%) de las clasificaciones de GZ2 concuerdan con astrónomos profesionales (Nair & Abraham 2010 y EFIGI), especialmente en tipos morfológicos T-Type, barras fuertes y curvatura de brazos espirales (Abstract p. 1 y Secc. 5 p. 12–14); la inclusión de Stripe 82 coadded muestra además el efecto de mayor profundidad sobre la visibilidad de rasgos.

## 5. Limitaciones y Brechas Identificadas

Las fracciones de voto son condicionales a respuestas previas del árbol de decisión (p. 24), dependen de la profundidad óptica de SDSS (m_r < 17) y sufren sesgo de clasificación hacia clases 'smooth' a mayor corrimiento al rojo si no se aplica desesgado estadístico.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_1_taxonomia`
- **Sección(es) destino:** 2.1 Marco histórico; 2.3 Base teórica; 4. Marco metodológico
- **Justificación de congelación Gold:** Texto completo verificado: obra canónica pre-2016 que libera Galaxy Zoo 2 (304 122 galaxias SDSS, >16M clasificaciones) y valida su concordancia (>90%) frente a los catálogos expertos en escala T-Type (Nair & Abraham 2010, EFIGI y Huertas-Company 2011), sirviendo como base directa del entrenamiento histórico de CNNs y de Zoobot.
- **Citas / datos clave verificados (con sección/página):** El Abstract (p. 1) y la Secc. 5 (p. 12–14) establecen la equivalencia cuantitativa (>90% de acuerdo) entre las probabilidades condicionales del árbol GZ2 y las clasificaciones profesionales T-Type (NA10 y EFIGI), puente teórico esencial para conectar salidas tipo Galaxy Zoo / Zoobot con la taxonomía de Hubble–de Vaucouleurs.
