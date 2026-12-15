# fzf: encuentra cualquier archivo con cinco letras · los comandos del video

| Comando | Qué hace |
|---|---|
| `bash practica.sh` | Arma `mi-tienda/`: 40 archivos de una tienda web pequeña y un repositorio de Git vacío |
| `cd mi-tienda` | Entra al repositorio de práctica |
| `fzf` | Abre el buscador con todos los archivos de la carpeta; escribe unas letras y Enter para imprimir la ruta |
| `alias busca='fzf --select-1 --exit-0 --query'` | Crea el atajo `busca` en esta terminal |
| `busca gtcfg` | Si solo un archivo coincide con `gtcfg`, imprime su ruta sin abrir el buscador |

## Instalar fzf

En Windows, en PowerShell o en la terminal de Windows:

```text
winget install fzf
```

También está en Chocolatey (`choco install fzf`), Scoop (`scoop install fzf`) y en la
[página de versiones](https://github.com/junegunn/fzf/releases) como ejecutable (`fzf-0.75.0-windows_amd64.zip`).
Para Mac y Linux, mira la lista en el [README de fzf](https://github.com/junegunn/fzf).

Cierra y vuelve a abrir Git Bash, y comprueba:

```bash
fzf --version
```

## Cómo busca

- **Letras sueltas, en orden.** `gtcfg` encuentra `config/git.cfg` porque esas letras aparecen en ese orden en la ruta,
  aunque haya otras entre ellas. Las mismas letras en otro orden no lo encuentran.
- **Resalta lo que coincide**, así ves por qué está cada renglón en la lista.
- **Varias palabras a la vez**, separadas por espacio: `src carrito` deja los archivos que tienen las dos.
- **Muévete** con `CTRL-K` / `CTRL-J` o `CTRL-P` / `CTRL-N` y elige con Enter. Sal con `CTRL-C`, `CTRL-G` o Esc.
- En Windows, la ruta puede salir con `\` (`config\git.cfg`): es la misma.

## El alias

```bash
alias busca='fzf --select-1 --exit-0 --query'
```

Bash pone lo que escribes después del alias al final del comando: `busca gtcfg` corre
`fzf --select-1 --exit-0 --query gtcfg`.

| Opción | Qué hace |
|---|---|
| `--query` | Arranca con la búsqueda ya escrita |
| `--select-1` | Si solo un archivo coincide, no abre el buscador y te da la ruta |
| `--exit-0` | Si ninguno coincide, sale sin abrir el buscador |

Para que el alias dure, agrégalo a tu `~/.bashrc` y recárgalo (como en el
[video de alias](../g33-terminal-alias/)):

```bash
echo "alias busca='fzf --select-1 --exit-0 --query'" >> ~/.bashrc
source ~/.bashrc
```

Para quitarlo de la terminal abierta:

```bash
unalias busca
```

## Avisos

- **fzf no viene con Git Bash:** hay que instalarlo (arriba).
- En la prueba con mintty, fzf devolvió `exec: "cygpath": executable file not found in %PATH%`.
- **Se salta `.git` y `node_modules`**, así que no ves miles de archivos internos.
- **No busca dentro de los archivos**, solo sus rutas. Para buscar texto dentro, `grep` (del
  [video de buscar](../g26-terminal-buscar/)).

## Practica en cinco minutos

En Git Bash, la Terminal de Mac o Linux, en una carpeta de práctica vacía. Descarga [`practica.sh`](practica.sh) en
esa carpeta y córrelo:

```bash
bash practica.sh
cd mi-tienda
```

Abre el buscador y escribe `gtcfg`, letra por letra: mira cómo baja el contador de 40 a 1. Enter.

```bash
fzf
```

Sin abrir el buscador, mira qué deja cada grupo de letras:

```bash
fzf --filter=gtcfg
fzf --filter=gfctg
```

Crea el atajo y pruébalo:

```bash
alias busca='fzf --select-1 --exit-0 --query'
busca gtcfg
```

Ahora prueba `fzf` en un proyecto tuyo: ¿con cuántas letras llegas a tu archivo?
