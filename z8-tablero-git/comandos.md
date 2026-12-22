# Comandos: la partida paso a paso

Copia y pega **un renglón a la vez** en Git Bash (Windows) o en la Terminal (Mac y Linux), desde una carpeta vacía. Es
lo mismo que hace [`comprobar.sh`](comprobar.sh), pero viéndolo.

## 1. Salida: el tablero y dos fichas

Un remoto de práctica en tu disco y la ficha azul:

```bash
mkdir practica-tablero
cd practica-tablero
git init --bare -b main origen.git
git init -b main azul
cd azul
git config user.name "Ficha azul"
git config user.email "azul@ejemplo.invalid"
git remote add origin ../origen.git
printf 'Inicio\nTablero\n' > menu.txt
git add menu.txt
git commit -m "Agrega el menú"
git push -u origin main
```

La ficha roja es otra copia del mismo proyecto (como la de alguien de tu equipo):

```bash
cd ..
git clone origen.git roja
git -C roja config user.name "Ficha roja"
git -C roja config user.email "roja@ejemplo.invalid"
```

## 2. Escalera: rama nueva

```bash
cd azul
git switch -c menu
```

## 3. Escalera: commit pequeño

Un solo cambio, con un mensaje que dice qué hace:

```bash
printf 'Inicio\nTablero\nAyuda\n' > menu.txt
git add menu.txt
git commit -m "Agrega Ayuda al menú"
```

## 4. Escalera: pull antes de push

Vuelve a `main`, trae lo nuevo, junta tu rama y súbela:

```bash
git switch main
git pull
git merge menu
git push origin main
```

## 5. Sin pull: Git te frena

La ficha roja tiene una copia vieja (no sabe del commit de la azul). Guarda algo e intenta subirlo sin pull:

```bash
cd ../roja
printf 'Reglas del juego\n' > reglas.txt
git add reglas.txt
git commit -m "Agrega las reglas"
git push origin main
```

Git lo **rechaza**: el remoto tiene un commit que esta copia no tiene. Lo correcto aquí sería `git pull` y luego
`git push`.

## 6. Tobogán: push --force a main

Solo en esta práctica, para ver qué pasa:

```bash
git push --force origin main
git -C ../origen.git log --oneline main
```

El commit «Agrega Ayuda al menú» **ya no está** en el remoto.

## 7. De vuelta (porque la ficha azul tenía su copia)

```bash
cd ../azul
git fetch
git rebase --no-fork-point origin/main
git push origin main
git -C ../origen.git log --oneline main
git status
```

Ahora el remoto tiene los 3 commits y `git status` dice que no hay nada pendiente: **main limpio**. En un proyecto real,
si nadie tiene una copia del commit perdido, puede no haber vuelta.

## Para practicar

1. Haz otro commit pequeño en una rama nueva (`git switch -c ayuda`) y súbelo con pull antes de push.
2. Repite el paso 5 con la ficha roja, pero esta vez usa `git pull --rebase` y luego `git push origin main`.
3. Mira la historia completa con `git log --oneline --graph --all`.

Para empezar de cero, sal de la carpeta y borra `practica-tablero/`.
