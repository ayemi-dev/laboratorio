# La terminal: lee y filtra un JSON grande con jq

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi y continuación de [encuentra cualquier cosa con find y grep](../g26-terminal-buscar/). Allí `grep` buscaba texto renglón por renglón; un JSON grande suele venir **en un solo renglón**, y `grep` solo puede decirte «está en ese renglón». **jq** sí entiende el JSON: lo ordena, lo recorre y lo filtra. Se corre en **Git Bash** (Windows); en Linux y Mac funciona igual.

- **`jq length`** cuenta los elementos del arreglo; **`jq '.[0]'`** muestra el primero, ya ordenado (los arreglos empiezan en cero).
- **`.[]`** recorre todos los elementos y **`.ciudad`** toma un solo campo de cada uno.
- **`select(...)`** se queda solo con los que cumplen la condición; **`-c`** imprime cada resultado en un renglón.

## El archivo de práctica

[`envios.json`](envios.json): mil envíos de práctica (inventados), cada uno con `id`, `ciudad` y `peso` en gramos, guardados en **un solo renglón** de 41 710 caracteres, como los devuelve muchas veces una API.

## Los comandos del video

| Comando | Qué hace |
|---|---|
| `wc -c envios.json` | Cuenta los caracteres del archivo |
| `grep -c Puebla envios.json` | Cuenta los **renglones** con «Puebla»: da 1, porque todo es un renglón |
| `jq length envios.json` | Cuenta los envíos del arreglo |
| `jq '.[0]' envios.json` | Muestra el primer envío, ordenado |
| `jq '.[].ciudad' envios.json \| head -n 3` | La ciudad de cada envío (aquí, las tres primeras) |
| `jq -c '.[] \| select(.peso > 4980)' envios.json` | Solo los envíos de más de 4980 gramos, uno por renglón |

La guía completa, con cómo conseguir jq en Windows y lo que debe salir, está en [`comandos.md`](comandos.md).

## Programas y sitios

| Recurso | Enlace |
|---|---|
| jq (sitio oficial) | https://jqlang.org/ |
| Manual de jq 1.8 | https://jqlang.org/manual/ |
| Descargar jq | https://jqlang.org/download/ |
| Sumas SHA-256 de jq 1.8.2 | https://raw.githubusercontent.com/jqlang/jq/master/sig/v1.8.2/sha256sum.txt |
| Git for Windows (Git Bash) | https://gitforwindows.org/ |
| Video anterior: find y grep | [`g26-terminal-buscar/`](../g26-terminal-buscar/) |

Datos verificados el 1 de diciembre de 2026 (jq 1.8.2, publicado el 20 de junio de 2026). Ayemi no tiene relación con el proyecto jq ni con Git for Windows.

---
Guía: CC BY-SA 4.0 · Datos de práctica (`envios.json`): MIT · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
