# Análisis descriptivo (tablas y gráficos)

Esta lección es el equivalente jamovi de "Análisis descriptivo (tablas y figuras)" del curso de R, donde se construían a mano —con `tabyl`, `crosstable` y `flextable`— tres tipos de tabla: la tabla simple de frecuencias, la tabla de resumen estadístico y la tabla cruzada. En jamovi, las tres salen del mismo lugar: el menú `Exploration`, más `Frequencies` para la tabla cruzada. La diferencia de fondo frente a R es que aquí no hay "dos momentos" (construir la tabla y después darle formato): jamovi genera la tabla ya formateada, lista para exportar, en el mismo paso.

Se usa `Datos/estudiantes.csv` a lo largo de toda la lección.

## La tabla simple de frecuencias

Para una variable categórica como `motivacion` o `grupo`:

1. `Analyses` → `Exploration` → `Descriptives`.
2. Arrastrar la variable a `Variables`.
3. En la pestaña `Frequency tables`, activar la casilla correspondiente (dependiendo de la versión de jamovi, puede llamarse `Frequency tables for all variables` o similar).

El resultado es una tabla con la frecuencia y el porcentaje de cada categoría — el equivalente directo de la `tabla_simple_janitor` que se construía en el curso de R con `tabyl()` + `adorn_pct_formatting()`.

## La tabla de resumen estadístico

Para una variable continua como `nota_final` o `horas_estudio_semana`:

1. `Analyses` → `Exploration` → `Descriptives`.
2. Arrastrar la variable a `Variables`.
3. Clic en la pestaña `Statistics` para elegir qué estadísticos mostrar: media, mediana, desviación estándar, mínimo, máximo, rango, entre otros — la misma lista de estadísticos que se calculaba a mano con `summarise()` en el curso de R.

Por defecto, jamovi ya muestra N, media, mediana y desviación estándar; el resto se activa con las casillas correspondientes en `Statistics`.

### Separar por grupos: `Split by`

Para obtener el resumen estadístico por separado para cada grupo (por ejemplo, la nota promedio del grupo A frente al grupo B), se arrastra la variable de agrupación (`grupo`) a la casilla **Split by**. El resultado son columnas separadas por cada nivel de la variable de agrupación — el equivalente de `group_by(grupo) %>% summarise(...)` en el curso de R.

## Gráficos desde `Descriptives`

En la misma ventana de `Descriptives`, la pestaña `Plots` permite generar gráficos sin salir del análisis:

- **Box plot** (diagrama de caja): útil para comparar la distribución de `nota_final` entre grupos y para identificar valores atípicos a simple vista.
- **Violin**: muestra la forma completa de la distribución, no solo sus cuartiles.
- **Q-Q plot**: para evaluar si una variable continua se aproxima a una distribución normal — un chequeo habitual antes de decidir si usar una prueba paramétrica (t-test, ANOVA) o una alternativa robusta.
- **Histogram**: la distribución de frecuencias de una variable continua, dividida en intervalos.

Activar `Box plot`, `Violin` y `Q-Q` a la vez es una buena rutina por defecto para cualquier variable continua nueva: en un solo vistazo se revisan outliers, forma de la distribución y normalidad.

## La tabla cruzada (tabla de contingencia)

Para cruzar dos variables categóricas —por ejemplo, `motivacion` por `grupo`, el equivalente de la `tabla_cruzada` que se construía con el paquete `crosstable` en el curso de R— se usa un menú distinto:

1. `Analyses` → `Frequencies` → `Contingency Tables` → `Independent Samples χ² test of association`.
2. Arrastrar una variable a **Rows** y la otra a **Columns**.
3. En la pestaña de opciones de la tabla, activar los porcentajes de fila, columna o del total, según lo que se quiera reportar.

Este mismo menú, además de la tabla cruzada, calcula automáticamente la prueba de χ² de independencia entre las dos variables — algo que en el curso de R hubiera requerido un paso adicional con `chisq.test()`.

Si se quiere desglosar la tabla cruzada por una tercera variable (por ejemplo, `motivacion` por `grupo`, separado además por `genero`), se arrastra esa tercera variable a la casilla **Layers**.

## Exportar las tablas y gráficos

Cualquier tabla o gráfico del panel de resultados se puede exportar de forma individual: clic derecho sobre el elemento → copiar o exportar (por ejemplo, como imagen para un gráfico, o para pegar directamente en Word). Para un reporte completo con todas las tablas y gráficos generados durante la sesión, se exporta el panel de resultados completo desde ☰ → `Export` (ver la lección 05).

A diferencia del curso de R, donde formatear una tabla con `flextable` (negritas en encabezados, anchos de columna, alineación) era un paso de código aparte, en jamovi las tablas ya salen con un formato de presentación razonable por defecto, sin necesidad de un paso adicional de "maquillaje".

## Comparación con R

| En R (curso de R) | En jamovi |
|---|---|
| `tabyl()` + `adorn_pct_formatting()` (tabla simple) | `Exploration` → `Descriptives` → `Frequency tables` |
| `summarise()` + `pivot_longer()` (tabla de resumen) | `Exploration` → `Descriptives` → pestaña `Statistics` |
| `group_by() %>% summarise()` | `Descriptives` → casilla `Split by` |
| `crosstable()` (tabla cruzada) | `Frequencies` → `Contingency Tables` |
| `chisq.test()` | Se calcula automáticamente dentro de `Contingency Tables` |
| `ggplot2` / `boxplot()`, `hist()` | Pestaña `Plots` dentro de `Descriptives` |
| `flextable()` para dar formato | No hace falta: las tablas ya salen formateadas |

## Resumen

Todo el análisis descriptivo básico de este curso —tablas simples, tablas de resumen, tablas cruzadas y sus gráficos asociados— sale de dos menús: `Exploration` → `Descriptives` para variables individuales (con `Split by` para desglosar por grupo), y `Frequencies` → `Contingency Tables` para cruzar dos variables categóricas. A diferencia de R, donde armar una tabla publicable requería encadenar varias funciones y un paquete de formato aparte, en jamovi la tabla sale lista desde el primer clic.
