## 7. ANEXOS

### Anexo 1. Instrumentos de recolección de datos

Debido a la naturaleza cuantitativa computacional del estudio, la recolección de datos no emplea cuestionarios ni encuestas, sino instrumentos estandarizados de armonización taxonómica y registro automatizado de evaluación descritos en la sección 4.5. A continuación se presentan los dos formatos instrumentales operativos: el **Libro de Códigos de Armonización Taxonómica Hubble–de Vaucouleurs / T-Type** (Tabla A1) y la **Ficha Técnica Estandarizada de Registro de Evaluación Computacional** (Tabla A2).

**Tabla A1**

*Libro de códigos de armonización taxonómica Hubble–de Vaucouleurs / T-Type*

| Código macro (4 clases) | Etiqueta macro | Código detallado (6 subtipos) | Etiqueta detallada | Rango T-Type RC3 / NA10 / MaNGA | Tipos morfológicos incluidos |
| :---: | :--- | :---: | :--- | :--- | :--- |
| `0` | Elíptica (`E`) | `0` | `E` | `T ≤ −4` | `cE`, `E`, `E+`, `cD` |
| `1` | Lenticular (`S0`) | `1` | `S0` | `−3 ≤ T ≤ 0` | `S0-`, `S0°`, `S0+`, `S0/a` |
| `2` | Espiral (`Sp`) | `2` | `Sa–Sab` | `1 ≤ T ≤ 2` | `Sa`, `Sab` |
| `2` | Espiral (`Sp`) | `3` | `Sb–Sbc` | `3 ≤ T ≤ 4` | `Sb`, `Sbc` |
| `2` | Espiral (`Sp`) | `4` | `Sc–Scd` | `5 ≤ T ≤ 6` | `Sc`, `Scd` |
| `2` / `3` | Espiral tardía / Irregular (`Sp` / `Irr`) | `5` | `Sd–Sm–Irr` | `7 ≤ T ≤ 11` | `Sd`, `Sdm`, `Sm` (macro `Sp` en `7 ≤ T ≤ 9`); `Im`, `cI`, `Irr` (macro `Irr` en `T ≥ 10`) |

*Nota.* Mapeo determinístico basado en la escala estándar RC3 (de Vaucouleurs et al., 1991) y su correspondencia operativa con Nair y Abraham (2010, Tabla 1, p. 16), Baillard et al. (2011, Tabla 1, pp. 3–4), Cavanagh et al. (2023) y Vázquez-Mata et al. (2025). Los códigos indeterminados (`T = 99` o `S*`) se excluyen en la fase de depuración muestral.

**Tabla A2**

*Ficha técnica estandarizada de registro de evaluación computacional (esquema maestro de salida)*

| Campo registrado | Tipo de dato | Descripción operativa | Objetivo vinculado |
| :--- | :--- | :--- | :---: |
| `run_id` / `seed` | Texto / Entero | Identificador único de corrida y semilla aleatoria fija (`1..5`) | Reproducibilidad |
| `zoobot_checkpoint` | Texto | Identificador exacto y hash de pesos abiertos congelados de Zoobot | Reproducibilidad |
| `source_domain` / `target_domain` | Nominal | Dominio de calibración (`SDSS`, `DESI`, `HSC-SSP`) y dominio evaluado | OE1–OE5 |
| `eval_mode` | Nominal | Modalidad de inferencia (`in_domain` o `cross_domain`) | OE1–OE3 |
| `granularity` | Nominal | Nivel taxonómico (`macro_4`, `subtipos_6`, `ttype_continuo`) | OE1–OE4 |
| `n_test` | Entero | Tamaño efectivo de la partición de prueba libre de fuga de datos | OE1–OE5 |
| `accuracy`, `macro_f1`, `precision_macro`, `recall_macro` | Numérico `[0, 1]` | Métricas globales de desempeño discriminativo | OE1, OE2 |
| `mae_ttype`, `rmse_ttype` | Numérico `≥ 0` | Error absoluto medio y cuadrático medio en unidades T-Type | OE1, OE2 |
| `domain_gap_acc`, `domain_gap_f1`, `domain_gap_mae` | Numérico (intervalo) | Diferencia entre línea base *in-domain* y desempeño *cross-domain* | OE3 |
| `confusion_matrix_norm` / `per_class_f1` | Matriz / JSON | Matriz de confusión normalizada por fila y `F1_c`, `R_c` por clase | OE4 |
| `ece_10bins`, `brier_score` | Numérico `[0, 1]` | Error esperado de calibración (`B = 10`) y puntaje de Brier multiclase | OE5 |

*Nota.* Formato de registro tabular automatizado generado por el *pipeline* de evaluación en Python y almacenado en formato abierto (`CSV`/`JSON`) para auditoría completa.
