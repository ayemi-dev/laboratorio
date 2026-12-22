# Git: el juego de mesa. Tres escaleras y tres toboganes

Un tablero de 30 casillas donde tu ficha avanza tirando un dado. Las buenas prácticas de Git son **escaleras** (subes);
las malas, **toboganes** (bajas). Cada tobogán tiene su escalera, la práctica que lo arregla:

| Tobogán (bajas) | Por qué baja | Escalera (subes) | El comando |
|---|---|---|---|
| Un commit que dice «arreglos» | Nadie sabe qué cambió ni se puede deshacer una sola cosa | **Commit pequeño**, un cambio con un mensaje claro | `git commit -m "Corrige menú"` |
| Trabajar sin rama, todo directo en `main` | `main` deja de ser estable mientras pruebas | **Rama nueva** para cada cambio | `git switch -c menu` |
| `push --force` a `main` | Quita la protección de Git y el remoto puede perder commits | **Pull antes de push** | `git pull` y luego `git push` |

La meta es **`main` limpio**: todo guardado, todo en el remoto y nada perdido.

Todo pasa en tu computadora, sin internet y sin cuentas: [`comprobar.sh`](comprobar.sh) crea un remoto de práctica en
tu disco y dos copias del proyecto, la **ficha azul** y la **ficha roja**. Los pasos, uno por línea, están en
[`comandos.md`](comandos.md).

Es la continuación de [`y7-git-modo-videojuego/`](../y7-git-modo-videojuego/) (commit, rama, merge, conflicto y push)
y de [`g3-ramas-pull-request/`](../g3-ramas-pull-request/).

## Lo que necesitas

- **Git** instalado (en Windows, con **Git Bash**; en Mac y Linux, la Terminal). Revisa con `git --version`.
- Una carpeta vacía con [`comprobar.sh`](comprobar.sh).

## La partida completa, de una vez

```bash
bash comprobar.sh
```

Crea `practica-tablero/`, juega las tres escaleras con la ficha azul, intenta un push sin pull con la ficha roja (Git lo
rechaza), cae en el tobogán de `push --force` (el remoto pierde un commit), lo recupera y termina con:

```text
OK: main limpio, con 3 commits en el remoto.
```

Para jugar otra vez, borra la carpeta `practica-tablero/`.

## Cada casilla, en corto

**Commit pequeño (escalera).** Un commit guarda en la historia lo que preparaste con `git add`, con tu mensaje. El libro
de Git pide que cada commit sea un cambio lógico separado, con un mensaje útil que empiece con un renglón de unos 50
caracteres en imperativo: «Corrige menú», no «arreglos». Así puedes encontrar, revisar o deshacer un solo cambio.

**Commit «arreglos» (tobogán).** Un commit enorme con un mensaje que no dice nada. Cuando algo falla, nadie sabe cuál de
todos esos cambios fue.

**Rama nueva (escalera).** `git switch -c menu` crea la rama `menu` donde estás y te pasa a ella. Lo que guardes ahí no
toca `main` hasta que lo juntes. El libro de Git llama a esto una rama de tema: corta y para una sola cosa.

**Sin rama (tobogán).** Si todo va directo a `main`, cada prueba a medias queda en la rama que debería estar estable.

**Pull antes de push (escalera).** `git pull` trae lo nuevo del remoto y lo integra a tu rama; después `git push` sube lo
tuyo. Si alguien subió algo antes que tú y no hiciste pull, Git normalmente **rechaza** tu push: es una protección.

**`push --force` a `main` (tobogán, el más largo).** `--force` quita esa protección. La documentación de Git lo dice
así: puede hacer que el remoto pierda commits; úsalo con cuidado. En la práctica, el commit de la ficha azul desaparece
del remoto y solo vuelve porque la ficha azul todavía tenía su copia.

> Si de verdad necesitas reescribir una rama compartida, Git tiene `--force-with-lease`, que se niega si el remoto
> cambió desde la última vez que lo viste. La documentación aclara que algunas de sus formas siguen siendo
> experimentales: léela antes de usarla, y nunca en `main` sin avisar a tu equipo.

**Si `git pull` te pide elegir.** Cuando tu copia y el remoto tienen commits distintos, según tu versión y tu
configuración Git puede detenerse y pedirte cómo juntarlos. `git pull --rebase` pone tus commits encima de los del
remoto. Para recuperar el commit tras el `push --force`, la práctica usa `git fetch` y
`git rebase --no-fork-point origin/main`: con `git pull --rebase`, Git descartaría ese commit porque `origin/main` ya lo
tuvo antes del tobogán.

## Fuentes

Verificadas el 22 de diciembre de 2026 (Git 2.98.0):

- `git commit`: https://git-scm.com/docs/git-commit
- `git switch`: https://git-scm.com/docs/git-switch
- `git pull`: https://git-scm.com/docs/git-pull
- `git push` (incluidos `--force` y `--force-with-lease`): https://git-scm.com/docs/git-push
- Pro Git, «Commit Guidelines»: https://git-scm.com/book/en/v2/Distributed-Git-Contributing-to-a-Project
- Pro Git, «Topic Branches»: https://git-scm.com/book/en/v2/Git-Branching-Branching-Workflows

El tablero del video es original y se dibujó con código; las escaleras y los toboganes son una mecánica tradicional de
juegos de mesa.
