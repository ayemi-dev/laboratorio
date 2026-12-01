# La terminal · lee y filtra un JSON grande con jq, paso por paso

Todo se corre en **Git Bash** (Windows) o en la terminal de Linux o Mac, en la carpeta donde guardaste [`envios.json`](envios.json).

## 0. Consigue jq

Git Bash no trae jq. La página oficial de descarga (https://jqlang.org/download/) da estas formas para Windows:

```bash
winget install jqlang.jq
```

o, sin instalar nada, el ejecutable de jq 1.8.2 para AMD64 (`jq-windows-amd64.exe`, desde la misma página): guárdalo con el nombre `jq.exe` en una carpeta que esté en tu `PATH` (lo vimos en [variables de entorno y el PATH](../g18-terminal-variables/)). La página publica sus sumas SHA-256; la de `jq-windows-amd64.exe` 1.8.2 es:

```text
a6fc67fedaf9128a3309a1e2ebb8b986aeccf70122ee46d2cb4849e423f0c627
```

Compruébala con `sha256sum jq.exe`. Después, en una terminal nueva:

```bash
jq --version
```

En Linux y Mac, la misma página da el comando de cada sistema.

## 1. El problema: un renglón enorme

```bash
wc -c envios.json
grep -c Puebla envios.json
```

```text
41710 envios.json
1
```

`grep -c` cuenta **renglones**, no apariciones: hay 200 envíos a Puebla, pero todos están en el mismo renglón.

## 2. jq lo entiende

```bash
jq length envios.json
jq '.[0]' envios.json
```

```text
1000
{
  "id": 1,
  "ciudad": "Oaxaca",
  "peso": 3132
}
```

- **`length`**: en un arreglo, el número de elementos.
- **`.[0]`**: el primer elemento (los arreglos empiezan en cero). jq ordena la salida con sangría por omisión.
- Las comillas simples alrededor del filtro evitan que Bash toque los corchetes y la barra.

## 3. Recorre y elige un campo

```bash
jq '.[].ciudad' envios.json | head -n 3
```

```text
"Oaxaca"
"Monterrey"
"Saltillo"
```

**`.[]`** recorre todos los elementos y **`.ciudad`** toma ese campo de cada uno. `head -n 3` corta la lista (son mil). Con `-r` salen sin comillas: `jq -r '.[].ciudad' envios.json | head -n 3`.

## 4. Filtra con select

```bash
jq -c '.[] | select(.peso > 4980)' envios.json
```

```text
{"id":99,"ciudad":"Toluca","peso":4994}
{"id":409,"ciudad":"Toluca","peso":4984}
{"id":620,"ciudad":"Puebla","peso":4993}
{"id":930,"ciudad":"Puebla","peso":4983}
```

- **`|`** dentro del filtro pasa cada envío a lo que sigue.
- **`select(.peso > 4980)`** deja pasar solo los que cumplen la condición.
- **`-c`** imprime cada resultado en un renglón, en vez de ordenarlo en varios.

## Para seguir practicando

```bash
jq '[.[] | select(.ciudad == "Puebla")] | length' envios.json
jq -r '.[] | select(.peso > 4980) | .id' envios.json
```

El primero cuenta los envíos a Puebla (200); el segundo da solo los `id` de los más pesados.

## Si usas el jq.exe de Windows en Git Bash

El manual de jq indica que, con el `jq.exe` de Windows dentro de MSYS2 (Git Bash), Cygwin o WSL, jq cambia cada salto de línea por `CRLF` salvo que uses `-b` (`--binary`). En pantalla no se nota; si mandas la salida a otro programa que compara texto, agrega `-b`:

```bash
jq -b -r '.[].ciudad' envios.json | sort | uniq -c
```

Fuentes: manual de jq 1.8 (https://jqlang.org/manual/: secciones Identity, Array Index, Object Identifier-Index, Array/Object Value Iterator, Pipe, `length`, `select` y las opciones `-c`, `-r` y `-b`), la página de descarga (https://jqlang.org/download/) y las sumas SHA-256 de jq 1.8.2, consultados el 1 de diciembre de 2026.
