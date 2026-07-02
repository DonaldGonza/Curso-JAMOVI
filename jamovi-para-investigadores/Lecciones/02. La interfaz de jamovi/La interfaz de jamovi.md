# La interfaz de jamovi

## Las dos mitades de la pantalla

Al abrir jamovi, la ventana se divide en dos mitades separadas por una barra que se puede arrastrar para cambiar su tamaño:

- **Izquierda: la hoja de datos.** Es una hoja de cálculo: cada columna es una variable y cada fila es un caso (por ejemplo, una persona, un establecimiento, una observación). Se puede escribir directamente en ella, igual que en Excel, o se puede abrir un archivo de datos existente.
- **Derecha: el panel de resultados.** Ahí aparecen las tablas y los gráficos que se van generando conforme se corren análisis. Los resultados quedan apilados en el orden en que se crearon, como un documento que se va construyendo.

Esta es la diferencia de fondo con R: en R el "resultado" vive en la consola o en un archivo que hay que abrir aparte; en jamovi el resultado vive junto a los datos, en el mismo archivo, todo el tiempo visible.

## El menú de la aplicación (☰)

En la esquina superior izquierda está el ícono ☰. Desde ahí se accede a:

- **Nuevo**: empezar un archivo en blanco.
- **Abrir**: abrir un archivo desde la computadora (`This PC`) o desde los datasets de ejemplo que trae jamovi instalados (`Data Library`), útiles para practicar sin necesidad de un archivo propio.
- **Guardar / Guardar como**: guardar el archivo. jamovi guarda todo —datos, variables calculadas, filtros y **todos los resultados generados**— en un solo archivo con extensión `.omv`. Esto es distinto a R, donde el script (`.R`) y los datos (`.csv`, etc.) son archivos separados: en jamovi, con guardar el `.omv` basta para conservar el trabajo completo.
- **Exportar**: para sacar los datos hacia otro formato (CSV, Excel, SPSS) o exportar los resultados (por ejemplo, a PDF o Word).

## Las cintas de opciones (ribbon)

En la parte superior hay una barra de pestañas, muy parecida a la cinta de opciones de Word o Excel. Las pestañas principales son:

- **Variables**: para editar las propiedades de las columnas (nombre, tipo, niveles).
- **Data**: para agregar variables calculadas o transformadas, insertar filas/columnas, y crear filtros. Se cubre a fondo en la lección 06.
- **Analyses**: el corazón de jamovi. Desde aquí se accede a todos los análisis, organizados por familias: `Exploration` (descriptivos, tablas de frecuencia), `T-Tests`, `ANOVA`, `Regression`, `Frequencies`, `Factor`, etc. Cada módulo instalado agrega su propio botón en esta cinta.
- **Edit**: opciones de edición estándar (deshacer, copiar, pegar).

## El botón de módulos (+)

En la esquina superior derecha hay un ícono `+`. Este botón abre la **librería de jamovi**, desde donde se instalan módulos adicionales que agregan nuevos análisis (es el equivalente de `install.packages()` en R). Se cubre en detalle en la lección 04.

## El menú de la sesión (⋮)

Junto al botón `+`, el ícono de tres puntos (⋮) abre un menú con opciones de la sesión actual, entre ellas la casilla **Syntax mode**, que activa el modo de sintaxis de R (se retoma en la lección 10).

## Trabajar con la hoja de datos

Algunos gestos básicos que conviene conocer desde el principio:

- **Doble clic en el encabezado de una columna** (o `F3` con la columna seleccionada) abre el editor de variables, donde se define el nombre, el tipo de dato y el tipo de medición de esa columna (ver lección 03).
- **Clic derecho sobre una columna** abre un menú contextual con las mismas acciones disponibles en la cinta `Data` (insertar, calcular, transformar, filtrar).
- Se pueden seleccionar varias columnas a la vez haciendo clic en el primer encabezado y, con `Shift` presionado, clic en el último encabezado del rango deseado. Con `Ctrl` (o `Cmd` en Mac) se pueden seleccionar columnas no consecutivas.
- Las columnas creadas por jamovi (variables calculadas o transformadas) se distinguen de las columnas de datos originales por un color de fondo distinto en el encabezado.

## Abrir un archivo de ejemplo para practicar

Antes de trabajar con los datos propios del curso (carpeta `Datos/`), es una buena forma de familiarizarse con la interfaz abrir uno de los datasets que trae jamovi instalados:

1. Clic en ☰ → `Open` → `Data Library`.
2. Elegir cualquier dataset, por ejemplo `Tooth Growth` (este dataset se usa en varias partes de la documentación oficial de jamovi para explicar filtros y variables calculadas).
3. Explorar la hoja de datos: notar los símbolos en el encabezado de cada columna, que indican su tipo de medición (esto se explica en la siguiente lección).

## Comparación con R

| En R | En jamovi |
|---|---|
| Consola (para ejecutar código) | No existe una consola; los análisis se corren desde menús |
| Script `.R` (guarda el código) | No hay script; el archivo `.omv` guarda datos + resultados |
| `data.frame` en el entorno | Hoja de datos, siempre visible |
| Resultado impreso en consola (se pierde si no se guarda en un objeto) | Resultado queda anclado en el panel de resultados, dentro del mismo archivo |
| `install.packages()` / `library()` | Botón `+` → librería de jamovi (lección 04) |
| Proyecto de RStudio (`.Rproj`) | Archivo `.omv` (todo el proyecto vive en un solo archivo) |

## Resumen

La interfaz de jamovi tiene dos zonas (datos y resultados) y cuatro cintas principales (`Variables`, `Data`, `Analyses`, `Edit`). Todo el trabajo —datos, variables nuevas, filtros y resultados— se guarda en un único archivo `.omv`, lo que simplifica mucho compartir el trabajo con otras personas: no hay que enviar un script y un archivo de datos por separado, un solo archivo lo contiene todo.
