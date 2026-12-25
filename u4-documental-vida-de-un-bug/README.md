# Así nace un bug

Saga G · Herramientas de desarrollador, del Laboratorio Ayemi. En el video, un falso documental de naturaleza sigue a
un bug desde que nace en una línea que nadie probó hasta que cae ante una prueba unitaria. Aquí está ese bug de verdad:
una función de Python que dice si un año es bisiesto, con una regla incompleta, y las pruebas que lo atrapan.

## El bug

```python
def es_bisiesto(anio: int) -> bool:
    """Devuelve True si el año tiene 29 de febrero."""
    return anio % 4 == 0  # la línea sin probar
```

Funciona con 2024 y con 2025, así que parece bien. Pero el calendario gregoriano tiene tres partes: es bisiesto cada
cuatro años, **menos** los que terminan en 00, **salvo** que se dividan entre 400. Por eso 2000 fue bisiesto y 1900 no.
La función solo sabe la primera parte: para ella, 1900 es bisiesto.

Entre 1600 y 2400 se equivoca en **seis** años: 1700, 1800, 1900, 2100, 2200 y 2300. Nadie lo nota hasta que una fecha
de esas pasa por el programa.

## La prueba que lo atrapa

`prueba_bisiesto.py` usa `unittest`, que viene con Python, y compara la función con `calendar.isleap`, también de la
biblioteca estándar:

```python
def test_siglo_no_bisiesto(self):
    self.assertFalse(es_bisiesto(1900))
```

Con el bug, las pruebas terminan en `FAILED (failures=7)`: la de 1900 y los seis años de la comparación. Con la regla
completa terminan en `OK`.

## Lo que dicen las fuentes oficiales

| Dato | Lo que dice la fuente | Fuente oficial |
|---|---|---|
| `unittest` | «The unittest unit testing framework was originally inspired by JUnit and has a similar flavor as major unit testing frameworks in other languages.» | [Documentación de Python, `unittest`](https://docs.python.org/3/library/unittest.html) |
| Qué es una prueba | «A test case is the individual unit of testing. It checks for a specific response to a particular set of inputs.» | misma página |
| Cómo se comprueba | «The crux of each test is a call to assertEqual() to check for an expected result; assertTrue() or assertFalse() to verify a condition […]» | misma página |
| `calendar.isleap` | «Returns True if year is a leap year, otherwise False.» | [Documentación de Python, `calendar`](https://docs.python.org/3/library/calendar.html#calendar.isleap) |
| Qué calendario usa | «The functions and classes defined in this module use an idealized calendar, the current Gregorian calendar extended indefinitely in both directions.» | [misma página](https://docs.python.org/3/library/calendar.html) |

Revisado el 24 de diciembre de 2026 (documentación de Python 3.15.3).

## Letra chica

- El documental es una animación hecha con código: el bug es una criatura inventada, su nombre en «latín» es una broma
  (*Errata bisextilis*) y no existe ninguna especie con ese nombre.
- Comparar con `calendar.isleap` sirve para aprender; en un programa real usa directamente `calendar.isleap` y deja que
  la biblioteca estándar cargue con la regla.
- Las pruebas no demuestran que no haya bugs: solo atrapan los que buscan. Por eso se prueban los casos raros (1900,
  2000) y no solo los fáciles (2024).

## Córrelo tú

Los pasos están en [`comandos.md`](comandos.md). Solo necesitas Python 3; los programas no usan internet ni cambian
nada en tu computadora: solo imprimen.
