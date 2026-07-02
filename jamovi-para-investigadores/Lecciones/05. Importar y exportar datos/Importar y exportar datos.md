# Importar y exportar datos

## Formatos que jamovi puede abrir

jamovi puede abrir datos en una variedad amplia de formatos, sin necesidad de ningún paso previo ni de instalar módulos adicionales: CSV/TXT (valores separados por comas u otro delimitador), Excel (`.xlsx`, `.xls`), LibreOffice Calc, archivos de R (`.RData`, `.rds`), SPSS (`.sav`), Stata (`.dta`) y SAS (`.sas7bdat`). Esto cubre, de entrada, los mismos formatos que el curso de R enseñaba a leer con `readxl`, `haven` y `readr`.

## Cómo abrir un archivo

1. Clic en el menú ☰ (esquina superior izquierda).
2. `Open`.
3. Elegir el origen:
   - **`This PC`** (o el nombre equivalente en macOS/Linux): para abrir un archivo guardado en la computadora.
   - **`Data Library`**: para abrir uno de los datasets de ejemplo que trae jamovi instalado (útil para practicar).
4. Navegar hasta el archivo y seleccionarlo.

jamovi detecta el formato del archivo por su extensión y lo abre directamente en la hoja de datos, sin diálogos intermedios para la mayoría de los formatos.

## El caso particular de CSV

CSV (*comma-separated values*) es, igual que en el curso de R, el formato más universal para intercambiar datos: es texto plano, cualquier programa lo puede leer y escribir, y se puede inspeccionar con cualquier editor de texto. La primera fila del archivo se interpreta como los nombres de las columnas, y cada fila siguiente es un caso.

Si los datos ya están en una hoja de cálculo de Excel, se puede generar un CSV desde ahí con `Archivo` → `Guardar como` → eligiendo el tipo `CSV (delimitado por comas)`.

## Practicar con los datos del curso

Para practicar la importación, se puede abrir directamente el archivo `Datos/estudiantes.csv` de este curso:

1. ☰ → `Open` → `This PC`.
2. Navegar hasta la carpeta `Datos` del curso y seleccionar `estudiantes.csv`.
3. Revisar la hoja de datos resultante: debería tener 60 filas y 8 columnas (`id`, `grupo`, `genero`, `horas_estudio_semana`, `asistencia_pct`, `motivacion`, `nota_final`, `aprobado`).
4. Revisar, con el editor de variables (`F3`), que los tipos de medición queden como se explicó en la lección 03 — en particular, ajustar `id` a **ID** y `motivacion` a **Ordinal** con el orden Baja < Media < Alta, ya que jamovi no puede inferir ninguna de las dos cosas automáticamente.

## Si jamovi no adivina bien un tipo de columna

Al igual que `readr` en R examina los primeros valores de una columna para adivinar su tipo (ver la lección "Lectura de datos: opciones avanzadas" del curso de R, donde se explicaba `guess_max` y `problems()`), jamovi hace algo equivalente al importar un CSV. Si una columna numérica viene con algún valor de texto mezclado (por ejemplo, una edad escrita como `"20 años"` en medio de una columna de números), es probable que jamovi importe toda la columna como `Text`. La forma de corregirlo no es un argumento como `guess_max`, sino trabajar el valor problemático directamente: o corrigiendo el dato de origen, o usando una variable transformada para extraer la parte numérica (esto se retoma en la lección 07, con el dataset `encuesta_cruda.csv`, que tiene justamente este problema en la columna `edad`).

## Guardar el trabajo: el archivo `.omv`

Este es el cambio de hábito más importante al venir de R. En R, un análisis típico involucra al menos dos archivos: el script (`.R`) y los datos (`.csv`, `.xlsx`, etc.), y los resultados casi nunca se guardan como tales (se vuelven a generar cada vez que se corre el script). En jamovi, **todo el trabajo vive en un único archivo**, con extensión `.omv`:

- Los datos (tal como estén en ese momento, incluyendo cualquier variable calculada o transformada).
- Las definiciones de las variables (tipos, niveles, filtros).
- **Todos los análisis que se han corrido**, con sus tablas y gráficos, listos para volver a verse la próxima vez que se abra el archivo.

Para guardar: ☰ → `Save As` (la primera vez, para elegir dónde y con qué nombre) o `Save` (las veces siguientes). Se recomienda guardar el trabajo como `.omv` desde el principio de cada sesión y no solo al final, por la misma razón por la que en R se recomendaba guardar el script frecuentemente.

## Exportar datos a otro formato

Cuando se necesita entregar los datos (no los resultados) en otro formato —por ejemplo, para compartirlos con alguien que usa SPSS, o para subirlos a otro sistema— se usa:

☰ → `Export` → elegir el formato de salida (CSV, `.sav` de SPSS, etc.)

Esto exporta únicamente los datos de la hoja, con las variables calculadas y transformadas incluidas como columnas nuevas (pero sin los análisis, que son exclusivos del formato `.omv`).

## Exportar resultados

Para entregar tablas o gráficos generados en el panel de resultados (por ejemplo, para pegarlos en un informe de Word), se hace clic derecho sobre el elemento específico en el panel de resultados y se elige la opción de copiar o exportar esa tabla o gráfico en particular. También es posible exportar todo el panel de resultados como un documento (PDF o Word) desde el menú ☰.

## Comparación con R

| En R | En jamovi |
|---|---|
| `read_csv()`, `read_xlsx()`, `read_sav()` (funciones distintas por formato) | ☰ → `Open` → `This PC` (jamovi detecta el formato automáticamente) |
| `write_csv()`, `write_xlsx()` | ☰ → `Export` |
| Script `.R` + archivo de datos (dos archivos separados) | Un solo archivo `.omv` (datos + variables + resultados) |
| Los resultados se pierden si no se guardan explícitamente en un objeto | Los resultados quedan guardados automáticamente dentro del `.omv` |
| `here()` para rutas reproducibles dentro de un proyecto de RStudio | No hay equivalente directo: jamovi no maneja "proyectos" con subcarpetas, solo archivos `.omv` individuales |

## Resumen

Abrir datos en jamovi es un solo paso (☰ → `Open`), sin necesidad de elegir una función distinta por formato. La diferencia más importante frente a R es que jamovi guarda **todo** —datos, variables y resultados— en un único archivo `.omv`, lo que simplifica compartir el trabajo, pero también significa que conviene adquirir el hábito de guardar frecuentemente durante la sesión.
