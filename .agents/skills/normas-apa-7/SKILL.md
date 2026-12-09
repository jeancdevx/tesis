---
name: normas-apa-7
description: >-
  Guía normativa oficial de Normas APA 7ma edición extraída de docs/sources/Guia-Normas-APA-7ma-edicion.pdf.
  Usar al redactar, formatear, revisar o corregir cualquier sección, cita, referencia bibliográfica,
  tabla, figura o encabezado del proyecto de investigación y tesis.
---

# Normas APA — 7.ª Edición (Guía Operativa)

Fuente primaria procesada al 100 %: `docs/sources/Guia-Normas-APA-7ma-edicion.pdf` (57 páginas, basada en *Publication Manual of the American Psychological Association*, 7.ª ed., 2020), complementada con convenciones estándar APA 7 en español y notas prácticas para literatura científica de ingeniería y astronomía.

> **Nota sobre adaptaciones institucionales:** Si el reglamento de tesis de la universidad establece una excepción local (por ejemplo, texto justificado o formato propio de portada), prevalece el reglamento institucional para esos puntos y APA 7 para todo lo demás.

---

## 1. Reglas Obligatorias Rápidas

### Formato General de Página y Tipografía
- **Papel:** Tamaño Carta — `21.59 cm × 27.94 cm` (`8.5 × 11 pulgadas`).
- **Márgenes:** `2.54 cm` (`1 pulgada`) en los cuatro lados (superior, inferior, izquierdo y derecho).
- **Fuentes permitidas** (usar la misma fuente y tamaño en todo el documento, incluidos encabezados y títulos):
  - *Sin serifas:* Calibri `11 pt`, Arial `11 pt`, Lucida Sans Unicode `10 pt`.
  - *Con serifas:* Times New Roman `12 pt`, Georgia `11 pt`, Computer Modern `10 pt` (predeterminada en LaTeX).
  - *Excepciones:* texto dentro de figuras (sin serifa `8–14 pt`), código fuente (monoespaciada: Lucida Console `10 pt` o Courier New `10 pt`), notas al pie de página (fuente ligeramente menor, ej. `10 pt` con interlineado sencillo).
- **Interlineado:** Doble espacio (`2.0`) en todo el documento (resumen, cuerpo, citas en bloque, títulos, lista de referencias), **sin** espacio adicional antes o después de párrafos ni saltos de línea extra.
  - *Excepciones:* línea doble en blanco extra en portada (entre título y autor, y antes de nota del autor); cuerpo de tablas y texto en figuras (`1.0`, `1.5` o `2.0`); notas al pie (`1.0`); ecuaciones matemáticas (`3.0` o `4.0` si mejora legibilidad).
- **Alineación:** Izquierda (margen derecho irregular, sin justificar) y sin guiones automáticos de separación silábica.
- **Sangría:** Primera línea de cada párrafo a `1.27 cm` (`½ pulgada`). **Excepciones sin sangría inicial:** resumen/abstract (primer párrafo), títulos niveles 1–3, rótulos/títulos/notas de tablas y figuras, y portada (centrada). La lista de referencias lleva **sangría francesa** de `1.27 cm`.
- **Encabezado:**
  - *Trabajo de estudiante:* solo número de página en la esquina superior derecha (desde la portada = pág. `1`).
  - *Trabajo profesional:* título corto (*running head*) en `MAYÚSCULAS` alineado a la izquierda (máx. 50 caracteres, **sin** la etiqueta "Titulillo"/"Running head") + número de página a la derecha en todas las páginas.

### Los 5 Niveles de Títulos y Subtítulos
Usar consecutivamente (sin saltar niveles), mismo tamaño de fuente que el cuerpo, interlineado doble, **sin numerar con números ni letras** (salvo requerimiento institucional) y evitando dejar un único subtítulo bajo un nivel.

| Nivel | Alineación | Estilo | Sangría y Puntuación | Inicio del Texto |
| :--- | :--- | :--- | :--- | :--- |
| **Nivel 1** | Centrado | **Negrita**, Capitalización de Títulos | Sin sangría, sin punto final | Nuevo párrafo |
| **Nivel 2** | Izquierda | **Negrita**, Capitalización de Títulos | Sin sangría, sin punto final | Nuevo párrafo |
| **Nivel 3** | Izquierda | ***Negrita y cursiva***, Capitalización de Títulos | Sin sangría, sin punto final | Nuevo párrafo |
| **Nivel 4** | Izquierda | **Negrita**, Capitalización de Títulos | Sangría `1.27 cm`, **con punto final.** | En la misma línea |
| **Nivel 5** | Izquierda | ***Negrita y cursiva***, Capitalización de Títulos | Sangría `1.27 cm`, **con punto final.** | En la misma línea |

### Reglas Esenciales de Citas (Sistema Autor-Fecha)
- **Correspondencia 1:1:** Todo trabajo citado en el texto debe estar en Referencias y viceversa (excepción: comunicaciones personales, citas de entrevistados propios y menciones generales de sitios/revistas).
- **Número de autores en citas:**
  - `1 autor`: `(Berrío, 2019)` / `Berrío (2019)`.
  - `2 autores`: `(Ayala y Masiero, 2010)` / `Ayala y Masiero (2010)` (en español usar `y`; en textos en inglés `&` en paréntesis y `and` en narrativa).
  - `3 o más autores`: **`et al.` desde la primera cita** — `(Sánchez et al., 2020)` / `Sánchez et al. (2020)`.
- **Cita textual corta (< 40 palabras):** Inmersa en el texto, `"entre comillas dobles"`, sin cursiva, con página `(p. 87)` o `(pp. 30–31)`. El punto final va **después** del paréntesis.
- **Cita textual larga / en bloque (≥ 40 palabras):** Párrafo aparte, sangría izquierda de `1.27 cm` en todo el bloque, sin comillas, sin cursiva, interlineado doble. El punto final va **antes** del paréntesis `(Autor, año, p. X)`.
- **Parafraseo:** Obligatorio citar autor y año; la página es recomendada pero opcional. No repetir la cita en cada oración dentro de un mismo párrafo si queda claro que sigue siendo la misma fuente.
- **Citas secundarias:** Usar solo si no existe acceso a la obra original; incluir el año de la obra primaria si se conoce: `(Ayala, 1983, como se citó en Sánchez, 2009)`. Solo la fuente secundaria va en Referencias.

### Reglas Esenciales de Referencias
- **Orden y formato:** Página nueva titulada **Referencias** (centrada, negrita), interlineado doble, orden alfabético por primer apellido, **sangría francesa de `1.27 cm`**.
- **Autores (actualización 7.ª ed.):**
  - Hasta **20 autores**: listar todos (`Apellido, N., Apellido2, N. y Apellido20, N.`).
  - **21 o más autores**: primeros 19 autores, `, ...` (elipsis **sin** la conjunción `y`), y el último autor.
- **Editorial y ubicación:** Se **omite** la ciudad y el país de la editorial en libros.
- **DOI y URL:** Usar formato hipervínculo `https://doi.org/10.xxxx/...` o `https://...` directamente, **sin** "Recuperado de" (salvo fuentes cuyo contenido cambia sin archivo permanente, como diccionarios en línea), **sin** punto final tras la URL/DOI y sin insertar saltos de línea manuales.

### Reglas Esenciales de Tablas y Figuras
- **Encabezado superior (ambas):** `**Tabla 1**` / `**Figura 1**` en negrita (alineado a la izquierda, sin sangría); en la línea siguiente (doble espacio), *Título breve y descriptivo en cursiva*.
- **Bordes en tablas:** Solo líneas horizontales (superior, bajo encabezados, sobre totales si hay, e inferior). **Nunca** bordes verticales ni cuadrícula celda por celda.
- **Citación en el texto:** Siempre por su número (`Tabla 1`, `Figura 2`), nunca por posición ("la tabla siguiente") ni página.
- **Autoría propia:** En APA 7 no se escribe "Fuente: elaboración propia"; todo elemento sin atribución de derechos se asume propio. Si se adapta o reproduce de terceros, agregar `Nota. Adaptado de...` (o `Tomado de...`) e incluir la entrada en Referencias.

---

## 2. Checklist de Verificación APA 7 antes de Cerrar una Sección

- [ ] **Jerarquía de títulos:** Niveles usados de forma consecutiva (1 → 2 → 3 → 4 → 5), con formato exacto y sin dejar un único subtítulo aislado.
- [ ] **Párrafos y tipografía:** Interlineado doble, alineación izquierda (o justificación solo si la universidad lo exige), sangría `1.27 cm` en primera línea, fuente uniforme.
- [ ] **Citas textuales:** Menos de 40 palabras con comillas y punto *después* del paréntesis; 40 o más palabras en bloque sangrado `1.27 cm`, sin comillas y punto *antes* del paréntesis; todas con número de página o párrafo (`párr.`).
- [ ] **Regla de `et al.`:** Aplicada desde la primera cita para 3 o más autores; sin cursiva en `et al.` y con punto solo tras `al.` (`et al.`).
- [ ] **Autores corporativos:** Nombre completo + acrónimo entre corchetes/paréntesis en la primera mención; abreviatura en menciones posteriores.
- [ ] **Integridad citas ↔ referencias:** Cada cita del texto tiene su entrada exacta en Referencias (salvo comunicaciones personales) y no existen entradas huérfanas.
- [ ] **Referencias APA 7:** Sangría francesa `1.27 cm`, orden alfabético estricto, sin ciudad de editorial, hasta 20 autores completos, DOI en formato `https://doi.org/...`, sin "Recuperado de" innecesario.
- [ ] **Tablas y figuras:** Numeración correlativa en negrita, título en cursiva debajo, citadas por número en el texto antes de aparecer, sin bordes verticales en tablas y con `Nota.` de atribución solo cuando provienen de terceros o requieren aclaración.

---

## 3. Navegación a Referencias Detalladas

Consulta el archivo correspondiente en `references/` para ver plantillas completas, casos especiales y ejemplos fieles al PDF de 57 páginas:

| Archivo | Contenido Detallado | Páginas del PDF Cubiertas |
| :--- | :--- | :--- |
| [01-formato-y-estructura.md](references/01-formato-y-estructura.md) | Actualizaciones 6.ª vs 7.ª ed., orden de páginas, portadas (estudiante/profesional), título/autores/afiliación/nota del autor, resumen/abstract, cuerpo (IMRyD), notas al pie/final, apéndices, papel, márgenes, fuentes, encabezados/*running head*, 5 niveles de títulos, interlineado, alineación, sangrías y comparativa con otras normas (Chicago, MLA, Vancouver, ICONTEC, Harvard). | pp. 1–17, 23–33, 55–57 |
| [02-tablas-y-figuras.md](references/02-tablas-y-figuras.md) | Componentes, bordes, tipografía, ubicación, tablas largas/anchas, tipos de notas (generales, específicas, probabilidad), figuras y leyendas, citación en texto, derechos de autor/adaptación, elaboración propia, tablas/figuras en apéndices y pautas para gráficos de ingeniería/astronomía. | pp. 17–25 |
| [03-citas.md](references/03-citas.md) | Sistema Autor-Fecha, citas narrativas vs parentéticas, 5 formas válidas, número de autores (1, 2, 3+ con `et al.`), autores corporativos, mismo autor/mismo año (`a, b`), obras sin autor/fecha, citas secundarias, comunicaciones personales, paráfrasis (simple, larga, múltiple), citas directas cortas (<40) y largas/en bloque (≥40), fuentes sin paginación y tabla de abreviaturas en español. | pp. 34–45 |
| [04-referencias.md](references/04-referencias.md) | Exclusiones, formato y sangría francesa, 4 elementos básicos, información incompleta, orden alfabético, reglas de hasta 20 / más de 20 autores, DOI/URL, rangos de página, **los 24 tipos de fuentes del PDF** con plantillas y ejemplos exactos, y guía complementaria para ingeniería/astronomía (arXiv, software/GitHub, datasets/Zenodo, congresos IEEE/SPIE, normas técnicas). | pp. 45–54 (+ guía científica) |
