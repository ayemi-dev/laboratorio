# Comandos · Atrapa el bug con una prueba unitaria

`bisiesto.py` trae una función con un bug escondido y `prueba_bisiesto.py` trae las pruebas que lo atrapan. No cambian
nada en tu computadora y no usan internet: solo imprimen.

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux, si tienes Python 3. Cada comando va en su
propia línea: cópialo y pégalo tal cual. En algunas computadoras con Windows el comando se llama `py` en vez de
`python`; en Mac y Linux puede llamarse `python3`.

## 1. Descarga los dos archivos

Descarga [`bisiesto.py`](bisiesto.py) y [`prueba_bisiesto.py`](prueba_bisiesto.py) desde esta carpeta del
repositorio, guárdalos **en la misma carpeta** y entra en ella (por ejemplo, Descargas):

```bash
cd ~/Downloads
```

Si tu carpeta se llama distinto, cambia `Downloads` por su nombre.

## 2. Mira al bug en su hábitat

```bash
python bisiesto.py
```

Debe mostrar:

```text
2024 es bisiesto
2025 no es bisiesto
1900 es bisiesto
2000 es bisiesto
```

Parece que todo está bien… pero 1900 **no** fue bisiesto.

## 3. Suelta a la prueba unitaria

```bash
python -m unittest -v prueba_bisiesto
```

Con el bug, la prueba de 1900 y la comparación con `calendar.isleap` fallan. El final debe decir:

```text
Ran 5 tests in 0.157s

FAILED (failures=7)
```

(El tiempo cambia en cada computadora.) Más arriba verás un `FAIL` por cada año en que la función se equivoca: 1700,
1800, 1900, 2100, 2200 y 2300, más el de `test_siglo_no_bisiesto`.

## 4. Corrige la línea

Abre `bisiesto.py` y cambia esta línea:

```python
    return anio % 4 == 0  # la línea sin probar
```

por esta (con los mismos cuatro espacios al inicio):

```python
    return anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0)
```

Guarda y vuelve a soltar la prueba:

```bash
python -m unittest -v prueba_bisiesto
```

Ahora debe terminar en:

```text
Ran 5 tests in 0.147s

OK
```

## Practica en cinco minutos

1. Agrega a `prueba_bisiesto.py` una prueba nueva para el año 2100, copiando `test_siglo_no_bisiesto` y cambiando el
   nombre y el año. El nombre debe empezar con `test` para que `unittest` la encuentre.
2. Vuelve a poner la línea con el bug y corre las pruebas: ¿cuántas fallan ahora?
3. Piensa en una función tuya: ¿cuál es su «1900», el caso raro que nunca probaste?

Probado el 24 de diciembre de 2026 con Python 3.12.10 en Git Bash (Windows).
