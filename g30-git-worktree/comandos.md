# Dos ramas a la vez, sin stash · los comandos del video

| Comando | Qué hace |
|---|---|
| `bash practica.sh` | Arma `mi-pagina/` en la rama `nueva-portada`, con `<p>Contacto</p>` agregado sin commit |
| `cd mi-pagina` | Entra al repositorio de práctica |
| `git status --short --branch` | Muestra tu rama (`## nueva-portada`) y tus cambios en corto (` M index.html`: cambiado, sin commit) |
| `git worktree add ../arreglo main` | Crea la carpeta `../arreglo`, al lado de `mi-pagina`, y abre ahí la rama `main` |
| `cd ../arreglo` | Entra a la carpeta nueva |
| `echo "Abierto hoy" > aviso.txt` | El arreglo urgente de este caso: el aviso decía «Cerrado hoy» |
| `git commit -am "Corrige el aviso"` | Hace el commit en `main` (`-a` toma los archivos ya conocidos que cambiaron) |
| `cd ../mi-pagina` | Vuelve a tu carpeta |
| `git status --short --branch` | Tu cambio a medias sigue ahí, en `nueva-portada` |
| `git worktree list` | Cada carpeta con su commit y su rama; la principal va primero |
| `git worktree add ../otra nueva-portada` | Falla a propósito: `nueva-portada` ya está abierta en `mi-pagina` |

## Cómo leer `git worktree list`

Cada renglón es una carpeta: **la ruta completa**, el **hash** del commit donde está y, entre corchetes, **la rama**
abierta ahí. Si en lugar de rama dice `(detached HEAD)`, esa carpeta no está en ninguna rama.

## Abrir la carpeta con una rama nueva

En el video se abre una rama que ya existe (`main`). Si quieres que el arreglo vaya en su **propia rama**, créala al
mismo tiempo con `-b` (así lo hace el ejemplo de la documentación oficial):

```bash
git worktree add -b arreglo-urgente ../arreglo main
```

Eso crea la rama `arreglo-urgente` desde `main` y la abre en `../arreglo`. Después la unes como cualquier rama (con
`git merge` o con un pull request, como en el video de ramas).

## Avisos

- **Una rama, una carpeta:** si una rama ya está abierta en una carpeta, `git worktree add` se niega a abrirla en otra.
  Es lo que pasa con el último comando del video.
- **Es el mismo repositorio:** los commits, las ramas y la configuración (`git config` del repositorio) son los mismos
  en todas las carpetas. Lo que cambia en cada una es la rama abierta y los archivos sin commit.
- **Al terminar, quita la carpeta con Git**, no a mano: `git worktree remove ../arreglo`. Solo quita carpetas
  **limpias** (sin cambios ni archivos nuevos sin commit); la carpeta principal no se puede quitar.
- **Si ya la borraste a mano**, Git limpia sus datos con el tiempo, o puedes hacerlo tú con `git worktree prune`.
- **¿Stash o worktree?** `git stash` guarda tus cambios y deja tu carpeta limpia: es rápido para algo corto. Una carpeta
  aparte no toca nada de lo que tienes a medias: sirve cuando tu carpeta está muy revuelta o el arreglo va para largo.
- **El paginador:** si algún comando abre un visor porque la salida no cabe, muévete con las flechas y sal con la tecla
  `q`.
- El autor del repositorio de práctica («Práctica») es de práctica y solo vive en la configuración de ese repositorio:
  `practica.sh` no toca tu configuración global.

## Practica en cinco minutos (sin GitHub)

En Git Bash, la Terminal de Mac o Linux, en una carpeta de práctica vacía. Descarga [`practica.sh`](practica.sh) en
esa carpeta y córrelo:

```bash
bash practica.sh
cd mi-pagina
git status --short --branch
```

Abre `main` en otra carpeta, haz el arreglo y su commit:

```bash
git worktree add ../arreglo main
cd ../arreglo
echo "Abierto hoy" > aviso.txt
git commit -am "Corrige el aviso"
```

Vuelve a tu carpeta y comprueba que tu cambio a medias sigue ahí:

```bash
cd ../mi-pagina
git status --short --branch
git worktree list
```

Al terminar, quita la carpeta extra:

```bash
git worktree remove ../arreglo
```

Fuentes: documentación oficial de Git (`git-worktree`, https://git-scm.com/docs/git-worktree, versión 2.56.0;
`git-status`, https://git-scm.com/docs/git-status, versión 2.53.0; `git-commit`, https://git-scm.com/docs/git-commit,
versión 2.55.0; y `git-stash`, https://git-scm.com/docs/git-stash, versión 2.56.0), consultadas el 1 de diciembre de
2026.
