# Variables y tipos de medición

En el curso de R, la lección de "Objetos" explicaba que casi todo en R es un objeto (vectores, data frames, factores, funciones), y que cada objeto tiene un tipo que determina qué operaciones se pueden hacer con él. jamovi no tiene objetos ni funciones: trabaja con un único tipo de "contenedor", la hoja de datos, y lo que sí es crítico entender es cómo jamovi clasifica cada **columna** de esa hoja. Esta lección es el equivalente jamovi de esa lección de objetos.

## Dos clasificaciones distintas por columna

Cada columna (variable) de la hoja de datos de jamovi tiene, al mismo tiempo, dos propiedades independientes:

1. Un **tipo de dato**, que describe cómo se almacena el valor.
2. Un **tipo de medición**, que describe cómo debe interpretarse estadísticamente esa variable.

Esto es parecido a la distinción que se hacía en R entre `typeof()`/`mode()` (cómo se almacena) y `class()` (cómo se comporta): en jamovi la misma idea existe, pero simplificada a dos propiedades visibles directamente en la hoja de datos.

### Tipos de dato

Solo existen tres:

- **Integer** — números enteros.
- **Decimal** — números con decimales.
- **Text** — texto.

### Tipos de medición

Existen cuatro, y cada uno tiene un símbolo distinto que aparece en el encabezado de la columna:

- **Nominal** — categorías sin orden (por ejemplo, `genero`: Femenino / Masculino).
- **Ordinal** — categorías con un orden inherente (por ejemplo, `motivacion`: Baja / Media / Alta).
- **Continuous** — valores numéricos de escala de intervalo o razón, sobre los que tiene sentido calcular una media (por ejemplo, `nota_final`). Es el equivalente de `Scale` en SPSS.
- **ID** — identificadores que casi nunca se quieren analizar (por ejemplo, el número de carnet o el nombre de una persona). Es un tipo de medición propio de jamovi que no existe en SPSS ni tiene un equivalente directo en R: sirve para que jamovi no tenga que mantener internamente una lista de "niveles" para esa columna, lo cual mejora el rendimiento en bases de datos grandes.

No todas las combinaciones de tipo de dato y tipo de medición tienen sentido (por ejemplo, `Text` + `Continuous` no existe), y jamovi simplemente no ofrece las combinaciones que no aplican.

## Cómo jamovi asigna el tipo automáticamente

Cuando se abre un archivo de datos, o cuando se empieza a escribir valores en una columna vacía, jamovi intenta adivinar el tipo de dato y el tipo de medición según lo que ve:

- Si una columna solo tiene números enteros con pocos valores distintos, jamovi suele asignarle `Integer` + `Nominal` (por ejemplo, un código de grupo: 1, 2, 3).
- Si una columna tiene muchos valores numéricos distintos, jamovi tiende a asignarle `Continuous`.
- Si una columna tiene texto, jamovi le asigna `Text` + `Nominal`.

Esta detección automática **no siempre acierta**, igual que `readr` en R no siempre adivina bien el tipo de una columna al leer un CSV (ver la lección de lectura de datos del curso de R, donde se explicaba `col_types` y `guess_max`). Por eso es indispensable revisar los tipos después de importar un archivo, y corregirlos manualmente si hace falta.

## El editor de variables

El editor de variables es la herramienta para revisar y corregir el tipo de dato y el tipo de medición de una columna. Se abre de tres formas equivalentes:

- Doble clic en el encabezado de la columna.
- Seleccionar la columna y presionar `F3`.
- Seleccionar `Setup` desde la cinta `Variables`.

Dentro del editor se puede cambiar:

- El nombre de la variable.
- El tipo de dato y el tipo de medición.
- El orden de los niveles (relevante para variables `Ordinal`: por ejemplo, que "Baja" aparezca antes que "Media" y "Alta", y no en orden alfabético — el mismo problema que en R se resolvía con `factor(levels = ...)` o `fct_relevel()`).
- La etiqueta que se muestra para cada nivel.

Para cerrar el editor, se presiona `F3` de nuevo o se hace clic en la flecha de cierre.

## Ejemplo con el dataset del curso

Al abrir `Datos/estudiantes.csv` en jamovi, conviene revisar y ajustar los tipos de medición así:

| Columna | Tipo de dato | Tipo de medición recomendado | Motivo |
|---|---|---|---|
| `id` | Text | **ID** | Es un identificador único; no tiene sentido calcular estadísticos sobre él |
| `grupo` | Text | **Nominal** | Categorías sin orden (A, B) |
| `genero` | Text | **Nominal** | Categorías sin orden |
| `horas_estudio_semana` | Decimal | **Continuous** | Variable numérica sobre la que sí tiene sentido calcular una media |
| `asistencia_pct` | Decimal | **Continuous** | Igual que la anterior |
| `motivacion` | Text | **Ordinal** | Baja < Media < Alta: el orden importa |
| `nota_final` | Decimal | **Continuous** | Variable numérica de interés principal |
| `aprobado` | Text | **Nominal** | Categoría binaria sin orden (`Si` / `No`, tal como vienen escritos en el archivo, sin tilde) |

Al importar el CSV, es muy probable que jamovi asigne correctamente casi todas estas columnas, salvo dos casos donde suele necesitar ayuda manual: `id` (que jamovi probablemente clasifique como `Nominal` en vez de `ID`, ya que jamovi no puede adivinar la intención de un identificador) y `motivacion` (que jamovi clasificará como `Nominal`, porque no puede inferir que "Baja", "Media" y "Alta" tienen un orden; hay que decírselo manualmente en el editor de variables, moviendo los niveles al orden correcto).

## ¿Por qué importa esto en la práctica?

Porque el tipo de medición determina qué análisis están disponibles para una variable y cómo se interpretan sus resultados. Por ejemplo:

- Un ANOVA necesita una variable dependiente `Continuous` y un factor `Nominal` (o `Ordinal`).
- Una tabla de frecuencias tiene sentido para variables `Nominal` u `Ordinal`, pero no para `Continuous` (a menos que primero se agrupe en categorías, como se ve en la lección 07).
- Una correlación de Pearson necesita variables `Continuous`.

La buena noticia, y esto vale la pena repetirlo porque suele generar ansiedad innecesaria: si se asigna una variable con el tipo de medición "equivocado" a un análisis, jamovi simplemente la trata según el tipo que tiene — no rompe nada. El tipo de medición es una guía, no una restricción rígida como en R (donde, por ejemplo, un vector de caracteres directamente no puede pasar por `mean()`). Aun así, mantener los tipos correctos evita resultados confusos y facilita que jamovi ofrezca las opciones de análisis y de gráficos más adecuadas.

## Resumen

| Concepto en R | Concepto en jamovi |
|---|---|
| `class()`, `typeof()`, `mode()` | Tipo de dato (Integer / Decimal / Text) |
| Variable categórica sin orden (`factor` sin `levels` ordenados) | Nominal |
| Variable categórica con orden (`factor(..., ordered = TRUE)`) | Ordinal |
| Variable numérica (`numeric`, `double`) | Continuous |
| Identificador (columna que normalmente se excluye del análisis) | ID |
| `str()`, para inspeccionar un objeto | Editor de variables (`F3`), para inspeccionar y editar una columna |
