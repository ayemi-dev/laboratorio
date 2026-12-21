# 3 comandos que te hacen ver como hacker (y sí sirven)

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi, en una pantalla verde de terminal antigua.
Parece de película, pero cada comando resuelve algo de todos los días. Si ya jugaste el
[quiz de terminal](../x6-quiz-terminal/), aquí sigues con el historial.

## Los tres comandos

| # | Comando | Para qué | En Git Bash |
|---|---|---|---|
| 1 | `history \| grep docker` | Encontrar un comando viejo: deja solo los renglones de tu historial que dicen `docker`, con su número | `history` viene en Bash y `grep` en Git Bash |
| 2 | `tail -f servidor.log` | Ver un archivo **en vivo**: muestra sus últimas líneas y se queda esperando las nuevas (Ctrl+C lo detiene) | Git Bash **no trae `watch`**; `tail -f` sí |
| 3 | `find . -type d` | Ver la estructura de un proyecto: todas las carpetas desde donde estás, también las de adentro | Git Bash **no trae `tree`**; `find` sí (GNU findutils) |

Todo se practica en una tienda de mentira: [`practica.sh`](practica.sh) crea `practica-hacker/` con carpetas
inventadas, un historial inventado y un servidor falso que escribe un renglón por segundo en un registro. No necesitas
internet ni cuentas, y tu historial real no se toca.

## Archivos

| Archivo | Para qué |
|---|---|
| [`practica.sh`](practica.sh) | Arma `practica-hacker/`: `tienda/` con sus carpetas, `historial.txt` y `servidor-falso.sh` |
| [`comandos.md`](comandos.md) | Cada comando paso a paso, cómo leer lo que imprime, otra forma de hacer `watch` y la práctica de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Manual de GNU Bash: `history` | https://www.gnu.org/software/bash/manual/html_node/Bash-History-Builtins.html |
| Manual de GNU Bash: tuberías (`\|`) | https://www.gnu.org/software/bash/manual/html_node/Pipelines.html |
| GNU findutils (`find`) | https://www.gnu.org/software/findutils/ · página de manual: https://man7.org/linux/man-pages/man1/find.1.html |
| GNU grep | https://man7.org/linux/man-pages/man1/grep.1.html |
| GNU coreutils (`tail`) | https://man7.org/linux/man-pages/man1/tail.1.html |
| Git para Windows (trae Git Bash) | https://gitforwindows.org/ |
| Video anterior de esta parte | [`../x6-quiz-terminal/`](../x6-quiz-terminal/) |

Datos verificados el 20 de diciembre de 2026 en el manual de GNU Bash (edición 5.3), las páginas de manual de GNU
findutils, GNU grep y GNU coreutils, y en Git Bash (Bash 5.2, findutils 4.10, coreutils 8.32). Ayemi no tiene relación
con el proyecto GNU ni con Git para Windows.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
