# Git es un videojuego: commit, rama, merge, conflicto y push en un solo nivel

Cinco comandos de Git contados como un nivel de plataformas:

| En el juego | En Git | El comando |
|---|---|---|
| **Punto de guardado** con bandera | Un commit guarda una foto de tus archivos en la historia | `git commit -m "Nivel 1"` |
| **El camino se divide** en dos | Una rama nueva para probar algo sin tocar `main` | `git switch -c salto` |
| **Los caminos se juntan** | `merge` trae a tu rama lo que hiciste en la otra | `git merge salto` |
| **El jefe final** | Un conflicto: las dos ramas cambiaron la misma línea | editas el archivo, `git add` y `git commit` |
| **Subir al castillo** | `push` manda tu rama al repositorio remoto | `git push origin main` |

Todo pasa en tu computadora, sin internet y sin cuentas: [`practica.sh`](practica.sh) crea un remoto de práctica en tu
disco (el «castillo») y tu repositorio con `nivel.txt`. Los pasos, uno por línea, están en [`comandos.md`](comandos.md).

Es la continuación de [`g3-ramas-pull-request/`](../g3-ramas-pull-request/) y
[`g8-conflictos-merge/`](../g8-conflictos-merge/).

## Lo que necesitas

- **Git** instalado (en Windows, con **Git Bash**; en Mac y Linux, la Terminal). Revisa con `git --version`.
- Una carpeta vacía con [`practica.sh`](practica.sh) y [`comprobar.sh`](comprobar.sh).

## El nivel, en corto

```bash
bash practica.sh
cd practica-juego/mi-juego
```

Luego sigue [`comandos.md`](comandos.md): cinco zonas, del primer commit al castillo.

¿Quieres ver el nivel completo de una vez? Desde la carpeta donde están los dos scripts (sin haber corrido
`practica.sh` antes):

```bash
bash comprobar.sh
```

Corre los mismos comandos en orden, revisa cada paso (que el merge se detenga en conflicto, que aparezcan las tres
marcas, que no quede ninguna al resolver y que el castillo reciba tu `main`) y termina con `OK`.

## Cómo funciona cada zona

**Commit (la bandera).** `git add nivel.txt` pone el archivo en el área de preparación y `git commit -m "Nivel 1"` crea
un commit con lo preparado y tu mensaje. Si algo sale mal después, ese punto sigue en la historia.

**Rama (el camino se divide).** `git switch -c salto` crea la rama `salto` donde estás y te cambia a ella. Lo que guardes
ahí no toca `main` hasta que lo juntes.

**Merge (los caminos se juntan).** Desde `main`, `git merge salto` trae los commits de `salto`. Si cada rama cambió
partes distintas, Git las junta solo.

**Conflicto (el jefe final).** En la práctica, las dos ramas cambiaron **la misma línea** de `nivel.txt` (`salto: largo`
en `main`, `salto: doble` en `salto`). Git no adivina cuál quieres: se detiene y marca la zona con
`<<<<<<<`, `=======` y `>>>>>>>`. Lo de arriba del `=======` es tu lado (`HEAD`, aquí `main`); lo de abajo, lo que llega
de `salto`. Se vence así: dejas el archivo como debe quedar, sin marcas, y luego `git add` y `git commit`.

**Push (subir al castillo).** `git push origin main` manda tu `main` al remoto `origin`, que en la práctica es
`castillo.git`, en tu disco. En un proyecto real, `origin` suele estar en GitHub, GitLab u otro servidor.

## Para tomar en cuenta

- **`practica.sh` no toca tu configuración global:** el autor «Jugador» y el estilo de marcas quedan solo en
  `practica-juego/mi-juego`.
- **Si Git te abre un editor** al hacer commit, es porque faltó `-m "mensaje"`. En Vim, sal con `Esc` y luego `:q!`.
- **Para empezar de cero:** borra la carpeta `practica-juego` y corre `bash practica.sh` otra vez.
- ¿Qué comando de Git te da más miedo? Cuéntanos en los comentarios del video.

---
Datos verificados el 21 de diciembre de 2026 en la documentación oficial de Git en git-scm.com (`git-commit`,
`git-switch` y `git-push` actualizados en 2.55.0, `git-merge` en 2.54.0, `git-add` en 2.56.0; última versión publicada:
2.56.1). Ayemi no tiene relación con Git, GitHub ni GitLab. Guía: CC BY-SA 4.0.
