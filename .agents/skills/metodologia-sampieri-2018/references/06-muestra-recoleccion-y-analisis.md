# Muestra, Recolección de Datos, Análisis Cuantitativo, Reporte y Protocolo (Cap. 8, 9, 10, 15 y 17)

Fuente: Hernández-Sampieri y Mendoza (2018) — **Cap. 8** (pp. 194–223), **Cap. 9** (pp. 224–309), **Cap. 10** (pp. 310–386), **Cap. 15** (pp. 570–608) y **Cap. 17** (pp. 676–704).

> **Nota sobre numeración 2018 vs. 2014:** En la edición 2018, el **Reporte de resultados** corresponde al **Cap. 15** (no al Cap. 11, que inicia la ruta cualitativa) y la **Propuesta, proyecto o protocolo** al **Cap. 17**.

---

## 1. Selección de la muestra (Cap. 8, pp. 194–223)

### Censo vs. muestra y proceso de selección (pp. 196–200)

- **Censo (p. 196):** incluye a *todos* los casos de la población o universo. Cuando el conjunto de datos (p. ej., un *test split* completo de un catálogo astronómico) es accesible y procesable íntegramente, trabajar con el censo del conjunto elimina el error de muestreo dentro de ese catálogo.
- **Muestra (p. 196):** subgrupo de la población sobre el cual se recolectan los datos; debe ser representativa si se pretende generalizar resultados.
- **Proceso de 5 pasos (Figura 8.2, p. 196):**
  1. Determinar la **unidad de muestreo y la unidad de análisis**.
  2. **Delimitar la población o universo**.
  3. Elegir la **estrategia de muestreo** (probabilística o no probabilística).
  4. Calcular el **tamaño de muestra** apropiado (si es probabilística).
  5. **Seleccionar** las unidades de muestreo/análisis.

### Unidad de muestreo vs. unidad de análisis y población (pp. 197–200)

- **Unidad de muestreo (p. 198):** el caso a seleccionar de la población que integra la muestra.
- **Unidad de análisis (p. 198):** la unidad de la cual se extraen finalmente los datos para el análisis estadístico. Frecuentemente coinciden (p. ej., cada imagen/registro de galaxia etiquetada), pero no siempre (p. ej., catálogo vs. galaxias).
- **Población o universo (pp. 198–199):** conjunto de todos los casos que concuerdan con determinadas especificaciones. Debe delimitarse rigurosamente en cuatro ejes: **contenido, lugar (o fuente/catálogo), tiempo y accesibilidad**, detallando explícitamente **criterios de inclusión y exclusión** (p. 199).
- **Tres errores a evitar al muestrear (p. 199):** (1) omitir casos que debían pertenecer a la población, (2) incluir casos ajenos a la población, y (3) seleccionar casos inelegibles (p. ej., imágenes corruptas o sin etiqueta morfológica válida).

### Muestreo probabilístico vs. no probabilístico (pp. 200–218)

| Tipo | Definición y modalidades | Ventajas y limitaciones |
|---|---|---|
| **Probabilístico** (pp. 200–215) | Todos los elementos tienen la misma probabilidad inicial de ser elegidos. Modalidades: **aleatorio simple (MAS)**, **estratificado** (proporcional o no proporcional; aumenta precisión asegurando representación de subgrupos/clases, p. 218), **por racimos/conglomerados** (multietápico) y selección **sistemática** ($1/K$). | Permite calcular el **error estándar** y generalizar estadísticamente a la población. Requiere marco muestral (listados, archivos, bases de datos, pp. 210–212). Parámetros estándar: confianza `95%` o `99%`, error máximo `5%` o `1%`, $p=q=0.50$ cuando no hay marco previo (pp. 203–205). Para $N > 99\,999$, el tamaño $n$ se estabiliza (p. 205). |
| **No probabilístico o dirigido** (pp. 200–202, 215–217) | La selección no depende de la probabilidad, sino de criterios definidos en el planteamiento y contexto (casos típicos, expertos, conveniencia, disponibilidad de catálogos). | No permite calcular error estándar ni generalizar probabilísticamente fuera de la muestra, pero es muy valioso cuando se requiere selección controlada de casos con características específicas (p. 215). **También pueden combinarse estrategias** (p. ej., selección dirigida de dominios/catálogos + muestreo probabilístico estratificado dentro de cada catálogo, p. 215). |

- **Tamaños mínimos sugeridos (Tablas 8.6 y 8.7, p. 214):** en estudios **transeccionales descriptivos o correlacionales**, mínimo `30 casos por grupo o segmento` del universo; para comparaciones inferenciales de grupos, `51` (una cola) o `64` (dos colas) por grupo.
- **Teorema del Límite Central (p. 215):** muestras de **100 o más casos** tienden a distribuciones normales, facilitando estadística inferencial.
- **Casos perdidos (p. 215):** si se anticipan pérdidas/rechazos, prever un incremento de `10–20%`.

---

## 2. Recolección de datos y medición cuantitativa (Cap. 9, pp. 224–309)

### Plan de recolección y concepto de medición (pp. 226–228)

Un plan de recolección responde cuatro preguntas (p. 226, Fig. 9.1): (1) *¿cuáles son las fuentes de los datos?*, (2) *¿dónde se localizan?*, (3) *¿a través de qué medio/método confiable, válido y objetivo se recabarán?*, y (4) *¿cómo se prepararán para el análisis (matriz de datos)?*.

- **Medición en ciencias físicas/naturales (p. 228):** asignar números, símbolos o valores a propiedades de objetos o eventos de acuerdo con reglas (Stevens, 1951).
- **Medición en ciencias sociales/humanas (p. 228):** vincular conceptos abstractos con indicadores empíricos mediante un plan explícito y organizado.

### Tres requisitos indispensables de todo instrumento o sistema de medición (pp. 228–241)

1. **Confiabilidad o fiabilidad (pp. 228–229, 239–240):** grado en que la aplicación repetida al mismo caso produce resultados consistentes y coherentes (coeficientes de `0` a `1`: estabilidad *test-retest*, formas alternas, mitades partidas, consistencia interna como $\alpha$ de Cronbach o KR-20/21; en pipelines computacionales, determinismo/reproducibilidad bajo semillas y pesos fijos).
2. **Validez (pp. 229–236):** grado en que el instrumento mide realmente la variable que pretende medir. La **validez total** integra cinco tipos de evidencia (p. 235):
   - **Validez de contenido (p. 230):** el instrumento refleja adecuadamente todo el dominio teórico y las dimensiones de la variable (p. ej., cubrir todas las clases morfológicas y dimensiones de desempeño).
   - **Validez de criterio (pp. 231–232):** comparación/correlación con un criterio externo estándar (*concurrente* en el presente —p. ej., etiquetas *ground truth* de expertos/Galaxy Zoo— o *predictiva* en el futuro).
   - **Validez de constructo (pp. 232–234):** las mediciones reflejan la estructura teórica del constructo y sus dimensiones (evaluada típicamente con análisis factorial o multivariado).
   - **Validez de expertos (*face validity*, p. 235):** juicio de especialistas calificados sobre si el instrumento mide la variable.
   - **Validez de comprensión (p. 235):** claridad de instrucciones/ítems (solo aplica cuando responden personas).
   > *Relación confiabilidad–validez (pp. 235–236, Fig. 9.4):* un instrumento puede ser confiable (consistente) sin ser válido (no acierta al blanco); **ambas se prueban, nunca se asumen**. Fórmula del error de medición: $X = t + e$ (p. 239).
3. **Objetividad (p. 238):** grado en que el instrumento es impermeable a sesgos y tendencias del investigador. Se refuerza mediante **estandarización estricta** en aplicación y calificación; los sistemas calibrados/automatizados son inherentemente más objetivos que los interpretativos. Confiabilidad, validez y objetividad son interdependientes (p. 238).

### Operacionalización, codificación y cuatro niveles de medición (pp. 241–250, 294–296)

- **Construcción/implementación de instrumentos (Fig. 9.8, pp. 241–242):** 12 fases que van desde redefiniciones fundamentales y revisión de literatura (Fases 1–3), decisión de usar/adaptar/crear instrumento y prueba piloto (Fases 4–7), hasta administración, preparación de matriz y análisis (Fases 8–12).
- **Tránsito de operacionalización (pp. 243–246):** `Variable → Dimensiones → Indicadores → Ítems/Categorías`. Las variables pueden ser **unidimensionales** (sencillas) o **multidimensionales** (compuestas por varias dimensiones e indicadores, Tabla 9.6, p. 246).
- **Codificación y valores perdidos (pp. 245–247, 294–296):** asignar códigos numéricos a cada categoría, documentarlos en un **libro de códigos** y definir códigos explícitos para valores perdidos o «no aplica». **Regla de calidad (p. 295):** lo adecuado es que los valores perdidos **no superen 5%** (más de `10%` indica problemas graves).

| Nivel de medición (pp. 247–250) | Propiedades | Operaciones válidas | Ejemplos |
|---|---|---|---|
| **1. Nominal** | Categorías mutuamente excluyentes sin orden ni jerarquía (dicotómicas o categóricas). | Clasificación, frecuencias, moda, chi-cuadrada. Sin aritmética. | Clase morfológica (E, S0, Sa, Sb, Irr), catálogo/dominio observacional. |
| **2. Ordinal** | Categorías con orden/jerarquía, pero sin distancias iguales garantizadas. | Ordenamiento, mediana, moda, Spearman/Kendall. | Niveles de confianza categorizados (bajo/medio/alto), secuencia morfológica ordenada por etapa. |
| **3. Por intervalos** | Orden + intervalos iguales constantes; **cero arbitrario** (no indica ausencia total). | Suma, resta, media, desviación estándar, pruebas paramétricas. | Escalas de actitud tratadas como intervalo, temperatura °C/°F. |
| **4. De razón** | Todas las de intervalo + **cero real y absoluto** (ausencia de la propiedad). | Todas las operaciones aritméticas, proporciones, tasas y pruebas paramétricas. | Exactitud (0–100%), F1-score, precisión, recall, tiempo de inferencia, conteo de galaxias. |

### Otros métodos cuantitativos de recolección más allá de cuestionarios (pp. 290–294)

Además de cuestionarios (pp. 250–273) y escalas de actitudes (pp. 273–288), Sampieri y Mendoza destacan **siete métodos cuantitativos clave** —tres de ellos centrales para tesis de computación y astroinformática—:
1. **Análisis del contenido cuantitativo (p. 290):** cuantificación objetiva y sistemática de mensajes/contenidos en categorías.
2. **Observación cuantitativa (pp. 290–291):** registro sistemático, válido y confiable de conductas o eventos observables.
3. **Pruebas estandarizadas e inventarios (p. 291).**
4. **Datos secundarios (pp. 291–292):** revisión y explotación sistemática de **registros públicos, archivos y bases de datos electrónicas** recolectadas previamente por otros investigadores o consorcios científicos *(aplica directamente a catálogos astronómicos abiertos como Galaxy Zoo, SDSS, DESI, Nair & Abraham, EFIGI, etc.)*.
5. **Análisis de indicadores, fórmulas y ecuaciones (pp. 292–293):** medición de variables multidimensionales mediante **indicadores calculados con ecuaciones o fórmulas matemáticas** *(aplica directamente a métricas de clasificación: Accuracy, Precision, Recall, Macro-F1, Weighted-F1, matriz de confusión, ECE/Brier score)*.
6. **Instrumentos mecánicos o electrónicos (p. 293):** aparatos calibrados de medición física/digital.
7. **Instrumentos y procedimientos específicos propios de cada disciplina (p. 293):** protocolos técnicos estandarizados del campo disciplinar *(p. ej., scripts reproducibles de evaluación de modelos de visión computacional)*.
*(Es válido y recomendable combinar varios métodos en un mismo estudio, p. 294).*

---

## 3. Análisis de datos cuantitativos (Cap. 10, pp. 310–386)

### Las ocho fases del proceso de análisis cuantitativo (pp. 312, 375)

1. **Fase 1:** Seleccionar software estadístico apropiado (SPSS®, Minitab®, Excel®, SAS®, PSPP; en ciencia de datos, equivalentes como Python/SciPy/pandas/R cumplen idéntica función sobre matrices de datos).
2. **Fase 2:** Ejecutar el programa.
3. **Fase 3:** Revisar y depurar la matriz de datos (codificación, valores perdidos, consistencia).
4. **Fase 4:** Evaluar confiabilidad y validez logradas por los instrumentos.
5. **Fase 5:** Explorar los datos y aplicar **estadística descriptiva por variable**.
6. **Fase 6:** Aplicar **estadística inferencial** para probar hipótesis y estimar parámetros *(solo si el alcance es correlacional/explicativo o hay hipótesis poblacionales)*.
7. **Fase 7:** Realizar análisis adicionales (pruebas complementarias o multivariadas).
8. **Fase 8:** Preparar los resultados (tablas, gráficas y comentarios claros sin duplicar datos, pp. 373–375).

### Estadística descriptiva — Fase 5 (pp. 327–338)

> **Regla clave para estudios descriptivos (p. 338):** «Si tu estudio tiene un alcance final exploratorio o descriptivo, aquí termina el análisis, pero si es correlacional o explicativo, sigues con la siguiente fase».

Herramientas descriptivas que deben interpretarse **en conjunto, no aisladamente** (p. 334):
- **Distribuciones de frecuencias (pp. 328–332):** frecuencias absolutas, porcentajes, **porcentajes válidos** (excluyendo perdidos) y **porcentajes acumulados**; presentación en tablas limpias e histogramas, gráficas de barras, circulares o polígonos de frecuencias.
- **Medidas de tendencia central (pp. 332–333):**
  - *Moda:* categoría o valor más frecuente (todos los niveles de medición).
  - *Mediana:* divide la distribución exactamente a la mitad (ordinal, intervalo, razón).
  - *Media ($\bar{X}$):* promedio aritmético (intervalo y razón).
- **Medidas de variabilidad o dispersión (pp. 334–335, 376):** *rango* (máximo − mínimo), *desviación estándar* y *varianza* (intervalo y razón).
- **Forma de la distribución (pp. 335–336):** *asimetría* (*skewness*: `0` simétrica, `>0` sesgo a la izquierda, `<0` sesgo a la derecha) y *curtosis* (`0` normal, `>0` picuda, `<0` plana).
- **Otras medidas descriptivas (pp. 337–338):** *puntuaciones $z$* (distancia a la media en desviaciones estándar), **razones** (cociente entre dos categorías) y **tasas** (eventos de una categoría sobre total de eventos posibles $\times 100$ o $1\,000$).

### Panorama rápido de estadística inferencial — Fase 6 (pp. 338–377, Tablas 10.23–10.24)

Usa estadígrafos muestrales para estimar parámetros poblacionales y probar hipótesis (niveles de significancia habituales $\alpha = 0.05$ y $\alpha = 0.01$, p. 376):
- **Pruebas paramétricas** (variables de intervalo/razón y distribución normal): correlación de **Pearson**, **regresión lineal**, **prueba $t$**, contraste de diferencia de proporciones, **ANOVA** unidireccional/factorial, ANCOVA (p. 377).
- **Pruebas no paramétricas** (variables nominales/ordinales o distribución no normal): **Chi-cuadrada ($\chi^2$)**, coeficientes para tablas cruzadas ($\phi$, $C$ de Pearson, $V$ de Cramer, Lambda, Gamma, Tau), correlaciones de **Spearman** y **Kendall**, **U de Mann-Whitney**, coeficiente **Eta** (pp. 374, 377).
- **Análisis multivariados (p. 373, Cap. 8 CRL):** regresión múltiple, MANOVA, análisis discriminante, *path analysis* y análisis de factores.

---

## 4. Propuesta/proyecto y reporte de resultados (Cap. 17 y Cap. 15)

### 4.1. La propuesta, proyecto o protocolo cuantitativo (Cap. 17, pp. 676–697)

- **Definición y tiempo verbal (p. 678):** articula el plan completo para ejecutar el estudio y convencer a evaluadores de su pertinencia y viabilidad. Se redacta en **tiempo presente y futuro** (*se evaluará, se describirá, la muestra será*), salvo la revisión de literatura previa.
- **Estructura estándar (Tabla 17.1, p. 680):**
  1. Portada, resumen (~200 palabras, p. 682) e índices.
  2. **Introducción:** planteamiento del problema (objetivos, preguntas, justificación, viabilidad), enfoque/disciplina, perspectiva teórica breve, hipótesis (si aplica) y variables con definiciones conceptuales y operacionales sucintas, alcances y limitaciones.
  3. **Antecedentes / revisión de la literatura** (marco teórico preliminar conciso; 5 funciones en p. 685; evitar listas inconexas de resúmenes; conectar teoría con método).
  4. **Método:** diseño específico, población y muestra, procedimientos (instrumentos, contexto, confiabilidad, validez, objetividad), plan de análisis de datos (vinculando cada análisis con cada pregunta/variable, p. 687), fortalezas, retos y limitaciones.
  5. Aspectos éticos, **programación de tiempos (cronograma balanceado, p. 688)**, recursos y presupuesto, equipo, estructura tentativa del reporte, referencias y apéndices.
- **Matriz de congruencia obligatoria (Figuras 17.1 y 17.2, pp. 681–682):** toda variable del planteamiento debe aparecer en el marco teórico, estar definida operacionalmente, medirse con los instrumentos descritos y corresponder con los análisis estadísticos planeados.

### 4.2. El reporte de resultados / tesis cuantitativa (Cap. 15, pp. 570–594)

- **Tiempo verbal:** tiempo **pasado** (Cap. 3, p. 51). Adaptar formato a usuarios, contexto académico y normas institucionales (Tabla 15.1, p. 573).
- **Apartados académicos estándar (pp. 575–592):**
  1. **Portada:** título breve e informativo (`12–20` palabras / `60–80` caracteres, sin abreviaturas ni sensacionalismo, p. 576).
  2. **Índices** (contenido, tablas, figuras).
  3. **Resumen** (`≤ 300–320` palabras en tesis; español e inglés, p. 577) y **palabras clave** (`3–6` términos, p. 578).
  4. **Cuerpo del documento:**
     - *Introducción* (antecedentes breves, planteamiento, contexto, variables, limitaciones).
     - *Revisión de la literatura / marco teórico*.
     - *Método cuantitativo:* contexto, universo/muestra, diseño, procedimientos, recolección/instrumentos con confiabilidad/validez/objetividad. **Nota clave para ingeniería y ciencias (p. 580):** suele agregarse el apartado **«Materiales»** (equipos, hardware, software, conjuntos de datos y tecnologías empleadas).
     - *Análisis y resultados:* orden lógico — (a) confiabilidad/validez, (b) estadística descriptiva por variable, (c) inferencial si aplica — **sin incluir conclusiones ni implicaciones todavía** (p. 582). Tablas y figuras numeradas en estilo editorial único (en APA solo existen *tablas* y *figuras*, p. 582), sin repetir los mismos datos en tabla y gráfica.
     - *Discusión (conclusiones, recomendaciones e implicaciones, pp. 589–591):* responder preguntas/objetivos, contrastar hallazgos con el marco teórico, reconocer honestamente limitaciones, evaluar generalización y proponer futuras líneas.
  5. **Referencias** (solo fuentes citadas, en estilo único sin mezclar: APA, Vancouver, IEEE, etc., p. 593) y **Apéndices** (scripts, tablas extensas, instrumentos).
- **Regla de los espejos — congruencia integral (Figura 15.2, pp. 591–592):** Introducción, Marco Teórico, Método, Resultados y Discusión deben reflejar exactamente las mismas variables, objetivos y preguntas de principio a fin.
