# ¿Qué hace este comando? Trivia de terminal

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi, como concurso de televisión: cinco comandos,
cuatro opciones y tres segundos para cada uno. Al revelar, el comando se corre de verdad y ves su salida. Si ya jugaste
el [quiz de terminal](../x6-quiz-terminal/) (`cd -`, `!!` y Ctrl+R), esta es la siguiente ronda.

## Las cinco preguntas

| # | Comando | Qué hace | La trampa |
|---|---|---|---|
| 1 | `ls -la` | Lista **todo** lo que hay en la carpeta, también lo oculto (lo que empieza con punto, como `.git`), en lista larga: permisos, tamaño y fecha | `-a` no es «borrar todo»: es *all*, todos |
| 2 | `cd ..` | **Sube una carpeta**: `..` es la carpeta de arriba | La anterior es `cd -`; tu carpeta de inicio, `cd` solo |
| 3 | `git status` | Te dice **qué cambió**: qué está listo para guardarse y qué archivos Git todavía no sigue. No guarda ni sube nada | Guardar es `git commit`; subir, `git push` |
| 4 | `mkdir -p src/ui/botones` | Crea **toda la ruta**, con las carpetas de en medio que falten, y no se queja si ya existen | `-p` es *parents*, no «privada» ni «permiso» |
| 5 | `grep -r PENDIENTE .` | Busca el texto **en todas las carpetas**, también las de adentro, y dice en qué archivo está | `-r` es *recursive*: no repite ni busca al revés |

Juégala en tu terminal: [`practica.sh`](practica.sh) arma una tienda de mentira con un repositorio de Git y
[`trivia.sh`](trivia.sh) te hace las cinco preguntas, lleva tu racha y, al revelar, **corre el comando de verdad** para
que veas su salida. No necesitas internet ni cuentas, y tu configuración de Git no se toca.

## Archivos

| Archivo | Para qué |
|---|---|
| [`practica.sh`](practica.sh) | Arma `practica-trivia/tienda/`: `index.html`, `app.js`, `docs/ideas.md`, `notas.txt` y un repositorio de Git sin commits |
| [`trivia.sh`](trivia.sh) | La trivia: contestas con 1, 2, 3 o 4 y ves la salida real. Con `--respuestas` corre los cinco comandos sin preguntar |
| [`comandos.md`](comandos.md) | Cada comando paso a paso, cómo leer lo que imprime y la práctica de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| GNU coreutils: `ls`, `mkdir`, `pwd` | https://man7.org/linux/man-pages/man1/ls.1.html · https://man7.org/linux/man-pages/man1/mkdir.1.html |
| Manual de GNU Bash: `cd` | https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html |
| Documentación de Git: `git status` | https://git-scm.com/docs/git-status |
| GNU grep | https://man7.org/linux/man-pages/man1/grep.1.html |
| Git para Windows (trae Git Bash) | https://gitforwindows.org/ |
| Video anterior de esta parte | [`../x6-quiz-terminal/`](../x6-quiz-terminal/) |

Datos verificados el 23 de diciembre de 2026 en las páginas de manual de GNU coreutils y GNU grep, el manual de GNU Bash
y la documentación de Git. Ayemi no tiene relación con el proyecto GNU, con Git ni con Git para Windows.

---
Guía: CC BY-SA 4.0 · Scripts: MIT · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
