# Ficha Bibliográfica: `ferrari2015morfometryka`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-056` / `REC-0366`
- **Clave BibTeX:** `ferrari2015morfometryka`
- **Cohorte:** `fundacional`
- **Categoría en Gold:** `libros-y-fundamentos`
- **Autor(es):** Ferrari, F; de Carvalho, RR; Trevisan, M
- **Año:** 2015
- **Título:** MORFOMETRYKA-A NEW WAY OF ESTABLISHING MORPHOLOGICAL CLASSIFICATION OF GALAXIES
- **Revista / Publicación:** The Astrophysical Journal
- **DOI:** https://doi.org/10.1088/0004-637x/814/1/55
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `bronze`
- **Archivo PDF en Gold:** [`2015_Ferrari_Morfometryka_TType.pdf`](../pdfs/libros-y-fundamentos/2015_Ferrari_Morfometryka_TType.pdf) (`15` págs., `3467` KB)
- **SHA-256:** `25e28dcdca45201b16428d6a81c6931fdbb51b5cfd2fe612a17df7ed0fef158c`
- **Referencia APA 7.ª edición:**
  > Ferrari, F., de Carvalho, R. y Trevisan, M. (2015). MORFOMETRYKA-A NEW WAY OF ESTABLISHING MORPHOLOGICAL CLASSIFICATION OF GALAXIES. *The Astrophysical Journal*. https://doi.org/10.1088/0004-637x/814/1/55

## 2. Propósito y Problema Abordado

Introducir el sistema morfométrico automatizado Morfometryka y nuevos parámetros no paramétricos (entropía H y espiralidad σ_ψ) para definir un índice morfométrico continuo (M_i) que reproduzca fielmente el T-Type visual a gran escala.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Validación multicatálogo sobre SDSS DR7: Galaxy Zoo (entrenamiento), EFIGI (4 458 galaxias), Nair & Abraham (14 123 galaxias) y SDSS Legacy Survey DR7 (779 235 galaxias; Abstract p. 1, Tablas 1 y 3 p. 2).
- **Taxonomía / Variables:** Parámetros morfométricos no paramétricos (concentración C1, asimetría A3, suavidad S3, entropía de imagen H y espiralidad σ_ψ) sintetizados en un índice morfométrico continuo M_i (distancia al hiperplano discriminante) contrastado con el índice visual T-Type de EFIGI y Nair & Abraham.
- **Modelo / Metodología:** Selección de atributos no redundantes mediante Maximal Information Coefficient (MIC) seguida de Análisis Discriminante Lineal (LDA) entrenado sobre muestras de espirales y elípticas de Galaxy Zoo y validado mediante validación cruzada en los cuatro catálogos de referencia (Secc. 5–7 y 9, p. 1, 7, 10).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En validación cruzada sobre todas las bases de datos (EFIGI, NA10, SDSS Legacy), el esquema LDA logra una exactitud >90% (error de clasificación entre elípticas y espirales <10%, Abstract p. 1 y p. 7), comparable a la concordancia entre clasificadores humanos. La espiralidad σ_ψ depende casi linealmente del T-Type visual y el índice M_i sigue estrechamente la secuencia de Hubble en ~780k galaxias.

## 5. Limitaciones y Brechas Identificadas

La separación supervisada LDA parte de una frontera lineal binaria (tempranas vs tardías) entrenada en Galaxy Zoo sobre un único dominio observacional (SDSS DR7), sin evaluar degradación frente a distintos telescopios ni subestructuras finas de disco.

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `fundacional`
- **Sección(es) destino:** 2.1 Marco histórico; 2.3 Base teórica
- **Justificación de congelación Gold:** Texto completo verificado: trabajo fundacional (ApJ 2015) que introduce el sistema morfométrico no paramétrico Morfometryka (CASGM extendido + entropía H + espiralidad σ_ψ) validado sistemáticamente sobre Galaxy Zoo, EFIGI (4 458), Nair & Abraham (14 123) y SDSS Legacy (779 235), logrando >90% de concordancia y demostrando relación casi lineal con T-Type.
- **Citas / datos clave verificados (con sección/página):** En el Abstract (p. 1) y Secc. 9 (p. 10), Morfometryka constituye el referente canónico de la transición histórica entre índices no paramétricos clásicos (CASGM) y el aprendizaje profundo, demostrando que parámetros físicos interpretables (entropía H y espiralidad σ_ψ) trazan continuamente el T-Type visual con >90% de acuerdo.
