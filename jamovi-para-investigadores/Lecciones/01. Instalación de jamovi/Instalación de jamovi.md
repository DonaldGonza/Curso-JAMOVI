# Instalación de jamovi

## ¿Qué es jamovi?

jamovi es un software estadístico gratuito y de código abierto. Se puede pensar como una alternativa a SPSS: en lugar de escribir código, se trabaja con una hoja de datos tipo hoja de cálculo y menús de análisis, y los resultados (tablas, gráficos) aparecen en un panel al costado. Por debajo, jamovi está construido sobre R: cada análisis que se hace con el mouse tiene una línea de código de R equivalente, que se puede ver activando el "modo sintaxis" (esto se retoma en la última lección del curso).

jamovi es desarrollado por una comunidad académica y es de uso libre para cualquier propósito (licencia AGPL3). No tiene versión "de prueba" ni versión "completa": todo el programa es gratuito, siempre.

## Dos formas de usar jamovi

Antes de instalar nada, conviene saber que existen dos formas de usar jamovi, y ambas son igual de "oficiales":

- **jamovi Cloud**: se usa desde el navegador, sin instalar nada. Basta con crear una cuenta en [cloud.jamovi.org](https://cloud.jamovi.org). Es útil para trabajar desde cualquier computadora (por ejemplo, en un laboratorio de cómputo) o para colaborar con otras personas sobre el mismo archivo. El plan gratuito ("Guest") no requiere tarjeta de crédito.
- **jamovi Desktop**: se instala en la computadora y funciona completamente sin conexión a internet. Los datos nunca salen de la computadora. Es la opción recomendada para trabajar con datos sensibles (por ejemplo, datos de investigación con participantes humanos) y es la que se usa a lo largo de este curso.

Ambas versiones son el mismo programa: un archivo de jamovi (`.omv`) creado en una se puede abrir sin problema en la otra.

## Instalación de jamovi Desktop

### Windows

jamovi está disponible para Windows Vista (64 bits) en adelante.

1. Ir a la [página de descargas](https://www.jamovi.org/download.html) y descargar el instalador para Windows.
2. Hacer doble clic en el archivo descargado y seguir el asistente de instalación (es un proceso estándar, igual al de cualquier otro programa de Windows).

**Nota para computadoras institucionales o universitarias:** en algunos casos, las políticas de seguridad de TI bloquean la instalación de programas nuevos. Para esos casos, jamovi ofrece una versión `.zip` que no requiere instalación: se descarga, se descomprime en cualquier carpeta, y se ejecuta `jamovi.exe` dentro de la carpeta `bin`. Si aun así no funciona, es un tema para plantear con el área de soporte técnico de la institución.

### macOS

jamovi está disponible para macOS 10.9 (Mavericks) en adelante.

1. Descargar el archivo `.dmg` desde la [página de descargas](https://www.jamovi.org/download.html).
2. Abrir el archivo descargado: se abrirá una ventana con el ícono de jamovi.
3. Arrastrar el ícono de jamovi a la carpeta "Aplicaciones" (el gesto habitual de "arrastrar y soltar" para instalar en macOS).
4. jamovi quedará disponible en Aplicaciones como cualquier otro programa instalado.

jamovi para macOS tiene actualización automática: el propio programa avisa cuando hay una versión nueva disponible (se puede revisar manualmente desde el menú ☰ en la esquina superior derecha de la ventana).

### Linux y Chromebooks

jamovi está disponible para distribuciones de Linux compatibles con *flatpak* (la mayoría) y para Chromebooks, a través de Flathub.

Si es la primera vez que se usa flatpak, conviene seguir la guía de instalación en la [página de jamovi en Flathub](https://flathub.org/apps/details/org.jamovi.jamovi). Quien ya tiene flatpak configurado puede instalar jamovi directamente desde la terminal:

```
flatpak install flathub org.jamovi.jamovi
```

Y actualizarlo más adelante con:

```
flatpak update
```

## Verificar que la instalación funcionó

Al abrir jamovi por primera vez debería aparecer una hoja de datos vacía a la izquierda y un panel de resultados vacío a la derecha (esto se explica en detalle en la siguiente lección). Si esa pantalla aparece, la instalación fue exitosa.

## Actualizaciones

jamovi se actualiza con cierta frecuencia (nuevas versiones suelen salir varias veces al año). No es necesario perseguir cada actualización, pero conviene tener una versión relativamente reciente, sobre todo porque los módulos de la librería (que se instalan aparte, ver la lección 04) a veces requieren una versión mínima de jamovi para funcionar.

- En Windows y Linux, basta con volver a descargar el instalador más reciente desde la página de descargas cuando se desee actualizar.
- En macOS, jamovi puede avisar automáticamente cuando hay una versión nueva.

## Resumen

| Opción | Instalación | Conexión a internet | Datos |
|---|---|---|---|
| jamovi Cloud | Ninguna (navegador) | Requerida | En la nube |
| jamovi Desktop | Un instalador, una vez | No requerida para trabajar | En la computadora local |

Para este curso se recomienda **jamovi Desktop**, ya que los ejercicios usan archivos de datos guardados localmente (carpeta `Datos/` de este repositorio) y no requieren conexión a internet en ningún momento.