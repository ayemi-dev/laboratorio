# grep y una expresión regular: todos los correos en una línea · los comandos del video

| Comando | Qué hace |
|---|---|
| `bash practica.sh` | Arma `mi-tienda/`: cinco archivos chicos con datos falsos |
| `cd mi-tienda` | Entra al proyecto de práctica |
| `grep -rEo --color=auto '\w+@\w+\.\w+' .` | Lista cada correo con su archivo, resaltado en color |
| `grep -rEo '\w+@\w+\.\w+' . \| wc -l` | Cuenta los correos (contando repetidos) |
| `grep -rEo '[0-9]{4}-[0-9]{2}-[0-9]{2}' . \|` y `wc -l` | Cuenta las fechas `AAAA-MM-DD` |
| `grep -Ec '\w+@\w+\.\w+' pedidos.log` | Cuenta los **renglones** de `pedidos.log` que tienen un correo |
| `grep -Eo '\w+@\w+\.\w+' pedidos.log \| wc -l` | Cuenta los **correos** de `pedidos.log` |

El comando que termina en `|` sigue en el renglón de abajo: pégalo junto, como un solo comando (o escríbelo en un
solo renglón).

En Windows, usa **Git Bash**: ya trae `grep`, sin instalar nada. Comprueba que tienes el bueno:

```bash
type grep
grep --version
```

Debe decir `grep is /usr/bin/grep` y `grep (GNU grep) …`.

## La expresión, pieza por pieza

```text
\w+@\w+\.\w+
```

| Pieza | Qué atrapa |
|---|---|
| `\w` | Una letra, un número o `_` (es lo mismo que `[_[:alnum:]]`) |
| `+` | Lo de antes, una o más veces: `\w+` es una palabra entera, como `cli01` |
| `@` | La arroba, tal cual |
| `\w+` | El dominio, como `example` |
| `\.` | **Un punto de verdad.** Sin la `\`, el `.` es cualquier carácter |
| `\w+` | La terminación, como `com` u `org` |

Las comillas simples evitan que Bash toque la `\` antes de que llegue a `grep`.

### Por qué la `\` del punto importa

El proyecto trae dos trampas: `usuario@dominio` (en `src/config.js`, sin punto) y `@pendientes` (en
`notas/reunion.md`, sin nada antes de la arroba). Ninguna es un correo y ninguna entra. Quita la `\` y mira:

```bash
grep -rEo '\w+@\w+.\w+' . | wc -l
```

Da `16`: el `.` suelto atrapa la `i` de `dominio`, y `usuario@dominio` se cuela.

## Las fechas

```text
[0-9]{4}-[0-9]{2}-[0-9]{2}
```

| Pieza | Qué atrapa |
|---|---|
| `[0-9]` | Un dígito |
| `{4}` | Lo de antes, exactamente 4 veces: el año |
| `-` | El guion, tal cual |
| `[0-9]{2}` | Dos dígitos: el mes, y luego el día |

`2027/01/10`, en las notas, lleva diagonales: no entra. Para que entre también, cambia cada `-` por `[-/]`:

```bash
grep -rEo '[0-9]{4}[-/][0-9]{2}[-/][0-9]{2}' . | wc -l
```

## `-c` contra `-o`

`-c` cuenta **renglones** que coinciden, uno por archivo. `-o` saca **cada coincidencia** en su renglón, y `wc -l` las
cuenta. Si un renglón tiene dos correos, `-c` lo cuenta una vez:

```bash
grep -Ec '\w+@\w+\.\w+' pedidos.log
grep -Eo '\w+@\w+\.\w+' pedidos.log | wc -l
```

Dan `4` y `6`. Con `-r`, `-c` da un número por archivo:

```bash
grep -rEc '\w+@\w+\.\w+' .
```

## Correos distintos

`15` cuenta repetidos (el mismo cliente aparece en el CSV y en los pedidos). Para contar cada correo una sola vez,
quita el nombre del archivo con `-h` y deja uno de cada uno con `sort -u`:

```bash
grep -rhEo '\w+@\w+\.\w+' . | sort -u | wc -l
```

Da `10`.

## Avisos

- **No atrapa todos los correos del mundo.** `\w` no incluye el punto ni el guion: `nombre.apellido@example.com`
  sale como `apellido@example.com`, y en `tienda@example.com.mx` se queda sin el `.mx`. Una versión más amplia:

  ```bash
  grep -rEo '[[:alnum:]._%+-]+@[[:alnum:].-]+\.[[:alpha:]]+' .
  ```

  Para validar correos de verdad (por ejemplo, en un formulario), una expresión no basta.
- **Rangos como `[a-z]`:** fuera del idioma C su resultado no está garantizado. Por eso aquí se usan `\w`,
  `[[:alnum:]]` y `[0-9]`.
- **`-E` hace falta.** Sin ella, `grep` lee la expresión como básica, donde `+` y `{4}` son caracteres comunes.
- **Número de renglón:** `-n` lo agrega, útil para ir directo al lugar:

  ```bash
  grep -rEn '\w+@\w+\.\w+' notas
  ```

- **Si no encuentra nada**, `grep` no imprime nada y termina con código 1; `wc -l` da `0`.

## Practica en cinco minutos

En Git Bash, la Terminal de Mac o Linux, en una carpeta de práctica vacía. Descarga [`practica.sh`](practica.sh) en
esa carpeta y córrelo:

```bash
bash practica.sh
cd mi-tienda
```

¿Cuántos correos crees que hay? Cuéntalos:

```bash
grep -rEo '\w+@\w+\.\w+' . | wc -l
```

Míralos en color, con su archivo:

```bash
grep -rEo --color=auto '\w+@\w+\.\w+' .
```

Ahora las fechas:

```bash
grep -rEo '[0-9]{4}-[0-9]{2}-[0-9]{2}' . | wc -l
```

Compara `-c` y `-o` en `pedidos.log`:

```bash
grep -Ec '\w+@\w+\.\w+' pedidos.log
grep -Eo '\w+@\w+\.\w+' pedidos.log | wc -l
```

Quita la `\` del punto y mira qué se cuela:

```bash
grep -rEo '\w+@\w+.\w+' .
```

Ahora prueba en una carpeta tuya: ¿qué buscarías tú en tus archivos?
