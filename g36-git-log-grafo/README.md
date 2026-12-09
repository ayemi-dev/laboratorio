# Tu historial de Git como mapa de metro

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi y continuación de
[Ramas, merge y pull requests](../g3-ramas-pull-request/) y
[git worktree: dos ramas a la vez, sin stash](../g30-git-worktree/). Es el mismo caso: la página `mi-pagina`, la rama
`nueva-portada` y el aviso que se corrigió en `main`. Ahora lo ves todo junto, como un mapa: cada rama es una vía y
cada unión, una estación donde dos vías se juntan.

## La idea: un comando, tres partes

```bash
git log --graph --oneline --all
```

| Parte | Qué hace |
|---|---|
| `git log` | Muestra los commits, del más nuevo al más viejo |
| `--oneline` | Un commit por renglón: el hash corto y el mensaje |
| `--graph` | Dibuja a la izquierda las vías de cada rama y dónde se unen |
| `--all` | Suma todas las ramas, no solo la que tienes abierta |

En una terminal, Git lo pinta en colores: cada vía con el suyo y, entre paréntesis, el nombre de cada rama en el
commit donde está.

## Un alias para no escribirlo

```bash
git config --global alias.grafo "log --graph --oneline --all"
```

Desde ahí, `git grafo` hace lo mismo. En el video el comando va en dos renglones, unidos con `\` al final del primero
(así cabe en la pantalla); los dos sirven igual.

En el video, todo se hace en un **repositorio de práctica**: `mi-pagina`, con cuatro ramas (`main`, `nueva-portada`,
`contacto` y `horario`). [`practica.sh`](practica.sh) lo arma en un paso, con fechas fijas: los hashes salen iguales
que en el video.

## Archivos

| Archivo | Para qué |
|---|---|
| [`practica.sh`](practica.sh) | Arma el caso del video (`mi-pagina/`, con dos ramas ya unidas a `main` y una sin unir) |
| [`comandos.md`](comandos.md) | Cada comando del video, cómo leer el grafo, los avisos y la práctica de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| `git log` (`--graph`, `--oneline`, `--all`) | https://git-scm.com/docs/git-log |
| `git config` (alias) | https://git-scm.com/docs/git-config |
| Alias de Git (libro Pro Git) | https://git-scm.com/book/en/v2/Git-Basics-Git-Aliases |
| `git merge` (`--no-ff`, que usa el script) | https://git-scm.com/docs/git-merge |
| Videos anteriores de este caso | [`../g3-ramas-pull-request/`](../g3-ramas-pull-request/) y [`../g30-git-worktree/`](../g30-git-worktree/) |

Datos verificados el 3 de diciembre de 2026 en la documentación oficial de Git (git-scm.com: `git-log` 2.56.0,
`git-config` 2.56.1 y `git-merge` 2.54.0; versión vigente de Git: 2.56.1). Ayemi no tiene relación con Git ni con
GitHub.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
