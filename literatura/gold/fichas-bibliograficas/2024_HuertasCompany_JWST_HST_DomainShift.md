# Ficha Bibliográfica: `huertascompany2024jwst`

## 1. Metadatos y Trazabilidad Gold

- **Gold ID / Record ID:** `GOLD-007` / `REC-0147`
- **Clave BibTeX:** `huertascompany2024jwst`
- **Cohorte:** `antecedente_2021_2026`
- **Categoría en Gold:** `articulos`
- **Autor(es):** M. Huertas-Company; Kartheik G. Iyer; Eirini Angeloudi; Micaela B. Bagley; Steven L. Finkelstein; Jeyhan S. Kartaltepe; Elizabeth J. McGrath; Regina Sarmiento; Jesús Vega-Ferrero; Pablo Arrabal Haro; Peter Behroozi; F. Buitrago; Y. Cheng; Luca Costantin; Avishai Dekel; M. Dickinson; D. Elbaz; Norman A. Grogin; Nimish P. Hathi; Benne Willem Holwerda; Anton M. Koekemoer; R. A. Lucas; Casey Papovich; Pablo G. Pérez‐González; N. Pirzkal; Lise-Marie Seillé; A. de la Vega; Stijn Wuyts; Guang Yang; L. Y. Aaron Yung
- **Año:** 2024
- **Título:** Galaxy morphology from z ~ 6 through the lens of JWST
- **Revista / Publicación:** Astronomy & Astrophysics
- **DOI:** https://doi.org/10.1051/0004-6361/202346800
- **Cuartil verificado (SCImago SJR / JCR):** `Q1`
- **Estado Open Access:** `gold;green_arxiv`
- **Archivo PDF en Gold:** [`2024_HuertasCompany_JWST_HST_DomainShift.pdf`](../pdfs/articulos/2024_HuertasCompany_JWST_HST_DomainShift.pdf) (`24` págs., `5987` KB)
- **SHA-256:** `bffa4f0103f919c3ca022da349fe758fc805768d02e0aa56b7e221ec63ab0cd2`
- **Referencia APA 7.ª edición:**
  > Huertas-Company, M., Iyer, K. G., Angeloudi, E., Bagley, M. B., Finkelstein, S. L., Kartaltepe, J. S., McGrath, E. J., Sarmiento, R., Vega-Ferrero, J., Haro, P. A., Behroozi, P., Buitrago, F., Cheng, Y., Costantin, L., Dekel, A., Dickinson, M., Elbaz, D., Grogin, N. A., Hathi, N. P., ... Yung, L. Y. A. (2024). Galaxy morphology from z ~ 6 through the lens of JWST. *Astronomy & Astrophysics*. https://doi.org/10.1051/0004-6361/202346800

## 2. Propósito y Problema Abordado

Transferir mediante adaptación de dominio adversarial clasificaciones morfológicas desde HST/WFC3 (CANDELS) hacia imágenes de JWST/NIRCam (CEERS) para cuantificar los sesgos morfológicos sistemáticos introducidos por la mayor profundidad, resolución espacial y longitud de onda de JWST hasta z~6.

## 3. Metodología, Catálogos y Dominios Observacionales

- **Dominios / Catálogos evaluados:** Dominio fuente: HST/WFC3 CANDELS (banda F160W, etiquetas visuales de Kartaltepe et al. 2015). Dominio destino: JWST/NIRCam CEERS (10 apuntamientos en el campo EGS, bandas F150W, F200W, F356W y F444W, 23 674 galaxias con F200W<27 y análisis principal en M*>10^9 M_sol, z=0–6). Comparación pareada en el mismo campo entre HST F160W y JWST F150W para aislar profundidad y resolución a longitud de onda similar.
- **Taxonomía / Variables:** 4 clases morfológicas estructurales alineadas con la secuencia de Hubble (Secc. 2.2, p. 2): Clase 1 esferoides/bulbos puros (f_sph>2/3, f_disk<2/3, f_irr<1/10), Clase 2 discos puros, Clase 3 bulbo+disco y Clase 4 irregulares/perturbadas (f_irr>1/10); agrupaciones analíticas early-type (1+3) vs late-type (2+4) y disturbed vs undisturbed. Variables instrumentales de control: magnitud aparente F150W (proxy de SNR) y radio efectivo angular (proxy de resolución).
- **Modelo / Metodología:** Adaptación de dominio adversarial (DANN; Ganin et al. 2015) con extractor convolucional compartido Gf alimentado con recortes etiquetados CANDELS y no etiquetados CEERS, acoplado a un discriminador de dominio Gd y un clasificador morfológico Gy de 4 clases (Fig. 2, p. 3). Se entrena un ensamble de 10 redes independientes (desviación estándar típica <0.1) sin interpolar la escala de píxel de CANDELS (ya que la interpolación empeoró los resultados; Secc. 3.1, p. 4).

## 4. Resultados y Hallazgos Clave (Verificados en Texto Completo)

En la comparación directa HST F160W vs JWST F150W sobre los mismos objetos (z=0–3, Secc. 4.1, p. 4 y Fig. 7–8): ~90% de concordancia en early vs late-type, pero asimétrica (~20% de galaxias clasificadas como early-type en HST cambian de clase). En morfología irregular/perturbada (Secc. 6.1, p. 18 y Fig. 8, p. 10): JWST clasifica hasta ~30% menos galaxias irregulares que HST en los mismos objetos, efecto más pronunciado en galaxias extensas de bajo SNR por píxel donde el ruido de HST imita irregularidades y la mayor profundidad de JWST revela discos difusos. Por banda espectral en z>3 (Secc. 4.2, p. 9): la fracción de early-types es 30% mayor en longitudes de onda largas (F444W vs F200W) al revelar bulbos viejos.

## 5. Limitaciones y Brechas Identificadas

Carece de verdad terreno masiva en JWST (validación cualitativa y frente a submuestra visual de Kartaltepe et al. 2022); además, los propios autores señalan que la clase irregular puede sesgarse hacia recortes con fuentes contaminantes cercanas y que los filtros más rojos (F444W) poseen menor resolución espacial (Secc. 3.2 y 5.1.1, pp. 4 y 10).

## 6. Utilidad para el Proyecto de Tesis

- **Eje temático:** `eje_3_domain_shift`
- **Sección(es) destino:** 1.1 Planteamiento; 2.2 Antecedentes; 2.3 Base teórica
- **Justificación de congelación Gold:** Adapta por dominio (DANN) un ensamble de 10 CNN entrenadas en HST/WFC3 CANDELS hacia 23 674 galaxias observadas por JWST/NIRCam CEERS en 4 clases morfológicas tipo Hubble, cuantificando con rigor la concordancia inter-telescopio (~90% early/late) y el sesgo sistemático por SNR y resolución (~30% menos irregulares en JWST).
- **Citas / datos clave verificados (con sección/página):** 1) Incluso a longitud de onda comparable (HST F160W vs JWST F150W), la mayor sensibilidad y resolución de JWST reduce hasta en ~30% la fracción de galaxias clasificadas como irregulares respecto a HST sobre los mismos objetos, demostrando que el bajo SNR induce falsos irregulares (Secc. 4 y 6.1, pp. 8 y 18). 2) Interpolar previamente las imágenes fuente (CANDELS) para igualar la escala de píxel del dominio destino (NIRCam) degradó el desempeño respecto a permitir que la red DANN aprenda la corrección directamente (Secc. 3.1, p. 4).
