# git worktree: dos ramas a la vez, sin stash

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi y continuación de
[Ramas, merge y pull requests](../g3-ramas-pull-request/) y
[git stash: guarda tu trabajo a medias](../g13-git-stash/). Es el mismo caso de stash: estás en tu rama con un cambio
a medias y te piden un arreglo urgente en `main`. Esta vez no guardas nada: abres `main` en otra carpeta.

## La idea: una carpeta por rama, un solo repositorio

`git worktree add` crea otra carpeta de trabajo **del mismo repositorio** y abre ahí la rama que le digas. Cada carpeta
tiene su rama y sus archivos; los commits, las ramas y la configuración se comparten.

| Paso | Comando | Qué hace |
|---|---|---|
| Ver dónde estás | `git status --short --branch` | Tu rama (`## nueva-portada`) y tus cambios sin commit (` M index.html`) |
| Abrir `main` al lado | `git worktree add ../arreglo main` | Crea la carpeta `../arreglo` con la rama `main` |
| Arreglar | `cd ../arreglo` y `git commit -am "Corrige el aviso"` | El commit queda en `main`, sin tocar tu otra carpeta |
| Volver | `cd ../mi-pagina` | Tu cambio a medias sigue ahí |
| Ver las carpetas | `git worktree list` | Cada carpeta con su commit y su rama |
| Al terminar | `git worktree remove ../arreglo` | Quita la carpeta extra (debe estar limpia) |

En el video, todo se hace en un **repositorio de práctica**: `mi-pagina`, con la rama `nueva-portada` y un cambio sin
commit, como en el video de stash. [`practica.sh`](practica.sh) lo arma en un paso, con fechas fijas.

## Archivos

| Archivo | Para qué |
|---|---|
| [`practica.sh`](practica.sh) | Arma el caso del video (`mi-pagina/`, en la rama `nueva-portada`, con trabajo a medias) |
| [`comandos.md`](comandos.md) | Cada comando del video, los avisos, cómo crear una rama nueva al abrir la carpeta y la práctica de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| `git worktree` | https://git-scm.com/docs/git-worktree |
| `git status` | https://git-scm.com/docs/git-status |
| `git commit` | https://git-scm.com/docs/git-commit |
| `git stash` (la otra salida) | https://git-scm.com/docs/git-stash |
| Videos anteriores de este caso | [`../g3-ramas-pull-request/`](../g3-ramas-pull-request/) y [`../g13-git-stash/`](../g13-git-stash/) |

Datos verificados el 1 de diciembre de 2026 en la documentación oficial de Git (git-scm.com: `git-worktree` y
`git-stash` 2.56.0, `git-status` 2.53.0 y `git-commit` 2.55.0). Ayemi no tiene relación con Git ni con GitHub.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
