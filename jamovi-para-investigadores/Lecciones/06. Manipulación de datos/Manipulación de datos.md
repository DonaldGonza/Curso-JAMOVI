# Manipulación de datos

En el curso de R, esta lección era sobre los verbos de `dplyr`: `filter()`, `arrange()`, `distinct()`, `mutate()`, `select()`, `rename()`, `relocate()`. jamovi resuelve las mismas necesidades con tres herramientas de la cinta `Data`: **variables calculadas** (`Compute`), **variables transformadas** (`Transform`) y **filtros** (`Filters`). Esta lección recorre las tres usando `Datos/estudiantes.csv`.

## Variables calculadas (`Compute`) — el equivalente de `mutate()`

Una variable calculada toma su valor de una fórmula aplicada sobre otras columnas, fila por fila. Es exactamente lo que hacía `mutate()` en R.

**Para crearla:**

1. Hacer clic en la columna vacía a la derecha de los datos, o clic derecho sobre cualquier columna → `Insert` → `Computed Variable`. También se puede usar el botón `Add` de la cinta `Data`.
2. Se abre un cuadro de fórmula. Ahí se escribe la fórmula usando los nombres de las columnas existentes.
3. Se le da un nombre descriptivo a la nueva columna.

**Ejemplos con `estudiantes.csv`:**

```
# Un índice compuesto simple: promedio entre nota y asistencia
(nota_final + asistencia_pct) / 2

# Diferencia entre la nota y el promedio general del grupo
nota_final - VMEAN(nota_final)

# Categoría de rendimiento con un umbral fijo
nota_final >= 90
```

Las funciones disponibles cubren aritmética normal (`+`, `-`, `*`, `/`), funciones estadísticas (`MEAN()`, `SUM()`, `SD()`) y su versión de "columna completa" con el prefijo `V`.

### Funciones `V`: por fila vs. por columna completa

jamovi distingue entre funciones normales, que calculan un resultado **por fila**, y funciones con prefijo `V`, que calculan un resultado sobre **toda la columna** y lo repiten en cada fila. Por ejemplo:

- `MEAN(nota_final, asistencia_pct)` calcula, para cada estudiante, el promedio entre su nota y su asistencia.
- `VMEAN(nota_final)` calcula un solo número —el promedio de todas las notas— y lo repite en cada fila.

Esto es exactamente lo que en R se lograba combinando `mean()` normal con `mutate(..., .by = ...)` o comparando un valor contra el promedio del vector completo. Las funciones `V` incluso aceptan un argumento `group_by`, para calcular el promedio por grupo en lugar de sobre toda la columna:

```
VMEAN(nota_final, group_by=grupo)
```

Esto calcula el promedio de `nota_final` por separado para el grupo A y para el grupo B, y le asigna a cada estudiante el promedio que corresponde a su propio grupo — el equivalente de `group_by(grupo) %>% mutate(promedio_grupo = mean(nota_final))` en dplyr.

## Variables transformadas (`Transform`) — el equivalente de `case_when()` / `fct_recode()`

Las variables calculadas son prácticas para fórmulas simples, pero se vuelven incómodas cuando se necesita **recodificar** una variable (convertir valores en categorías) o aplicar la misma transformación a varias columnas a la vez —por ejemplo, invertir la puntuación de varios ítems de una escala Likert. Para eso existen las **variables transformadas**.

Una variable transformada siempre conserva la columna original intacta (llamada "variable fuente") y crea una columna nueva con el resultado. Esto es deliberado: nunca se pierde el dato crudo, igual que en R era buena práctica no sobrescribir la variable original al recodificar sin verificar antes el resultado.

**Para crearla:**

1. Seleccionar la(s) columna(s) a transformar (se puede seleccionar varias con `Shift` o `Ctrl`).
2. Clic derecho → `Transform...`, o desde la cinta `Data` → `Transform`.
3. En el menú de la nueva columna, elegir `Create new transform...`.
4. En el editor de la transformación, se agregan condiciones con el botón `Add recode condition`, usando la palabra especial `$source` para referirse al valor original.

**Ejemplo con `estudiantes.csv`: recodificar `nota_final` en categorías**

Igual que en el curso de R se recodificaba edad en grupos con `case_when()`, aquí se puede crear la transformada `rendimiento` a partir de `nota_final`:

- Si `$source < 61` → `"Reprobado"`
- Si `$source < 80` → `"Aprobado"`
- En cualquier otro caso → `"Sobresaliente"`

Las condiciones se evalúan en orden, y se aplica la primera que se cumple — el mismo comportamiento de `case_when()` en R.

**Ejemplo: reducir categorías de `motivacion`**

Si para un análisis interesa comparar solo "Alta" contra "el resto", se puede crear una transformada que mapee "Baja" y "Media" a `"No alta"`, dejando "Alta" sin cambios — equivalente a lo que en el curso de R se hacía colapsando niveles de un factor con `fct_collapse()` o `case_when()`.

## Filtros — el equivalente de `filter()`

Los filtros excluyen filas de **todos** los análisis y gráficos posteriores, sin borrar los datos. Es el mismo resultado que `filter()` en R, pero con una diferencia de fondo: en R, `filter()` crea un objeto nuevo y el original queda intacto; en jamovi, el filtro se aplica sobre el propio archivo y se puede desactivar en cualquier momento (destildando la fórmula), recuperando todas las filas sin perder nada.

**Para crear un filtro:**

1. Cinta `Data` → `Filters`.
2. Se abre el editor de filtros y se crea `Filter 1`.
3. Se escribe una fórmula lógica. Solo las filas donde la fórmula es verdadera permanecen activas (con un ✔ en la columna del filtro); las demás quedan marcadas con un ✘ y se excluyen de todo análisis posterior.

**Ejemplos con `estudiantes.csv`:**

```
# Solo estudiantes del grupo A (equivalente a filter(grupo == "A"))
grupo == 'A'

# Estudiantes aprobados con alta motivación
aprobado == 'Si' and motivacion == 'Alta'

# Excluir un caso puntual por su fila
ROW() != 37

# Excluir valores atípicos de nota_final (más de 3 desviaciones estándar de la media)
ABSZ(nota_final) < 3
```

Se pueden agregar varias condiciones a un mismo filtro (con el botón `+` pequeño, junto a la fórmula) o crear filtros adicionales (`Filter 2`, `Filter 3`, con el botón `+` grande a la izquierda del panel). Cuando hay varios filtros, se aplican en cascada: las filas que ya excluyó `Filter 1` no se toman en cuenta para calcular `Filter 2` (por ejemplo, si `Filter 2` usa un promedio o una desviación estándar, esos estadísticos se calculan solo sobre las filas que sobrevivieron a `Filter 1`).

### Filtros de columna: un "poor man's `select()`+`filter()` combinado"

Si en lugar de excluir filas de *todos* los análisis se necesita una versión filtrada de una sola columna para usarla en un análisis específico (por ejemplo, separar `nota_final` en dos columnas según el grupo, para compararlas lado a lado), se usa la función `FILTER()` dentro de una variable calculada:

```
FILTER(nota_final, grupo == 'A')
```

Esto crea una copia de `nota_final` que solo conserva los valores del grupo A; el resto queda en blanco (valor perdido). Es un recurso puntual, útil cuando se necesita "dividir" una variable sin tocar el resto del dataset.

## ¿Y `select()`, `rename()`, `relocate()`?

Estas tres operaciones de `dplyr` trabajaban sobre **columnas completas**, y en jamovi tienen equivalentes más directos que no requieren fórmulas:

- **`rename()`** → doble clic en el encabezado de la columna (o `F3`) y cambiar el campo `Name` en el editor de variables.
- **`relocate()`** → las columnas se pueden arrastrar directamente en la hoja de datos para cambiar su orden, o insertarse en una posición específica al crearlas.
- **`select()`** → jamovi no tiene una operación que "reduzca" el dataset a un subconjunto de columnas de forma permanente (más allá de borrar columnas con `Delete`, que sí es una operación irreversible una vez guardado el archivo). En la práctica, el equivalente cotidiano de `select()` es simplemente **arrastrar solo las variables de interés a la casilla `Variables` de cada análisis**: todas las columnas permanecen en la hoja, pero cada análisis usa solo las que se le indiquen.

## Comparación con R

| dplyr / R base | jamovi |
|---|---|
| `filter()` | `Filters` |
| `mutate()` | Variable calculada (`Compute`) |
| `case_when()`, recodificación de niveles | Variable transformada (`Transform`) |
| `mean(x)` | `MEAN()` (por fila) |
| `mean(vector)` | `VMEAN()` (columna completa) |
| `group_by() %>% mutate(mean(x))` | `VMEAN(x, group_by=variable)` |
| `select()` | Elegir variables al arrastrarlas a cada análisis (no hay equivalente que reduzca el dataset) |
| `rename()` | Editor de variables (`F3`) → campo `Name` |
| `relocate()` | Arrastrar columnas en la hoja de datos |
| `arrange()` | Requiere el módulo **jTransform** (se ve en la lección 08) |
| `distinct()`, `count()` | Tablas de frecuencia, en `Exploration` → `Descriptives` (lección 09) |

## Resumen

Tres herramientas cubren casi todo lo que hacía `dplyr` en R: **variables calculadas** para fórmulas fila por fila, **variables transformadas** para recodificaciones (que preservan siempre el dato original), y **filtros** para excluir filas de todos los análisis sin borrarlas. Ordenar filas y reducir el conjunto de columnas de forma permanente son las dos operaciones que sí requieren salir de la cinta `Data` básica — la primera con el módulo jTransform (lección 08), la segunda simplemente eligiendo qué variables usar en cada análisis.
