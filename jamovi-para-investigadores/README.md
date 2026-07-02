# jamovi para investigadores

Curso introductorio de **jamovi**, pensado como la versión sin código de *R para investigadores*: mismo tipo de audiencia (investigadores en ciencias sociales y educación), mismo enfoque práctico basado en datos reales de investigación, pero usando una interfaz de apuntar y hacer clic en lugar de escribir código.

jamovi es un software estadístico gratuito y de código abierto, construido sobre R. Su particularidad es que, análisis por análisis, puede mostrar la sintaxis de R equivalente a lo que se hizo con el mouse — por eso este curso cierra con una lección que conecta explícitamente de regreso con R.

## A quién está dirigido

A quien haya tomado (o esté tomando) *R para investigadores* y quiera una alternativa sin programación para el mismo tipo de flujo de trabajo: importar datos, prepararlos, limpiarlos, combinarlos y describirlos con tablas y gráficos. También sirve como curso independiente para quien nunca ha programado y quiere empezar a analizar datos de inmediato.

## Estructura del curso

El temario **no** es un calco lección-por-lección del curso de R. Está reordenado siguiendo el flujo natural de trabajo en jamovi (una app sin scripts ni objetos), y agrupa lo que en R ocupaba varias lecciones (funciones, objetos) en los conceptos que sí aplican aquí (tipos de variable, módulos).

| # | Lección | Equivalente aproximado en el curso de R |
|---|---------|------------------------------------------|
| 01 | Instalación de jamovi | Instalación de R y RStudio |
| 02 | La interfaz de jamovi | Consola, Scripts y Proyectos |
| 03 | Variables y tipos de medición | Objetos de R |
| 04 | Módulos y la librería de jamovi | Paquetes y librerías |
| 05 | Importar y exportar datos | Lectura de datos |
| 06 | Manipulación de datos | Manipulación de datos con dplyr |
| 07 | Limpieza y preparación de datos | Limpieza y preparación de datos |
| 08 | Reestructurar y combinar datos | Reestructuración y combinación de datos |
| 09 | Análisis descriptivo (tablas y gráficos) | Análisis descriptivo (tablas y figuras) |
| 10 | jamovi y R | — (lección nueva, propia de jamovi) |

## Datos

Los datos usados en este curso son **sintéticos**, generados para fines didácticos (no son datos reales de ninguna institución). Viven en la carpeta `Datos/`:

- **estudiantes.csv** — dataset principal (60 casos): rendimiento académico, horas de estudio, asistencia, motivación. Se usa en casi todas las lecciones.
- **encuesta_cruda.csv** — encuesta de clima de aula "sucia" (36 casos), con los errores típicos de una recolección real: edades escritas como texto, valores perdidos codificados de formas distintas, mayúsculas/minúsculas inconsistentes, registros de prueba y una fila duplicada. Se usa en la lección de limpieza.
- **notas_lab.csv** — notas de laboratorio (48 casos) que solo cubren una parte de `estudiantes.csv` y que incluyen además 3 identificadores que no existen en el dataset principal. Se usa en la lección de combinación de tablas (joins).
- **notas_por_semana.csv** — notas de tres evaluaciones (15 casos) en formato ancho, para practicar la reestructuración a formato largo y viceversa.

## Recursos adicionales

1. [Descargar jamovi (Desktop y Cloud)](https://www.jamovi.org/download.html)
2. [Documentación oficial de jamovi](https://docs.jamovi.org)
3. [Librería de módulos de jamovi](https://www.jamovi.org/modules.html)
4. [Learning Statistics with jamovi (libro gratuito)](https://www.learnstatswithjamovi.com/)
5. [Foro de la comunidad de jamovi](https://forum.jamovi.org)
6. [Comparación de análisis: de SPSS a jamovi](https://docs.jamovi.org/spss2jamovi/s2j_Comparison_of_analyses.html) (útil también para quienes vienen de otros programas)

## Curso relacionado

Este curso es el complemento de [R para investigadores](https://github.com/desojuel/R-para-investigadores), dictado por Daniel Sojuel en la Universidad de San Carlos de Guatemala.
