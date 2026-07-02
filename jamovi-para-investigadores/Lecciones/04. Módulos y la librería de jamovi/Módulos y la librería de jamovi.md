# Módulos y la librería de jamovi

## El equivalente jamovi de un paquete de R

En el curso de R, una lección completa se dedicaba a explicar la diferencia entre instalar un paquete (`install.packages()`, una sola vez) y cargarlo (`library()`, cada sesión), y a un catálogo de paquetes útiles para investigación (`tidyverse`, `janitor`, `readxl`, `haven`, `here`, `psych`). jamovi tiene el mismo concepto, solo que resuelto con clics en lugar de código: se llaman **módulos**, y viven en la **librería de jamovi** (jamovi library).

jamovi ya trae instalado, por defecto, un módulo base llamado `jmv`, que incluye los análisis más comunes: descriptivos, tablas de frecuencia, t-test, ANOVA, correlación, regresión. Todo lo que se explora en la lección 09 de este curso viene de `jmv`, sin necesidad de instalar nada adicional.

La librería de jamovi tiene más de 70 módulos adicionales, escritos por investigadores de todo el mundo, que agregan análisis especializados: modelos mixtos, análisis bayesiano, ecuaciones estructurales, análisis de supervivencia, minería de texto, y muchos más.

## Instalar y cargar: una sola acción

A diferencia de R (donde instalar y cargar son dos pasos separados: `install.packages()` y luego `library()`), en jamovi **instalar un módulo automáticamente lo deja disponible para usar**. No hay un paso adicional de "cargar". Una vez instalado, el módulo agrega su propio botón a la cinta `Analyses`, y ahí se queda disponible en todas las sesiones futuras hasta que se desinstale.

## Cómo instalar un módulo

1. Clic en el ícono **`+`** de la esquina superior derecha de jamovi.
2. Elegir **jamovi library** en el menú que se despliega.
3. En la ventana que se abre, hacer clic en la pestaña **`Available`** (arriba, al centro). Ahí aparece la lista completa de módulos disponibles, con una breve descripción de cada uno.
4. Buscar el módulo deseado (hay un buscador) y hacer clic en **`INSTALL`**.
5. Cerrar la ventana haciendo clic en la flecha que apunta hacia arriba, en la esquina superior derecha.

El módulo queda instalado y disponible de inmediato, sin necesidad de reiniciar jamovi.

Para desinstalar un módulo, se sigue el mismo camino pero en la pestaña **`Installed`**, donde aparece la opción de removerlo.

## Módulos recomendados para este curso

Ninguno de estos módulos es estrictamente obligatorio para las lecciones 01 a 07 (que solo usan `jmv`, ya incluido). Pero dos de ellos son indispensables para la lección 08 (reestructurar y combinar datos), así que conviene instalarlos desde ahora:

| Módulo | Para qué sirve | Se usa en |
|---|---|---|
| **jReshape** | Convertir datos de formato ancho a largo y viceversa | Lección 08 |
| **jTransform** | Reordenar variables, ordenar filas, buscar y reemplazar valores, y **combinar (unir) datos de dos tablas distintas** | Lección 08 |
| **Rj** | Editor para correr código de R directamente dentro de jamovi | Lección 10 (opcional, para quien quiera profundizar el puente con R) |

Otros módulos que no se usan en este curso pero que vale la pena conocer, porque son de los más usados en investigación social y educativa:

- **GAMLj3** — modelos lineales generales y mixtos (equivalente aproximado a `lm()`, `lmer()` en R).
- **medmod** — análisis de mediación y moderación simples.
- **walrus** — versiones robustas de pruebas t y ANOVA, para cuando no se cumplen los supuestos clásicos.
- **jpower** — análisis de potencia estadística para diseños comunes.
- **lsj-data** — datasets de ejemplo del libro *Learning Statistics with jamovi*, útil para seguir practicando más allá de este curso.

## Verificar qué módulos están instalados

Desde el botón `+` → jamovi library → pestaña `Installed` se puede ver, en cualquier momento, el listado completo de módulos que ya están activos en la instalación actual de jamovi.

## Comparación con R

| En R | En jamovi |
|---|---|
| `install.packages("dplyr")` | `+` → jamovi library → `Available` → `INSTALL` |
| `library(dplyr)` | (no aplica; instalar ya deja el módulo disponible) |
| `pacman::p_load(...)` | No hay equivalente directo: cada módulo se instala individualmente desde la librería |
| CRAN | jamovi library |
| Un paquete agrega funciones que se llaman por código | Un módulo agrega un botón nuevo en la cinta `Analyses` |
| `.libPaths()` | `+` → jamovi library → `Installed` |

## Nota sobre restricciones de red

Si la computadora tiene restricciones de red (frecuente en algunas universidades) y el botón `+` no logra conectarse a la librería en línea, existe una alternativa manual: descargar el módulo directamente desde `https://library.jamovi.org` y luego "cargarlo lateralmente" (side-load), copiando el archivo del módulo (`.jmo`, que internamente es un `.zip`) a la carpeta de módulos de jamovi en el sistema. Este es un caso poco frecuente, pero conviene saber que existe una alternativa si el instalador normal no funciona.

## Resumen

Instalar un módulo en jamovi es el equivalente de instalar y cargar un paquete de R en un solo paso: `+` → jamovi library → `Available` → `INSTALL`. Para este curso, conviene instalar **jReshape** y **jTransform** antes de llegar a la lección 08.
