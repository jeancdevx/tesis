# Matriz de Consistencia (Copia de Trabajo Sincronizada)

> **Estado:** Sincronizada 1:1 con [`proyecto-investigacion/02-plan-de-investigacion/03-hipotesis-y-variables/3.4-matriz-de-consistencia.md`](../../proyecto-investigacion/02-plan-de-investigacion/03-hipotesis-y-variables/3.4-matriz-de-consistencia.md) (Tabla 3).

- **Título:** Desempeño del modelo Zoobot en la clasificación morfológica de galaxias según la taxonomía Hubble–de Vaucouleurs bajo diferentes dominios observacionales
- **Problema central ↔ Objetivo general:** Evaluar la variación del desempeño del modelo de pesos abiertos Zoobot en la clasificación morfológica de galaxias según la taxonomía Hubble–de Vaucouleurs bajo los dominios observacionales SDSS, DESI Legacy Imaging Surveys y HSC-SSP.
- **Trazabilidad 1:1 (`PE1–PE5` ↔ `OE1–OE5`):**
  - `PE1 ↔ OE1`: Desempeño base *in-domain* en SDSS (4 clases macro + escala detallada T-Type).
  - `PE2 ↔ OE2`: Desempeño *cross-domain* sin reentrenamiento en DESI Legacy Imaging Surveys y HSC-SSP.
  - `PE3 ↔ OE3`: Cuantificación de la brecha de dominio (*domain gap*: *in-domain* vs. *cross-domain*) en DESI y HSC-SSP.
  - `PE4 ↔ OE4`: Patrón de confusión y degradación por categoría morfológica entre los tres dominios.
  - `PE5 ↔ OE5`: Comparación descriptiva de la calibración probabilística (`ECE` y puntaje de Brier) entre los tres dominios.
- **Hipótesis:** No aplica (alcance descriptivo no pronóstico; Hernández-Sampieri y Mendoza, 2018, Tabla 6.2, p. 124).
- **Variables (sin etiquetas causales):**
  1. *Dominio observacional* (`SDSS`, `DESI Legacy Imaging Surveys`, `HSC-SSP`; profundidad, *seeing*/PSF, escala de píxel).
  2. *Desempeño del modelo Zoobot en la clasificación morfológica Hubble–de Vaucouleurs* (discriminación macro, escala T-Type, brecha *domain gap*, confusión por clase, calibración `ECE`/Brier).
- **Metodología:** Enfoque cuantitativo · Investigación aplicada de alcance descriptivo · Diseño no experimental transeccional descriptivo.
