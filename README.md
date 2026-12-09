# Proyecto de Investigación — Tesis (UPAO · Ingeniería de Computación y Sistemas)

Repositorio de planificación y construcción del **Proyecto de Investigación** (etapa previa a Tesis I) para la **Universidad Privada Antenor Orrego (UPAO) — Facultad de Ingeniería — Programa de Estudio de Ingeniería de Computación y Sistemas**.

> **Estado actual:** **Fase 0 y Fase 1 completadas.** La literatura blanca está congelada en `literatura/gold/` (**`67` fuentes verificadas**: `64` PDFs revisados por pares — `58` Q1, `5` Q2 y `1` doc. técnica arbitrada de Zoobot en JOSS — más `3` obras clásicas fundacionales en libro/capítulo bajo Vía Complementaria PRISMA 2020: Hubble 1936, de Vaucouleurs 1959 y RC3 1991, con `67` fichas, matriz de estado del arte y `referencias.bib`). **Ninguna sección del proyecto en `proyecto-investigacion/` ha sido redactada todavía**; el repositorio está listo para iniciar la **Fase 2 (redacción del Proyecto de Investigación)**.

---

## 1. Marco Base del Proyecto (Definido para la Planificación)

- **Tema central:** Clasificación morfológica de galaxias basada en la taxonomía de Hubble (Hubble–de Vaucouleurs / T-Type), evaluando si varía el desempeño del modelo de pesos abiertos **Zoobot** al aplicarse a diferentes dominios observacionales (distintos catálogos de imágenes de galaxias).
- **Naturaleza metodológica:** Investigación **aplicada**, **enfoque cuantitativo**, **alcance descriptivo**, **diseño no experimental** (transeccional descriptivo con comparaciones entre dominios observacionales).
- **Adscripción oficial (RR N° 1499-2025-R-UPAO, 4 de julio de 2025):**
  - **Línea de investigación (Línea 03):** `Robótica, automatización avanzada y sistemas inteligentes`
  - **Sublínea de investigación:** `Inteligencia artificial`
  - **Clasificación OCDE:** Ciencias naturales → Informática y ciencias de la información → Ciencias de la información
- **Norma de citación y referencias:** Normas APA 7.ª edición (en español).

---

## 2. Arquitectura de Carpetas del Repositorio

```text
tesis/
├── .agents/
│   └── skills/                           # Skills especializadas del proyecto (descubrimiento automático)
│       ├── normas-apa-7/                 # Normas APA 7.ª edición (57 págs. indexadas)
│       ├── metodologia-sampieri-2018/    # Hernández-Sampieri & Mendoza (2018) (753 págs. + buscador)
│       └── lineas-investigacion-upao/    # RR N° 1499-2025-R-UPAO (14 págs., 10 líneas / 74 sublíneas)
│
├── docs/                                 # Fuentes originales oficiales (solo lectura / archivo maestro)
│   ├── sources/                          # PDFs oficiales (APA 7, Sampieri 2018, RR 1499-2025 UPAO)
│   └── templates/                        # Plantilla Word oficial (.docx) de la Facultad de Ingeniería
│
├── proyecto-investigacion/               # Mapeo 1:1 del formato .docx en archivos .md vacíos para redactar
│   ├── INDICE-MAPA-PLANTILLA.md          # Checklist y mapa maestro 1:1 (37 secciones)
│   ├── 00-preliminares/                  # Carátula e Índice de contenidos
│   ├── 01-generalidades/                 # I. Generalidades (puntos 1 a 8)
│   └── 02-plan-de-investigacion/         # II. Plan de Investigación (capítulos 1 a 7)
│       ├── 01-planteamiento-del-estudio/ # 1.1 a 1.5
│       ├── 02-marco-teorico/             # 2.1 a 2.4
│       ├── 03-hipotesis-y-variables/     # 3.1 a 3.4 (incluye tablas vacías 1 y 2)
│       ├── 04-marco-metodologico/        # 4.1 a 4.7
│       ├── 05-aspectos-administrativos/  # 5.1 a 5.4 (cronograma, recursos, presupuesto, financiación)
│       ├── 06-referencias-bibliograficas/# 6. Referencias bibliográficas (APA 7)
│       └── 07-anexos/                    # 7. Anexos 1 y 2
│
├── literatura/                           # Data Lake de Literatura Blanca (Arquitectura Medallón — Fase 1)
│   ├── README.md                         # Arquitectura raw → bronze → silver → gold y reglas de calidad
│   ├── protocolo-busqueda.md             # Protocolo: bases de datos, ejes, peer-reviewed, Q1–Q3, Open Access
│   ├── cadenas-busqueda.md               # Queries exactas en OpenAlex, WoS, NASA ADS, IEEE Xplore y ScienceDirect
│   ├── registro-busquedas.md             # Bitácora de queries exactas (Q01–Q19; 775 registros) enlazadas a raw/
│   ├── resumen-prisma.md                 # Conteo consolidado y trazabilidad de descartes por capa
│   ├── raw/                              # Volcados crudos inmutables de las 5 bases activas (openalex, wos, nasa-ads, ieee, otras-fuentes [ScienceDirect]; scopus sin uso, reemplazada por OpenAlex)
│   ├── bronze/                           # Deduplicación + filtros objetivos (peer-reviewed, Q1–Q3, Open Access)
│   ├── silver/                           # Cribado intelectual por título y abstract
│   └── gold/                             # ÚNICA capa con PDFs finales (corpus congelado + fichas + matriz + referencias.bib)
│
└── diseno-y-recursos/                    # Soporte metodológico para fases posteriores
    ├── matriz-consistencia/              # Borrador de trabajo de matriz de consistencia
    ├── instrumentos/                     # Fichas/protocolos de registro e instrumentos
    └── catalogos-y-protocolo/            # Especificación de catálogos astronómicos y protocolo de evaluación
```

---

## 3. Skills del Proyecto Disponibles

| Skill | Ubicación | Fuente Base | Uso Principal |
| :--- | :--- | :--- | :--- |
| **`normas-apa-7`** | [`.agents/skills/normas-apa-7/SKILL.md`](.agents/skills/normas-apa-7/SKILL.md) | `Guia-Normas-APA-7ma-edicion.pdf` (57 págs.) | Formato general, niveles de títulos, citas, 24+ tipos de referencias, tablas y figuras en APA 7. |
| **`metodologia-sampieri-2018`** | [`.agents/skills/metodologia-sampieri-2018/SKILL.md`](.agents/skills/metodologia-sampieri-2018/SKILL.md) | `METODOLOGIA-DE-LA-INVESTIGACION-Sampieri-Mendoza-2018.pdf` (753 págs.) | Fundamento metodológico oficial (ruta cuantitativa, alcance descriptivo, hipótesis/variables, diseño no experimental transeccional descriptivo, muestra, medición y análisis) + script `scripts/buscar_sampieri.py` para citas textuales con página exacta. |
| **`lineas-investigacion-upao`** | [`.agents/skills/lineas-investigacion-upao/SKILL.md`](.agents/skills/lineas-investigacion-upao/SKILL.md) | `RR 1499.2025 Actualización de Líneas de Investigación institucionales VIN- 4  julio.pdf` (14 págs.) | Validación literal de la Línea 03, Sublínea *Inteligencia artificial*, clasificación OCDE, PEDN 2050, PDR 2023–2033 y resoluciones vigentes. |

---

## 4. Hoja de Ruta Sugerida

1. **Fase 0 — Configuración y Estructura *(Completada)*:** Mapeo 1:1 del formato `.docx`, creación de las 3 skills normativas/metodológicas y definición de la estructura de carpetas.
2. **Fase 1 — Revisión de Literatura Blanca *(Completada — Corpus Gold congelado `64 PDFs + 3 Clásicos = 67`)*:** Ejecutado el pipeline Medallón completo bajo PRISMA 2020 en `literatura/` (Track A: `775 raw → 555 únicos → 325 bronze → 125 silver → 115 PDFs leídos → 64 PDFs congelados en gold/`; Track B: `3` libros/capítulos clásicos fundacionales, con `67` fichas, `matriz-estado-del-arte.md`, `referencias.bib` y `resumen-prisma.md`).
3. **Fase 2 — Redacción del Proyecto de Investigación *(Siguiente paso)*:** Completar progresivamente `00-preliminares/`, `01-generalidades/` y `02-plan-de-investigacion/` sustentándose exclusivamente en el corpus congelado de `literatura/gold/` y aplicando las tres skills (`metodologia-sampieri-2018`, `normas-apa-7`, `lineas-investigacion-upao`), actualizando [`proyecto-investigacion/INDICE-MAPA-PLANTILLA.md`](proyecto-investigacion/INDICE-MAPA-PLANTILLA.md).
4. **Fase 3 — Ensamblaje y Revisión Final:** Transferir el contenido validado al entregable Word oficial (`1. Formato de proyecto de tesis - Ingeniería.docx`), verificando corrección de carátula, formato A3 horizontal de la Matriz de consistencia, consistencia APA 7 y tabla de contenidos automática.
