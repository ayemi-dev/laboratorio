# El número que hizo explotar un cohete · paso a paso

Guía del video. Todo se corre en tu computadora con Python 3 (probado con 3.12), sin instalar nada más.

## 1. Corre el ejemplo

Desde la carpeta de la guía:

```text
python desborde.py
```

Verás cinco números de 64 bits convertidos a 16 bits de dos maneras: sin validar y con `a16()`.

Para comprobar que todo da lo que dice la guía:

```text
python desborde.py --comprobar
```

Debe decir `OK: sin validar, 40000.0 se vuelve -25536; con a16(), 32767.`

## 2. Los tres renglones

```python
def a16(x):
    x = max(-32768, min(x, 32767))
    return int(x)
```

| Renglón | Qué hace |
|---|---|
| `def a16(x):` | Una función que recibe el número que quieres guardar en 16 bits |
| `x = max(-32768, min(x, 32767))` | Si `x` pasa de 32767 lo deja en 32767; si baja de −32768, en −32768 |
| `return int(x)` | Ya dentro del rango, lo convierte a entero (los decimales se cortan) |

## 3. Lo que pasa sin validar

| Renglón | Qué hace |
|---|---|
| `from ctypes import c_int16` | Trae el tipo de entero de 16 bits con signo de C |
| `c_int16(int(x)).value` | Convierte sin revisar: si no cabe, se queda con los 16 bits de abajo y da otro número |

## 4. Pruébalo

- Agrega tu propio número a `PRUEBAS` (por ejemplo `100000.0`) y vuelve a correr `python desborde.py`.
- Cambia `a16()` para que **rechace** el dato en vez de saturarlo:

```python
def a16(x):
    if not -32768 <= x <= 32767:
        raise ValueError(f"{x} no cabe en 16 bits")
    return int(x)
```

  Ojo: si rechazas, alguien tiene que atrapar ese error y decidir qué hacer. En el Ariane 5 el error no se atrapó y la
  computadora se apagó.
- ¿Cuál es el peor bug que te ha tocado? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
