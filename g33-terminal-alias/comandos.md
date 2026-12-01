# La terminal, nivel 8 · alias y funciones, paso por paso

Todo se corre en **Git Bash** (Windows) o en la terminal de Linux, en la carpeta donde guardaste [`atajos.sh`](atajos.sh). En Mac, mira la sección «En Mac» al final.

## 1. Mira el archivo

```bash
cat atajos.sh
```

```text

# atajos de la terminal (G33)
alias sube='cd ..'
nueva() {
  mkdir -p "$1" && cd "$1"
}
```

- **`alias sube='cd ..'`**: un alias cambia una palabra por un comando fijo. Cuando escribes `sube`, Bash corre `cd ..`.
- **`nueva() { … }`**: una función. Un alias no tiene forma de usar datos en medio del comando («There is no mechanism for using arguments in the replacement text», dice el manual de Bash); una función sí: lo que escribes después de su nombre le llega como `$1`, `$2`…
- **`mkdir -p "$1" && cd "$1"`**: crea la carpeta (con `-p` no da error si ya existe) y, solo si eso salió bien (`&&`), entra. Las comillas en `"$1"` hacen que funcione con nombres que llevan espacios.
- El primer renglón vacío es a propósito: si tu `.bashrc` no termina en salto de línea, el comentario no se pega a tu último renglón.

## 2. Agrégalo a tu `.bashrc`

```bash
cat atajos.sh >> ~/.bashrc
```

**Dos signos `>`**: `>>` agrega al final del archivo. Con uno solo (`>`), el archivo se vacía antes de escribir y **perderías todo lo que tu `.bashrc` ya tenía**.

Antes de inventar un nombre, revisa que no exista ya un comando con ese nombre:

```bash
type nueva
```

Si dice `not found`, el nombre está libre.

## 3. Cárgalo en esta terminal

```bash
source ~/.bashrc
```

Las terminales que abras desde ahora lo leen solas. En Git Bash, si tienes `.bashrc` pero no `.bash_profile`, la primera vez verás un aviso («WARNING: Found ~/.bashrc but no ~/.bash_profile…») y Git for Windows crea un `.bash_profile` que carga tu `.bashrc`. Es normal.

## 4. Pruébalos

```bash
nueva proyecto
pwd
sube
pwd
```

## Lo que debe salir

- `cat atajos.sh >> ~/.bashrc`, `source ~/.bashrc`, `nueva proyecto` y `sube` no imprimen nada.
- El primer `pwd` termina en `/proyecto` (la carpeta nueva); el segundo, en la carpeta donde empezaste.
- `type sube` dice ``sube is aliased to `cd ..'`` y `type nueva` dice `nueva is a function` y muestra su cuerpo.

## Tu propio atajo

Copia la forma y cambia el nombre y los comandos:

- **Comando fijo → alias:** `alias nombre='comando completo'`
- **Comando con un dato → función:** `nombre() { comando "$1"; }` (o en varios renglones, como `nueva` en `atajos.sh`)

Después de editar tu `.bashrc`, corre `source ~/.bashrc` otra vez.

## En Mac

La Terminal de Mac usa **zsh** desde macOS 10.15. El alias y la función se escriben igual, pero van en `~/.zshrc`:

```bash
cat atajos.sh >> ~/.zshrc
source ~/.zshrc
```

Fuentes: página man oficial de Bash, `bash(1)` (secciones ALIASES, FUNCTIONS, REDIRECTION, INVOCATION y SHELL BUILTIN COMMANDS: `source` y `type`), página man de `mkdir` (GNU coreutils 9.11), el archivo `bash_profile.sh` de Git for Windows (`https://github.com/git-for-windows/build-extra/blob/main/git-extra/bash_profile.sh`), la documentación de zsh 5.9.2 (`Files` y `Functions`) y el soporte de Apple (`https://support.apple.com/en-us/102360`), consultados el 1 de diciembre de 2026.
