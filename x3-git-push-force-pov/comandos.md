# Comandos · POV: hiciste git push --force a main un viernes

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux. Cada comando va en su propia línea:
cópialo y pégalo tal cual.

## 0. Arma la práctica

En una carpeta vacía donde tengas `practica.sh` y `companero.sh`:

```bash
bash practica.sh
cd practica-viernes/mi-repo
git log --oneline
```

`practica.sh` crea `practica-viernes/servidor.git` (el «servidor», un repositorio en tu disco: no hay internet de por
medio) y `practica-viernes/mi-repo` con tres commits ya subidos: «Inicio», «Login» y «Carrito listo». El autor es
«Práctica» y solo vive en ese repositorio: no toca tu configuración global.

> Si Git te abre la salida en un paginador (ves `:` abajo), sal con `q`. Para la práctica puedes apagarlo solo en esa
> ventana con `export GIT_PAGER=cat`.

## 1. El accidente

```bash
git reset --hard HEAD~2
git push --force origin main
git log --oneline origin/main
```

- `git reset --hard HEAD~2` regresa tu `main` dos commits atrás. **`--hard` sobrescribe los archivos de tu carpeta**:
  en un proyecto real, guarda antes lo que no hayas confirmado.
- `git push origin main` sin forzar se negaría: Git no reemplaza en el servidor algo que no es antecesor de lo tuyo.
  `--force` quita esa protección («It can cause the remote repository to lose commits; use it with care», dice el
  manual).
- La salida termina con un renglón con `+` y `(forced update)`. `git log --oneline origin/main` ya solo muestra
  «Inicio».

## 2. Encuentra el commit con git reflog

```bash
git reflog
```

Se lee de arriba (lo más nuevo) hacia abajo:

```text
HASH (HEAD -> main, origin/main) HEAD@{0}: reset: moving to HEAD~2
HASH HEAD@{1}: commit: Carrito listo
HASH HEAD@{2}: commit: Login
HASH (HEAD -> main, origin/main) HEAD@{3}: commit (initial): Inicio
```

(`HASH` es el hash corto de cada commit; con `practica.sh` te salen los mismos del video.) `HEAD@{1}` significa
«donde estaba HEAD hace un movimiento»: justo antes del `reset`, en «Carrito listo».

## 3. Regresa y súbelo otra vez

```bash
git reset --hard HEAD@{1}
git push origin main
git log --oneline origin/main
```

`git reset --hard HEAD@{1}` deja tu `main` en «Carrito listo». Para subirlo **no hace falta forzar**: el servidor está
en «Inicio» y lo tuyo es un avance desde ahí. El servidor vuelve a tener los tres commits.

## 4. La próxima vez que tengas que forzar: --force-with-lease

Simula que alguien del equipo sube «Pagos» mientras tú no miras, y luego intenta forzar:

```bash
cd ..
bash ../companero.sh
cd mi-repo
git push --force-with-lease origin main
```

(Si copiaste `companero.sh` dentro de `practica-viernes`, el segundo comando es `bash companero.sh`.)

`--force-with-lease` solo fuerza si el servidor sigue donde tu repositorio lo vio la última vez (tu `origin/main`).
Como alguien subió «Pagos» después, **se niega** con `[rejected]` y `(stale info)`: no pisas el trabajo de nadie. Para
traer lo nuevo y verlo:

```bash
git fetch origin
git log --oneline origin/main
```

## Avisos

- **El reflog es de tu repositorio.** Si los commits perdidos eran de otra persona y nunca estuvieron en tu computadora,
  tu reflog no los tiene; los tiene el reflog de quien los hizo.
- **No es para siempre:** las entradas de commits que ya no están en ninguna rama se pueden limpiar pasados treinta días
  (valor por omisión de `gc.reflogExpireUnreachable`).
- **Si algo hace `git fetch` por ti** en segundo plano (un editor o una tarea programada), tu `origin/main` se actualiza
  solo y `--force-with-lease` sin más detalles pierde su protección. El manual sugiere sumar `--force-if-includes`:

  ```bash
  git push --force-with-lease --force-if-includes origin main
  ```

- **Un viernes a las 18:59**, mejor no forzar nada.

## Practica en cinco minutos

1. Arma la práctica (sección 0) y repite el accidente y la recuperación (secciones 1 a 3).
2. En el paso 2, recupera con el hash en lugar de `HEAD@{1}`: `git reset --hard` seguido del hash de «Carrito listo»
   que te dio `git reflog`.
3. Haz la sección 4 y luego `git fetch origin`. Vuelve a intentar `git push --force-with-lease origin main`: ahora sí
   fuerza, porque tu `origin/main` ya conoce «Pagos»… y lo borraría. Por eso, antes de forzar, mira
   `git log --oneline origin/main`.
4. Para empezar de cero, borra la carpeta `practica-viernes` y corre `bash practica.sh` otra vez.

---
Datos verificados el 20 de diciembre de 2026 en git-scm.com (`git-push` 2.55.0, `git-reflog` 2.51.1, `git-reset`
2.54.0) y en Pro Git. Ayemi no tiene relación con Git ni con GitHub. Guía: CC BY-SA 4.0.
