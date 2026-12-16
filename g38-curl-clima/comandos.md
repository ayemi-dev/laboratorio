# curl te dibuja el clima en la terminal · los comandos del video

| Comando | Qué hace |
|---|---|
| `curl 'es.wttr.in/Oaxaca?0'` | Dibuja el clima de ahora en Oaxaca, en español |
| `curl 'es.wttr.in/Oaxaca?format=%t\n'` | Solo la temperatura de Oaxaca, en una línea |

`curl` ya viene con Git Bash, con la Terminal de Mac y con casi todo Linux. Compruébalo:

```bash
curl --version
```

En PowerShell, sin curl, el README de wttr.in propone:

```text
Invoke-RestMethod https://wttr.in
```

## Tu ciudad

- Cambia `Oaxaca` por tu ciudad. Si tiene espacios, usa `+`: `curl 'es.wttr.in/Ciudad+de+Mexico?0'`.
- **Sin ciudad** (`curl wttr.in`), wttr.in usa tu ubicación aproximada, sacada de tu IP. Úsalo en tu máquina; si
  vas a mostrar la pantalla a alguien, mejor escribe una ciudad.

## Más vistas

Las letras de vista van juntas después del `?`; las opciones con valor, separadas con `&` (por eso las comillas):

| Opción | Qué hace |
|---|---|
| `0` | Solo el clima de ahora |
| `1` | El de ahora y el pronóstico de hoy |
| `2` | El de ahora, el de hoy y el de mañana |
| `n` | Versión angosta (solo día y noche) |
| `q` | Sin el título «Pronóstico del tiempo en» |
| `T` | Sin colores |
| `F` | Sin la línea final de «Sigue a…» |
| `m` / `u` | Sistema métrico / unidades de Estados Unidos |
| `lang=es` | En español (igual que empezar con `es.`) |

Por ejemplo, el de ahora y el pronóstico de hoy, en versión angosta:

```bash
curl 'es.wttr.in/Oaxaca?1n'
```

La vista completa (sin `?0`) mide 125 columnas y la angosta 63: agranda la ventana si no te caben.

## El formato corto, con más datos

`format` arma una sola línea con las letras que elijas, cada una con `%`:

| Letra | Qué pone |
|---|---|
| `%t` | Temperatura |
| `%C` | El nombre del clima |
| `%h` | Humedad |
| `%w` | Viento |
| `%l` | El lugar |
| `%c` | El ícono del clima (es un emoji) |

```bash
curl 'es.wttr.in/Oaxaca?format=%l:+%t+%C\n'
```

El `+` es un espacio. También hay formatos ya hechos, `format=1` a `format=4`; llevan emojis, así que se ven bien o
mal según la fuente de tu terminal.

## El clima en JSON, para jq

Como en el [video de jq](../g35-jq-json/): `format=j1` da el clima en JSON, y jq saca solo lo que quieres.

```bash
curl -s 'wttr.in/Oaxaca?format=j1' | jq -r '.current_condition[0].temp_C'
```

`-s` apaga la barra de avance de curl y `-r` hace que jq imprima el número sin comillas.

## Hazlo atajo

Como en el video de alias, una función que recibe la ciudad (para la terminal abierta):

```bash
clima() { curl "es.wttr.in/$1?0"; }
clima Oaxaca
```

Para que dure, agrégala a tu `~/.bashrc` y recárgalo con `source ~/.bashrc`.

## Avisos

- **Necesita internet**: si no hay conexión, curl da un error y no dibuja nada.
- **Los números cambian**: dos llamadas seguidas pueden dar un grado distinto.
- **Algunos nombres de clima no están traducidos** y salen en inglés.
- `wttr.is` es un dominio de respaldo equivalente: `curl 'es.wttr.is/Oaxaca?0'`.

## Practica en cinco minutos

En Git Bash, la Terminal de Mac o Linux:

```bash
curl 'es.wttr.in/Oaxaca?0'
```

Ahora con tu ciudad (con `+` si tiene espacios):

```bash
curl 'es.wttr.in/Ciudad+de+Mexico?0'
```

Solo la temperatura:

```bash
curl 'es.wttr.in/Oaxaca?format=%t\n'
```

Arma tu propia línea con el lugar, la temperatura y la humedad:

```bash
curl 'es.wttr.in/Oaxaca?format=%l:+%t+%h\n'
```

Ahora prueba con la ciudad desde donde nos ves y cuéntanos qué te dibujó.
