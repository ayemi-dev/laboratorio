# Quiz de terminal: ¿qué hacen `cd -`, `!!` y Ctrl+R?

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi, en formato de concurso: tres comandos,
cinco segundos cada uno. Si ya viste [Atajos de terminal](../g12-terminal-atajos/), aquí los pones a prueba.

## Las respuestas

| Ronda | Atajo | Respuesta | Lo que hace en Git Bash |
|---|---|---|---|
| 1 | `cd -` | C · Va a la carpeta anterior | Cambia a `$OLDPWD`, la carpeta en la que estabas antes del último `cd`, y escribe su ruta completa |
| 2 | `!!` | A · Repite el último comando | Es una expansión del historial: se cambia por tu comando anterior antes de ejecutarse |
| 3 | Ctrl+R | D · Busca en tu historial | Búsqueda hacia atrás que avanza mientras escribes; Enter ejecuta lo que encontró |

Todo se hace en carpetas de práctica: [`practica.sh`](practica.sh) crea `practica-quiz/` con `fotos/` y `proyecto/`.
No necesitas internet ni cuentas.

## Archivos

| Archivo | Para qué |
|---|---|
| [`practica.sh`](practica.sh) | Arma `practica-quiz/` con las carpetas `fotos` y `proyecto` |
| [`comandos.md`](comandos.md) | Cada atajo del video, cómo leer lo que imprime, los avisos y la práctica de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Manual de referencia de GNU Bash (edición 5.3) | https://www.gnu.org/software/bash/manual/bash.html |
| `cd` | https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html |
| `!!` (designadores de eventos) | https://www.gnu.org/software/bash/manual/html_node/Event-Designators.html |
| Ctrl+R (`reverse-search-history`) | https://www.gnu.org/software/bash/manual/html_node/Commands-For-History.html |
| Búsqueda en el historial | https://www.gnu.org/software/bash/manual/html_node/Searching.html |
| Video anterior de esta parte | [`../g12-terminal-atajos/`](../g12-terminal-atajos/) |

Datos verificados el 20 de diciembre de 2026 en el manual oficial de GNU Bash (edición 5.3, actualizada el 18 de mayo
de 2025). Ayemi no tiene relación con el proyecto GNU ni con Git para Windows.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
