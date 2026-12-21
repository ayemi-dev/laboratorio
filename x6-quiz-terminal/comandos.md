# Comandos del quiz de terminal

Todo en **Git Bash**. Los comandos van uno por renglón: cópialos tal cual.

## 0. Prepara la práctica

```bash
bash practica.sh
cd practica-quiz
```

Debe decir «Listo: practica-quiz con las carpetas fotos y proyecto».

## 1. `cd -`: regresa a la carpeta anterior

```bash
cd fotos
cd ../proyecto
cd -
```

`cd -` te lleva a la carpeta en la que estabas antes del último `cd` (Bash la guarda en `$OLDPWD`) y **escribe su ruta
completa**, algo como `/c/…/practica-quiz/fotos`. Si lo repites, vuelves a `proyecto`: alterna entre las dos.

- No es lo mismo que `cd ..`: ese **sube un nivel** (a la carpeta que contiene a la actual).
- Para ver dónde estás en cualquier momento: `pwd`.

## 2. `!!`: repite el último comando

```bash
echo hola mundo
!!
```

Bash cambia `!!` por tu comando anterior **antes** de ejecutarlo. En la terminal primero verás la línea ya cambiada
(`echo hola mundo`) y luego su resultado (`hola mundo`). Puedes sumarle algo, por ejemplo `!! | wc -c`.

- Funciona en la terminal que usas a mano (interactiva). **Dentro de un script no se expande**: ahí escribe el comando
  completo.

## 3. Ctrl+R: busca en tu historial

1. Presiona **Ctrl+R**: aparece `(reverse-i-search)`':`.
2. Escribe `hola`: mientras escribes, Bash muestra el comando más reciente que lo contiene
   (`` (reverse-i-search)`hola': echo hola mundo ``).
3. Elige qué hacer:
   - **Enter**: ejecuta ese comando.
   - **Ctrl+R otra vez**: busca una coincidencia más antigua.
   - **Esc**: deja el comando en la línea para que lo edites antes de ejecutarlo.
   - **Ctrl+G**: cancela y deja la línea como estaba.

## Práctica de cinco minutos

1. Corre `bash practica.sh` y entra con `cd practica-quiz`.
2. Ve a `fotos`, luego a `proyecto`, y usa `cd -` tres veces: ¿en qué carpeta terminas? (respuesta: `fotos`).
3. Escribe `ls fotos` y luego `!!`: ¿qué línea escribe Bash antes del resultado?
4. Con Ctrl+R, encuentra el `cd ../proyecto` escribiendo solo `proy` y ejecútalo con Enter.
5. Con Ctrl+R, encuentra `echo hola mundo`, presiona **Esc**, cambia `mundo` por `terminal` y Enter.

Para borrar la práctica: sal de la carpeta (`cd ..`) y `rm -r practica-quiz`.

## Fuentes

Manual de referencia de GNU Bash, edición 5.3 (18 de mayo de 2025), https://www.gnu.org/software/bash/manual/bash.html:
`cd` en «Bourne Shell Builtins», `OLDPWD` en «Bash Variables», `!!` en «Event Designators», la expansión del historial
en «History Expansion» y Ctrl+R en «Commands For Manipulating The History» y «Searching for Commands in the History».
Verificado el 20 de diciembre de 2026.
