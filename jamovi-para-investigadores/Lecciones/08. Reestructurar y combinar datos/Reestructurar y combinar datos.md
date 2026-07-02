# Reestructurar y combinar datos

Esta lección es el equivalente jamovi de la lección "Reestructuración y combinación de datos" del curso de R: reestructurar valores de ancho a largo (y viceversa) y combinar dos tablas distintas por una llave común. En R esto se resolvía con `tidyr` (`pivot_longer`/`pivot_wider`, `separate_*`) y con los *joins* de `dplyr` (`left_join`, `inner_join`, `anti_join`) y `bind_rows`/`bind_cols`. En jamovi, ninguna de estas operaciones viene incluida en la instalación base: se necesitan dos módulos adicionales, **jReshape** y **jTransform**, que se instalan siguiendo los pasos de la lección 04.

## Formato ancho vs. formato largo

Antes de reestructurar cualquier cosa, conviene tener claras las dos formas en que se pueden organizar datos repetidos en el tiempo.

En **formato ancho**, cada fila es un caso (un estudiante) y cada medición repetida ocupa su propia columna. Es la forma en que está `Datos/notas_por_semana.csv`:

| id | semana_2 | semana_4 | semana_6 |
|---|---|---|---|
| E001 | 85.1 | 74.3 | 90.5 |
| E002 | 64.9 | 75.7 | 82.0 |

En **formato largo**, cada fila es una combinación de caso y momento de medición:

| id | semana | nota |
|---|---|---|
| E001 | semana_2 | 85.1 |
| E001 | semana_4 | 74.3 |
| E001 | semana_6 | 90.5 |
| E002 | semana_2 | 64.9 |

El formato largo es el que se necesita para graficar la evolución de las notas en el tiempo o para correr un ANOVA de medidas repetidas en formato de modelo mixto; el formato ancho es el que jamovi necesita para un ANOVA de medidas repetidas clásico. Es exactamente la misma disyuntiva que se explicaba en el curso de R al hablar de `pivot_longer()` y `pivot_wider()`.

## De ancho a largo, con jReshape

Con el módulo **jReshape** instalado, aparece una nueva sección `Data` dentro de la cinta `Analyses`.

1. Abrir `Datos/notas_por_semana.csv`.
2. `Analyses` → `Data` → `Wide to Long`.
3. Mover las columnas `semana_2`, `semana_4` y `semana_6` a la casilla **Columns to row**.
4. En **Target Variable**, escribir el nombre de la nueva columna de valores, por ejemplo `nota`.
5. En **Index Variable**, escribir el nombre de la nueva columna que identificará de qué semana viene cada fila, por ejemplo `semana`.
6. Revisar la vista previa y hacer clic en **Create**. jamovi abrirá una ventana nueva con el dataset ya reestructurado en formato largo (15 estudiantes × 3 semanas = 45 filas).

Esto es exactamente el resultado de `pivot_longer(cols = starts_with("semana"), names_to = "semana", values_to = "nota")` en el curso de R.

## De largo a ancho, con jReshape

Partiendo del dataset largo recién creado (o de cualquier dataset en ese formato), el camino inverso es:

1. `Analyses` → `Data` → `Long to Wide`.
2. Mover la variable de resultado (`nota`) a **Rows to Columns**.
3. Mover la variable que identifica el momento de medición (`semana`) a **Indexing Variables**.
4. Mover el identificador de caso (`id`) a **ID Variable**.
5. Revisar la vista previa y hacer clic en **Create**.

El resultado reconstruye el formato ancho original — el equivalente de `pivot_wider(names_from = semana, values_from = nota)`.

## Combinar dos tablas por una llave común, con jTransform

El curso de R dedicaba un bloque completo a `left_join()`, `inner_join()` y `anti_join()` para combinar la encuesta limpia con un catálogo de metadatos de centros educativos, usando `codigo` como llave. Aquí se hace lo mismo combinando `Datos/estudiantes.csv` (60 casos) con `Datos/notas_lab.csv` (48 casos, con 3 identificadores que no existen en `estudiantes.csv`), usando `id` como llave.

Con el módulo **jTransform** instalado, la función de combinar datasets aparece también bajo `Analyses` → `Data` (el nombre exacto de la opción puede variar ligeramente según la versión del módulo; conviene revisar la ayuda del módulo con el ícono ⓘ si no aparece con el nombre esperado aquí). El flujo general es:

1. Con `estudiantes.csv` abierto, iniciar la operación de combinar/añadir columnas desde otro archivo.
2. Seleccionar `notas_lab.csv` como el segundo dataset.
3. Indicar `id` como la variable de coincidencia (**matching variable**) en ambos datasets.
4. Elegir el tipo de combinación.

### Los cuatro tipos de combinación

jTransform ofrece los mismos cuatro tipos de combinación que `dplyr`, con una correspondencia casi literal:

| jTransform | dplyr (curso de R) | Qué conserva |
|---|---|---|
| **outer** | `full_join()` | Todos los casos de ambas tablas; donde no hay coincidencia, queda un valor perdido |
| **inner** | `inner_join()` | Solo los casos que existen en **ambas** tablas |
| **left** | `left_join()` | Todos los casos de la primera tabla (`estudiantes.csv`), completando con `notas_lab.csv` donde haya coincidencia |
| **right** | Equivalente a invertir el orden y usar `left_join()` | Todos los casos de la segunda tabla (`notas_lab.csv`) |

**Con los datasets de este curso:**

- **left** (la opción más habitual para agregar una variable a un dataset principal) produce 60 filas: los 60 estudiantes, con `nota_laboratorio` llena para los 45 que sí tienen dato, y vacía para los 15 que no.
- **inner** produce 45 filas: solo los estudiantes que aparecen en ambos archivos.
- **outer** produce 63 filas: los 60 estudiantes más los 3 identificadores de `notas_lab.csv` que no existen en `estudiantes.csv` (esos 3 quedan con todas las columnas de `estudiantes.csv` vacías, salvo `id` y `nota_laboratorio`).

Esta correspondencia no es casualidad: la documentación oficial de jamovi explica que, internamente, jTransform usa la misma lógica que la función `merge()` de R (que es, a su vez, el motor sobre el que están construidos históricamente los joins de bases de datos), con el argumento `typMrg` tomando los valores `"outer"`, `"inner"`, `"left"` o `"right"` — literalmente los mismos cuatro nombres.

## Apilar filas de dos tablas (el equivalente de `bind_rows`)

Cuando en lugar de agregar columnas se necesita apilar filas —por ejemplo, unir los datos de dos secciones de un mismo curso recolectados por separado—, jTransform también incluye una operación para **agregar casos** de un segundo archivo al final del primero, emparejando las columnas por nombre. Es el equivalente de `bind_rows()` en el curso de R: si ambos archivos comparten los mismos nombres de columna, las filas simplemente se apilan.

## Resumen

| En R (tidyr / dplyr) | En jamovi |
|---|---|
| `pivot_longer()` | jReshape → `Wide to Long` |
| `pivot_wider()` | jReshape → `Long to Wide` |
| `left_join()` | jTransform → combinar datasets, tipo **left** |
| `inner_join()` | jTransform → combinar datasets, tipo **inner** |
| `full_join()` | jTransform → combinar datasets, tipo **outer** |
| `bind_rows()` | jTransform → agregar casos de otro archivo |

A diferencia de las lecciones anteriores, esta es la que más se aleja de la filosofía "todo con clics" de jamovi: reestructurar y combinar datos con módulos externos es funcional pero menos fluido que en R. Para quien planea hacer este tipo de operaciones con frecuencia y ya tiene algo de comodidad con R, la lección 10 (jamovi y R) muestra una alternativa: hacer exactamente estos mismos joins con una línea de código de R, sin salir de jamovi, usando el editor `Rj`.
