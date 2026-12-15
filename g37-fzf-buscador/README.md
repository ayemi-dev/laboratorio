# fzf: encuentra cualquier archivo con cinco letras

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi y continuación de
[La terminal, nivel 7: encuentra cualquier cosa con find y grep](../g26-terminal-buscar/) y
[La terminal, nivel 8: tus propios comandos con alias y funciones](../g33-terminal-alias/). Con `find` buscas por
nombre exacto o por patrón; con [fzf](https://github.com/junegunn/fzf) escribes unas letras sueltas del archivo y te
lo encuentra entre todos, mientras escribes.

## La idea: unas letras, en orden

```bash
fzf
```

Sin nada más, `fzf` lista los archivos de la carpeta donde estás (se salta `.git` y `node_modules`). Escribe unas
letras del archivo que buscas: **van en el orden en que aparecen en la ruta, aunque falten las de en medio**. fzf
resalta las que coinciden y la lista se achica con cada letra. Enter, y te imprime la ruta.

En el repositorio de práctica hay 40 archivos. Con `gtcfg` queda uno solo:

| Escribes | Quedan |
|---|---|
| (nada) | 40 |
| `g` | 13 |
| `gt` | 5 |
| `gtc` | 1: `config/git.cfg` |
| `gtcfg` | 1: `config/git.cfg` (**g**i**t** y **cfg**) |
| `gfctg` (las mismas letras en otro orden) | 0 |

## Un alias para la ruta directo

```bash
alias busca='fzf --select-1 --exit-0 --query'
busca gtcfg
```

`--query` arranca con tus letras ya escritas; `--select-1`, si solo un archivo coincide, no abre el buscador y te da
la ruta; `--exit-0`, si ninguno coincide, sale sin abrirlo. Si coinciden varios, se abre el buscador para que elijas.
Para que el alias dure, agrégalo a tu `~/.bashrc`, como en el video de alias.

## Archivos

| Archivo | Para qué |
|---|---|
| [`practica.sh`](practica.sh) | Arma el caso del video: `mi-tienda/`, con 40 archivos y un repositorio de Git vacío |
| [`comandos.md`](comandos.md) | Instalar fzf, cada comando del video, los avisos y la práctica de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| fzf (README, instalación y búsqueda) | https://github.com/junegunn/fzf |
| Manual de fzf (`--query`, `--select-1`, `--exit-0`, `--filter`) | https://github.com/junegunn/fzf/blob/master/man/man1/fzf.1 |
| Versiones de fzf (ejecutable para Windows) | https://github.com/junegunn/fzf/releases |
| Videos anteriores de la serie | [`../g26-terminal-buscar/`](../g26-terminal-buscar/) y [`../g33-terminal-alias/`](../g33-terminal-alias/) |

Datos verificados el 9 de diciembre de 2026 en github.com/junegunn/fzf (fzf 0.75.0, publicada el 7 de noviembre de
2026; licencia MIT). Ayemi no tiene relación con fzf ni con GitHub.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
