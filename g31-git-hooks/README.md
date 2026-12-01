# Git: un gancho que frena tus claves antes del commit

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi y continuación de
[Que tus claves no lleguen a GitHub: .gitignore y gitleaks](../g23-gitignore-secretos/). Ahí gitleaks encontró una
clave cuando ya estaba guardada en un commit; aquí un **gancho `pre-commit`** de Git corre gitleaks **antes** de cada
commit y, si hay una clave, el commit no se crea.

## La idea: Git corre tu script antes de cada commit

Un gancho (en inglés, *hook*) es un script que Git corre solo en ciertos momentos. El que se llama `pre-commit` vive en
`.git/hooks/` de tu repositorio y Git lo corre cada vez que haces `git commit`, antes de crear el commit. Si el script
termina con error, Git cancela el commit. gitleaks termina con error cuando encuentra una clave: por eso basta una
línea.

| Paso | Comando | Qué hace |
|---|---|---|
| Ver el gancho | `cat ../pre-commit` | Muestra el script: una línea que corre gitleaks |
| Instalarlo | `cp ../pre-commit .git/hooks/` | Lo pone en la carpeta de ganchos de tu repositorio |
| Activarlo | `chmod +x .git/hooks/pre-commit` | Le da permiso de ejecución (sin él, Git lo ignora) |
| El accidente | `git add .` y `git commit -m "agrega .env"` | gitleaks encuentra la clave y Git cancela el commit |
| Comprobar | `git log --oneline` | Sigue solo el primer commit: la clave no entró |

En el video, todo se hace en un **repositorio de práctica** con una **clave FALSA** (dice EJEMPLO y FALSA y no da
acceso a nada). [`practica.sh`](practica.sh) lo arma en un paso.

## Archivos

| Archivo | Para qué |
|---|---|
| [`pre-commit`](pre-commit) | El gancho del video, listo para copiar a `.git/hooks/` de cualquier repositorio |
| [`practica.sh`](practica.sh) | Arma el repositorio del video (`practica-hook/`): un commit y un `.env` con una clave FALSA |
| [`comandos.md`](comandos.md) | Cada comando del video, lo que debe salir, los avisos y la práctica de cinco minutos |

## Antes de empezar

Necesitas **gitleaks** instalado (con Homebrew, Docker o los binarios de su página de versiones; ver
[el video anterior](../g23-gitignore-secretos/)). Compruébalo con `gitleaks version`. En Windows, todo se corre en
**Git Bash**; en Linux y Mac, en la Terminal.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Ganchos de Git (`githooks`) | https://git-scm.com/docs/githooks |
| `git commit` (opción `--no-verify`) | https://git-scm.com/docs/git-commit |
| Pro Git: «Git Hooks» | https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks |
| gitleaks (repositorio oficial) | https://github.com/gitleaks/gitleaks |
| Video anterior de esta parte | [`../g23-gitignore-secretos/`](../g23-gitignore-secretos/) |

Datos verificados el 1 de diciembre de 2026 en la documentación oficial de Git (git-scm.com: `githooks` 2.54.0 y
`git-commit` 2.55.0), el libro Pro Git y el repositorio oficial de gitleaks (versión 8.30.1). Ayemi no tiene relación
con Git, GitHub, gitleaks ni Amazon Web Services.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
