# jamovi y R

Esta lección no tiene equivalente en el curso de R — es una lección propia de jamovi, y cierra el curso donde el curso de R lo dejó abierto. jamovi está construido sobre R: todo lo que hace un análisis de jamovi por dentro es, literalmente, código de R corriendo (a través del paquete `jmv`). Esta lección muestra las tres formas de hacer visible —y de aprovechar— ese puente.

## 1. Modo sintaxis: ver el código de R detrás de cada clic

Cada análisis que se corre en jamovi tiene una línea de código de R exactamente equivalente. Para verla:

1. Clic en el ícono de tres puntos (⋮), en la esquina superior derecha de jamovi.
2. Activar la casilla **Syntax mode**.

A partir de ese momento, cada análisis que se corre (o que ya estaba corrido) muestra, además de la tabla de resultados, la sintaxis de R que la generó. Por ejemplo, correr `Descriptives` sobre `nota_final` en modo sintaxis mostraría algo como:

```r
jmv::descriptives(
    formula = nota_final ~ 1,
    data = data)
```

Esa sintaxis se puede seleccionar, copiar y pegar directamente en una sesión de R o RStudio (la misma RStudio del curso de R). Es la forma más directa de tender un puente entre "aprendí a hacer esto con clics en jamovi" y "ahora quiero reproducirlo con código en R" — o al revés, de verificar que un análisis hecho en R con `jmv` (ver más abajo) da exactamente el mismo resultado que el equivalente en jamovi.

Cabe una precisión: la sintaxis que muestra jamovi no incluye el paso de leer los datos (`read_csv()`, etc.), porque jamovi asume que los datos ya están cargados en la sesión. Los paquetes `jmvconnect` y `jmvReadWrite`, que se explican más abajo, son justamente el puente que falta para llevar esos datos a una sesión de R.

## 2. El paquete `jmv`: todos los análisis de jamovi, disponibles en R

Todos los análisis incluidos en jamovi por defecto están disponibles como funciones de un paquete de R llamado `jmv`, instalable igual que cualquier otro paquete visto en el curso de R:

```r
install.packages("jmv")
library(jmv)
```

Esto significa que cualquier persona que aprendió a analizar datos en jamovi con clics puede, en cualquier momento, reproducir exactamente esos mismos análisis escribiendo código de R con `jmv`, sin tener que aprender una sintaxis nueva — es la misma sintaxis que jamovi ya mostraba en modo sintaxis.

## 3. El editor `Rj`: correr código de R dentro de jamovi

`Rj` es un módulo (se instala desde `+` → jamovi library, como se explicó en la lección 04) que agrega un editor de código de R **dentro** de jamovi. Es útil en dos direcciones: para usar paquetes de R que todavía no tienen módulo propio en jamovi, y para resolver de forma directa las operaciones que en las lecciones anteriores quedaron marcadas como limitaciones de la interfaz de clics (por ejemplo, eliminar filas duplicadas, que en la lección 07 requería un rodeo con tablas de frecuencia).

**Para usarlo:**

1. `Analyses` → ícono de R → `Rj Editor`.
2. Se abre un panel de edición de código. El dataset que está abierto en jamovi está disponible automáticamente como un data frame llamado `data`.
3. Para correr el código: clic en el triángulo verde, o `Ctrl + Shift + Enter` (`⌘ + Shift + Enter` en Mac).

**Ejemplo — descriptivos con `jmv` desde `Rj`:**

```r
library(jmv)
descriptives(data, vars = c("nota_final", "asistencia_pct"))
```

**Ejemplo — el mismo análisis con dplyr, tal como se hacía en el curso de R:**

```r
library(jmv)
library(dplyr)
library(magrittr)

select(data, nota_final, asistencia_pct) %>% descriptives()
```

**Ejemplo — resolver con una línea la deduplicación que en la lección 07 requería un rodeo:**

```r
data <- dplyr::distinct(data)
```

Por defecto, `Rj` usa la versión de R que trae incorporada jamovi, que ya incluye `jmv` y sus dependencias. Si se necesita un paquete que no viene incluido (por ejemplo, `janitor` o `haven`, del curso de R), hay que cambiar a la **versión de R del sistema** desde el ícono ⚙ en la esquina superior derecha del editor, y tener instalado en esa instalación de R el paquete `jmvconnect`.

## 4. `jmvconnect`: acceder desde R a los datos abiertos en jamovi

`jmvconnect` es un paquete de R (no un módulo de jamovi) que permite que una sesión de R normal —por ejemplo, en RStudio, la misma que se usó en el curso de R— lea los datasets que están abiertos en una sesión de jamovi que está corriendo al mismo tiempo.

```r
install.packages("jmvconnect")
library(jmvconnect)

what()
# lista los datasets abiertos actualmente en jamovi

data <- read("estudiantes")
# o, por posición:
data <- read(1)
```

Esto es útil cuando se empieza a explorar datos con clics en jamovi y, en algún punto, se decide continuar el análisis con código en R (por ejemplo, para un modelo estadístico que todavía no tiene módulo en jamovi) sin tener que reexportar y reimportar el archivo manualmente.

## 5. `jmvReadWrite`: leer y escribir archivos `.omv` desde R

El formato nativo de jamovi (`.omv`) no es un formato que R sepa leer por defecto. El paquete `jmvReadWrite` resuelve esto:

```r
install.packages("jmvReadWrite")
library(jmvReadWrite)

datos <- read_omv("estudiantes.omv")
# ... modificaciones en R ...
write_omv(datos, "estudiantes_modificado.omv")
```

Este paquete también incluye funciones auxiliares que valen la pena conocer porque resuelven, con una línea de R, exactamente las mismas operaciones que la lección 08 cubrió con los módulos jReshape y jTransform:

| Función de `jmvReadWrite` | Qué hace | Lección relacionada |
|---|---|---|
| `merge_cols_omv()` | Combina datasets por una variable llave (outer/inner/left/right) | 08 — combinar datos |
| `merge_rows_omv()` | Apila filas de varios datasets | 08 — combinar datos |
| `long2wide_omv()` / `wide2long_omv()` | Reestructura entre formato ancho y largo | 08 — reestructurar datos |
| `sort_omv()` | Ordena el dataset por una o más variables | 06 — manipulación de datos |
| `arrange_cols_omv()` | Reordena las columnas del dataset | 06 — manipulación de datos |

Es decir: todo lo que en jamovi requirió instalar módulos adicionales (jReshape, jTransform) tiene, del lado de R, una función directa de `jmvReadWrite` que hace lo mismo sobre un archivo `.omv`.

## ¿Cuándo conviene usar cada camino?

- **Clics en jamovi**: para exploración rápida, para enseñar o aprender sin la barrera de la sintaxis, y para cualquier análisis que ya tenga un módulo disponible en la librería.
- **Modo sintaxis**: para documentar exactamente qué se hizo, o para llevar un análisis de jamovi a un script de R reproducible.
- **`Rj` dentro de jamovi**: cuando se necesita un paquete de R específico, o resolver algo puntual (como una deduplicación) sin salir de la sesión de jamovi.
- **R / RStudio "normal" + `jmv` + `jmvconnect` + `jmvReadWrite`**: cuando el proyecto crece hasta el punto de necesitar control de versiones, scripts reproducibles y todo lo que ya se cubrió en el curso de R — y se quiere seguir usando datos o análisis que empezaron su vida en jamovi.

## Resumen

jamovi y R no son alternativas excluyentes: son la misma base estadística con dos formas de interactuar con ella. El modo sintaxis muestra el código de R detrás de cada análisis, el paquete `jmv` lleva esos mismos análisis a una sesión de R normal, el editor `Rj` trae R hacia adentro de jamovi, y `jmvconnect` junto con `jmvReadWrite` conectan los datos en ambos sentidos. Para quien ya tomó *R para investigadores*, este es el punto donde ambos caminos se encuentran.
