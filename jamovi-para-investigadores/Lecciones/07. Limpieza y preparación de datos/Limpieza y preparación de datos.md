# Limpieza y preparación de datos

Esta lección recorre, con jamovi, el mismo tipo de problemas que la lección de limpieza del curso de R: una encuesta cruda, tal como sale de la recolección, con errores típicos de captura. Se usa `Datos/encuesta_cruda.csv`: una encuesta breve de clima de aula con 36 registros, que incluye edades escritas como texto, categorías de género inconsistentes, valores perdidos sin codificar de forma uniforme, un par de registros de prueba anteriores al inicio real de la recolección, un caso sin consentimiento informado y una fila duplicada.

Al igual que en el curso de R, el principio que guía toda la lección es **contar antes y después de cada filtro**. En jamovi esto es incluso más visual que en R: cada filtro pinta una columna de ✔ y ✘ junto a los datos, así que en todo momento se puede ver, fila por fila, qué quedó dentro y qué quedó fuera, y por qué.

## 0. Preparación

Abrir `encuesta_cruda.csv` (☰ → `Open` → `This PC`) y revisar los tipos de columna con el editor de variables (`F3`). En este punto conviene simplemente observar, sin corregir nada todavía: mirar la columna `edad` y notar que, como tiene texto mezclado con números ("20 años", "N/A", celdas vacías), es casi seguro que jamovi la haya importado como `Text` en vez de `Continuous`.

## Bloque 1 — Corregir tipos y valores

### 1.1 Edad leída como texto

La columna `edad` mezcla números limpios (`"26"`), vacíos, el texto `"N/A"` y valores como `"20 años"`. No se puede filtrar por edad ni calcular un promedio mientras la columna sea texto.

La solución es una variable transformada que extraiga solo la parte numérica:

1. Seleccionar la columna `edad`.
2. `Transform` → `Create new transform...`.
3. jamovi tiene dos funciones de texto que, combinadas, resuelven el problema: `SPLIT(v, 'by', pos)`, que separa un texto por un carácter o palabra y devuelve el fragmento en la posición indicada, y `VALUE(var)`, que convierte texto en número (devolviendo un valor perdido si no puede). Una fórmula práctica es:

```
VALUE(SPLIT($source, ' años', 1))
```

Esto toma el texto antes de `" años"` (por ejemplo, de `"20 años"` extrae `"20"`) y lo convierte a número con `VALUE()`. Para los valores que ya eran texto numérico puro (como `"26"`), `SPLIT()` simplemente no encuentra el separador y devuelve el texto completo, que `VALUE()` convierte igual. Tanto `"N/A"` como las celdas vacías se convierten en un valor perdido, porque ninguno de los dos es interpretable como número — el mismo comportamiento que tenía `parse_number()` en R al toparse con texto no numérico.

El resultado es una columna `edad - transformada`, numérica, sin perder ningún caso interpretable. Esta es la clase de limpieza de texto donde R con `parse_number()` resuelve en una sola función lo que en jamovi requiere combinar dos (`SPLIT()` + `VALUE()`); ninguna de las dos formas es difícil, pero vale la pena saber que en jamovi suele requerir un paso adicional.

### 1.2 Género con variantes inconsistentes

La columna `genero` tiene, mezclados, `"F"`, `"f"`, `"Femenino"`, `"femenino"`, `"M"`, `"m"`, `"Masculino"`, `"masculino"`. Antes de corregir, conviene explorar cuántas variantes distintas hay: `Analyses` → `Exploration` → `Descriptives`, arrastrando `genero` a `Variables` y activando la tabla de frecuencias en la pestaña `Frequency tables`.

La corrección es una variable transformada con varias condiciones de recodificación (el equivalente de `case_match()` en el curso de R):

- Si `$source` es `'F'`, `'f'`, `'Femenino'` o `'femenino'` → `'Femenino'`
- Si `$source` es `'M'`, `'m'`, `'Masculino'` o `'masculino'` → `'Masculino'`

En el editor de la transformación, cada una de estas líneas se agrega como una condición nueva con el botón `Add recode condition`. A diferencia de R, donde `case_match()` acepta un vector de valores por cada resultado en una sola línea, en jamovi cada valor de origen distinto normalmente se escribe como su propia condición (o se combina con operadores lógicos `or` dentro de una misma condición, por ejemplo `$source == 'F' or $source == 'f'`).

## Bloque 2 — Depurar el universo de casos

Cada filtro que se crea a continuación puede vivir como una condición separada dentro de un mismo `Filter 1`, o como filtros independientes (`Filter 1`, `Filter 2`, `Filter 3`...). Usar filtros independientes tiene una ventaja pedagógica: cada uno deja su propia columna de ✔/✘, así que al final se puede ver, columna por columna, cuántos casos excluyó cada motivo — el equivalente visual de la bitácora de exclusiones que se construía a mano en el curso de R.

### 2.1 Consentimiento informado

La columna `consentimiento` tiene, para casi todos los casos, el texto `"Si, doy mi consentimiento"`, salvo un puñado de casos con `"No doy mi consentimiento para participar en esta encuesta"`.

`Filters` → `Filter 1`:

```
consentimiento == 'Si, doy mi consentimiento'
```

### 2.2 Registros de prueba (filtro por fecha)

Las primeras dos filas de `fecha_registro` corresponden a pruebas del sistema de recolección, registradas antes del inicio real de la encuesta (10 de enero de 2026). El resto de los registros caen dentro del período válido.

jamovi, a diferencia de R, no tiene un tipo de dato `Date` nativo (por ahora trata las fechas como texto, con planes de agregarlo en el futuro). Por eso las fechas no se comparan directamente como texto, sino que primero se convierten a un número entero (días desde el 1 de enero de 1970) con `DATEVALUE()`. Como la columna `fecha_registro` incluye también la hora (`"2026-01-10 08:00:00"`), primero hay que quedarse solo con la parte de la fecha usando `SPLIT()`:

`Filters` → `Filter 2`:

```
DATEVALUE(SPLIT(fecha_registro, ' ', 1)) >= DATEVALUE('2026-01-10')
```

`SPLIT(fecha_registro, ' ', 1)` corta el texto por el espacio y se queda con la primera parte (la fecha, sin la hora); `DATEVALUE()` convierte esa fecha en un número comparable. El mismo patrón —convertir a número, comparar, y si hace falta reconvertir a texto con `DATE()`— es la base de cualquier operación con fechas en jamovi.

### 2.3 Fila duplicada

El dataset incluye una fila repetida exactamente. jamovi, a diferencia de `distinct()` en R, no tiene una función que elimine filas duplicadas con un clic. La forma de detectarlas es indirecta pero funciona bien:

1. Crear una variable calculada que concatene todas las columnas relevantes en un solo texto, por ejemplo:

```
id_texto + '|' + edad + '|' + genero + '|' + satisfaccion
```

2. Ir a `Exploration` → `Descriptives`, arrastrar esa columna concatenada y activar la tabla de frecuencias: cualquier valor con frecuencia mayor a 1 señala una fila duplicada.
3. Identificar el número de fila exacto de la duplicada (se puede ver directamente en la hoja de datos) y excluirla con un filtro puntual:

```
ROW() != 12
```

(sustituyendo `12` por el número de fila real que corresponda una vez identificada la duplicada en los datos).

Esta es una limitación honesta de jamovi frente a R: `distinct()` resuelve la deduplicación en una sola línea sobre cualquier cantidad de datos; en jamovi, sin módulos adicionales, es un proceso manual de detección + exclusión por número de fila. Para volúmenes grandes de datos, esta es una buena razón para usar el editor `Rj` (lección 10) y resolverlo con una línea de R dentro del propio jamovi.

## Bloque 3 — Datos faltantes

La columna `satisfaccion` tiene una proporción de celdas vacías. Antes de decidir qué hacer con ellas, conviene cuantificarlas: `Exploration` → `Descriptives`, arrastrar `satisfaccion`, y revisar el conteo de `N` frente al número total de filas activas (la diferencia son los valores perdidos).

Dos caminos habituales, dependiendo del análisis que se vaya a hacer después:

- **Dejarlas como valores perdidos**: jamovi excluye automáticamente los valores perdidos de la mayoría de los cálculos (medias, tablas de frecuencia), de forma similar a como R excluye los `NA` cuando se especifica `na.rm = TRUE`. No es necesario hacer nada adicional para esto.
- **Convertirlas en una categoría explícita** ("Sin información"), cuando se quiere que la ausencia de respuesta cuente como un dato en sí mismo (por ejemplo, en una tabla de frecuencias donde interesa reportar cuántas personas no respondieron). Esto se logra con una variable transformada:

```
IF($source == '', 'Sin información', $source)
```

## Resultado esperado

Después de aplicar los dos filtros (consentimiento y fecha) y de excluir la fila duplicada, el dataset activo debería quedar con menos de las 36 filas originales. A diferencia de R, donde `nrow(df)` daba el conteo exacto en cualquier momento, en jamovi la forma de verificar cuántas filas quedan activas es correr `Exploration` → `Descriptives` sobre cualquier columna sin valores perdidos (por ejemplo `id_texto`) y leer el valor de `N`: ese número refleja únicamente las filas que pasaron todos los filtros activos.

## Comparación con R

| En R | En jamovi |
|---|---|
| `parse_number()` | Variable transformada con `SPLIT()` + `VALUE()`, o corrección manual puntual |
| `case_match()` / `case_when()` para recodificar texto | Variable transformada con condiciones de recodificación |
| `filter(consentimiento != "...")` | `Filters` → fórmula lógica |
| `distinct()` | No hay equivalente directo: se detecta con una tabla de frecuencias sobre una columna concatenada, y se excluye por `ROW()` |
| Bitácora de exclusiones (tabla construida a mano) | Cada `Filter` deja su propia columna de ✔/✘, visible directamente en la hoja de datos |
| `replace_na()` | Variable transformada con `IF($source == '', 'valor', $source)` |
| `as.POSIXct()`, clase `Date` | No existe un tipo `Date` nativo; se trabaja con `DATEVALUE()` / `DATE()` sobre texto |
| `nrow(df)` después de cada filtro | `N` en una tabla de `Descriptives`, con los filtros activos |

## Resumen

La lógica de limpieza es la misma que en R —corregir tipos y valores, después depurar el universo de casos, después decidir qué hacer con los datos faltantes—, pero en jamovi cada filtro queda visible como una columna de marcas dentro de la propia hoja de datos, lo que funciona como una bitácora automática. La operación que menos bien resuelve jamovi de forma nativa es la deduplicación exacta de filas, donde R con `distinct()` es considerablemente más directo.
