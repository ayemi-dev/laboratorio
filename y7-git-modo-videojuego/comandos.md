# Comandos · Git es un videojuego

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux. Cada comando va en su propia línea:
cópialo y pégalo tal cual.

## 0. Arma el nivel

En una carpeta vacía donde tengas `practica.sh`:

```bash
bash practica.sh
cd practica-juego/mi-juego
cat nivel.txt
```

`practica.sh` crea `practica-juego/castillo.git` (el «castillo»: un remoto de práctica en tu disco, sin internet) y
`practica-juego/mi-juego`, tu repositorio, con `nivel.txt`:

```text
nivel: 1
vidas: 3
salto: normal
```

## 1. Commit: clava tu bandera

```bash
git add nivel.txt
git commit -m "Nivel 1"
```

`git add` prepara el archivo y `git commit` guarda la foto con tu mensaje. Ese es tu punto de guardado.

## 2. Rama: el camino se divide

```bash
git switch -c salto
printf 'nivel: 1\nvidas: 3\nsalto: doble\n' > nivel.txt
git commit -am "Salto doble"
```

`git switch -c salto` crea la rama `salto` y te pasa a ella. El `printf` reescribe `nivel.txt` con `salto: doble` (o
ábrelo en tu editor y cambia esa línea). `git commit -am` prepara y guarda de una vez los archivos que Git ya conocía.

Mientras tanto, en el otro camino, `main` cambia **la misma línea**:

```bash
git switch main
printf 'nivel: 1\nvidas: 3\nsalto: largo\n' > nivel.txt
git commit -am "Salto largo"
```

## 3. Merge: los caminos se juntan… y aparece el jefe

```bash
git merge salto
```

Git se detiene con un aviso de conflicto en `nivel.txt` y te pide arreglarlo y luego hacer commit. Mira el archivo:

```bash
cat nivel.txt
```

```text
nivel: 1
vidas: 3
<<<<<<< HEAD
salto: largo
=======
salto: doble
>>>>>>> salto
```

Arriba del `=======` está tu lado (`HEAD`, o sea `main`); abajo, lo que llega de `salto`.

## 4. Vence al jefe: edita el archivo

Deja `nivel.txt` como debe quedar, **sin las tres marcas**. Aquí nos quedamos con el salto doble:

```bash
printf 'nivel: 1\nvidas: 3\nsalto: doble\n' > nivel.txt
git add nivel.txt
git commit -m "Vencido"
```

(En tu editor: borra las líneas `<<<<<<< HEAD`, `salto: largo`, `=======` y `>>>>>>> salto`, y guarda.) `git add`
le dice a Git que el conflicto está resuelto y `git commit` cierra el merge.

## 5. Push: sube al castillo

```bash
git push origin main
git log --oneline --graph --all
```

`git push origin main` manda tu `main` a `castillo.git`. En el grafo ves los dos caminos que se separan y se juntan.

Para comprobar qué hay en el castillo:

```bash
git --git-dir=../castillo.git log --oneline main
```

## Todo el nivel de una vez

Desde la carpeta donde están `practica.sh` y `comprobar.sh` (sin `practica-juego` creada):

```bash
bash comprobar.sh
```

Termina con `OK: commit, switch -c, merge con conflicto, conflicto resuelto y push al castillo.`

## Practica en cinco minutos

1. Repite el nivel, pero en el paso 4 quédate con `salto: largo`.
2. Inventa tu propio conflicto: cambia `vidas: 3` en las dos ramas con números distintos.
3. Antes del merge, corre `git log --oneline --graph --all` y mira cómo se ve el camino dividido.
4. Para empezar de cero, borra la carpeta `practica-juego` y corre `bash practica.sh` otra vez.

---
Datos verificados el 21 de diciembre de 2026 en git-scm.com (`git-commit`, `git-switch` y `git-push` 2.55.0,
`git-merge` 2.54.0, `git-add` 2.56.0). Ayemi no tiene relación con Git ni con GitHub. Guía: CC BY-SA 4.0.
