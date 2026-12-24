# Comandos · ¿Matemáticas para programar?

Funciona igual en **Git Bash** o **PowerShell** (Windows) y en la **Terminal** de Mac y Linux. Cada comando va en su
propia línea: cópialo y pégalo tal cual. Si `python` no existe, usa `python3` (Mac y Linux) o `py` (Windows).

## 0. Revisa que tienes Python

```bash
python --version
```

Debe responder `Python 3.` y algo más. Entra a la carpeta donde guardaste los cinco archivos `.py` de esta guía.

## 1. Sumar alcanza

```bash
python sumar.py
```

Debe imprimir `12`.

## 2. La lógica es decidir

```bash
python decidir.py
```

Debe imprimir `Paraguas`. Abre `decidir.py`, cambia `True` por `False`, guarda y córrelo otra vez: ya no imprime nada.
Regrésalo a `True` antes de seguir.

## 3. La computadora hace la cuenta larga

```bash
python contar.py
```

Debe imprimir `5050`: la suma del 1 al 100.

## 4. Cuando sí llegan más matemáticas

```bash
python distancia.py
```

Debe imprimir `5.0`: la distancia de un punto que se movió 3 a la derecha y 4 hacia arriba.

## 5. Comprueba los cuatro

```bash
python comprobar.py
```

Termina con `OK: cuatro respuestas, cuatro ejemplos.` Si cambiaste `decidir.py` y no lo regresaste, te dirá cuál falló.
