# Resumen de Flujo y Trazabilidad (Raw → Bronze → Silver → Gold)

> **Última actualización:** 2026-12-09 (pipeline `raw/ → bronze/ → silver/` ejecutado y verificado; capa `gold/` aún pendiente de descarga de PDFs y lectura de texto completo).

## 1. Conteo Global por Capa (Flujo PRISMA)

| Etapa / Capa | Descripción | Registros | Descartados en Etapa | Fuente de Verificación |
| :--- | :--- | :---: | :---: | :--- |
| **1. Identificación (`raw/`)** | Total de registros recuperados en 5 bases de datos (`Q01`–`Q19`: OpenAlex `260`, WoS `181`, NASA ADS `288`, IEEE `35`, ScienceDirect `11`) | `775` | — | [`registro-busquedas.md`](registro-busquedas.md) |
| **2. Deduplicación (`bronze/`)** | Registros únicos tras fusionar duplicados por DOI (`138`) y título normalizado (`82`) | `555` | `220` | [`bronze/registros-deduplicados.csv`](bronze/registros-deduplicados.csv) |
| **3. Elegibilidad técnica (`bronze/`)** | Registros revisados por pares + Q1–Q3 SJR/JCR (`283` Q1, `39` Q2, `1` doc. técnica arbitrada JOSS Zoobot) + Open Access | `323` | `232` | [`bronze/registros-bronze.csv`](bronze/registros-bronze.csv) |
| **4. Cribado título/abstract (`silver/`)** | Registros pertinentes tras cribado intelectual por título y abstract (`63` prioridad **alta**, `60` prioridad **media**; `88` de 2021–2026 y `35` fundacionales) | `123` | `200` | [`silver/registros-silver.csv`](silver/registros-silver.csv) |
| **5. Corpus congelado (`gold/`)** | Documentos finales evaluados a texto completo con PDF en `gold/pdfs/` *(Pendiente)* | `0` | `0` | [`gold/corpus-congelado.csv`](gold/corpus-congelado.csv) |

*(Comprobación de balance exacto: `775 - 220 = 555`; `555 - 232 = 323`; `323 - 200 = 123`.)*

---

## 2. Desglose de Descartes por Motivo

### Capa Bronze (`raw` → `bronze`: `220` duplicados + `232` descartes técnicos = `452` en `descartados-bronze.csv`)
| Motivo de Descarte (`rejection_reason`) | Cantidad |
| :--- | :---: |
| Duplicado (`duplicado_doi_match`: `138`, `duplicado_title_match`: `82`) | `220` |
| Sin acceso abierto (`no_open_access`) | `143` |
| Sin revista/venue verificable en exportación OpenAlex (`sin_revista_verificable`) | `57` |
| Conferencia o revista sin cuartil SJR Q1–Q3 (`sin_cuartil_SJR_Q1_Q3`) | `14` |
| No revisado por pares — preprints, repositorios, resúmenes (`no_revisado_por_pares`) | `12` |
| Fuera de cuartil permitido — revistas Q4 (`fuera_de_cuartil_Q4`) | `4` |
| Ventana temporal fuera de protocolo para cohorte 2021–2026 (`fuera_de_ventana_temporal`) | `1` |
| Idioma fuera de protocolo (`idioma_fuera_de_protocolo`) | `1` |

### Capa Silver (`bronze` → `silver`: `200` descartes temáticos en `descartados-silver.csv`)
| Código de Exclusión | Descripción | Cantidad |
| :--- | :--- | :---: |
| `EXC_ASTRO_NO_MORFOLOGIA` | Astrofísica sin clasificación morfológica de galaxias (photo-z, lentes, cúmulos SZ, espectros, estrellas, supernovas, etc.) | `94` |
| `EXC_USO_TANGENCIAL` | Usa un catálogo morfológico existente solo como covariable astrofísica sin evaluar modelos ni taxonomía | `61` |
| `EXC_RADIO_O_SIMULACION_PURA` | Solo radio-galaxias (FRI/FRII) o simulaciones puras sin vínculo con morfología óptica/NIR ni transferencia cross-domain | `24` |
| `EXC_FUERA_DOMINIO` | Fuera de astrofísica/galaxias (biología, medicina, materiales, ciencias marinas, asteroides, etc.) | `21` |

### Capa Gold (`silver` → `gold`: Pendiente)
| Motivo de Descarte en Texto Completo | Cantidad |
| :--- | :---: |
| Pendiente de evaluación a texto completo | `0` |

---

## 3. Distribución del Corpus Preseleccionado en Silver (`N = 123`)

- **Por prioridad:** `alta` = `63` | `media` = `60`
- **Por cohorte:** `antecedente_2021_2026` = `61` | `ambos` (`2021–2026` + bloque F) = `27` | `fundacional` (sin límite de año) = `35`
- **Por cuartil SJR/JCR:** `Q1` = `101` (82.1 %) | `Q2` = `21` (17.1 %) | `DOC_TECNICA_PR` (Zoobot JOSS) = `1` (0.8 %)
- **Por eje temático:**
  - `eje_2_zoobot_dl`: `56`
  - `eje_3_domain_shift`: `26`
  - `eje_1_taxonomia`: `21`
  - `eje_4_metricas_catalogos`: `10`
  - `fundacional`: `10`
- **Disponibilidad directa de PDF Open Access:** `116 / 123` ya cuentan con URL directa de PDF en [`silver/registros-silver.csv`](silver/registros-silver.csv). Ver listado ejecutivo agrupado en [`silver/resumen-silver.md`](silver/resumen-silver.md).
