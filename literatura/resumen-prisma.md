# Resumen de Flujo y Trazabilidad (Raw → Bronze → Silver → Gold)

<!-- Actualizar este conteo al cerrar cada iteración del pipeline para mantener trazabilidad tipo PRISMA. -->

## 1. Conteo Global por Capa

| Etapa / Capa | Descripción | Registros | Descartados en Etapa | Fuente de Verificación |
| :--- | :--- | :---: | :---: | :--- |
| **1. Identificación (`raw/`)** | Total de registros recuperados en todas las bases de datos | `0` | — | `registro-busquedas.md` |
| **2. Deduplicación (`bronze/`)** | Registros únicos tras eliminar duplicados por DOI/título | `0` | `0` | `bronze/registros-deduplicados.csv` |
| **3. Elegibilidad técnica (`bronze/`)** | Registros revisados por pares + Q1–Q3 + Open Access | `0` | `0` | `bronze/registros-bronze.csv` |
| **4. Cribado título/abstract (`silver/`)** | Registros pertinentes tras lectura de título y resumen | `0` | `0` | `silver/registros-silver.csv` |
| **5. Corpus congelado (`gold/`)** | Documentos finales evaluados a texto completo con PDF en `gold/pdfs/` | `0` | `0` | `gold/corpus-congelado.csv` |

## 2. Desglose de Descartes por Motivo

### Capa Bronze (`raw` → `bronze`)
| Motivo de Descarte | Cantidad |
| :--- | :---: |
| Duplicado (DOI o título idéntico) | `0` |
| No revisado por pares (preprint sin revista, literatura gris, editorial, etc.) | `0` |
| Fuera de cuartil permitido (Q4 o sin cuartil SJR/JCR) | `0` |
| Sin acceso abierto (*Closed Access* / PDF no accesible) | `0` |
| Idioma o ventana temporal fuera de protocolo | `0` |

### Capa Silver (`bronze` → `silver`)
| Motivo de Descarte | Cantidad |
| :--- | :---: |
| Fuera de dominio temático (no trata morfología de galaxias / Hubble / IA) | `0` |
| Sin relación con imágenes observacionales o evaluación de modelos | `0` |
| Otro motivo temático (especificado en `descartados-silver.csv`) | `0` |

### Capa Gold (`silver` → `gold`)
| Motivo de Descarte en Texto Completo | Cantidad |
| :--- | :---: |
| Texto completo no aporta evidencia/metodología utilizable | `0` |
| Versión superada o solapada por otro estudio del mismo grupo | `0` |
| Otro motivo | `0` |
