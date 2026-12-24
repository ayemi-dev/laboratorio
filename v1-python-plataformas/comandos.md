# Comandos · Python en cinco saltos

Funciona igual en **Git Bash** o **PowerShell** (Windows) y en la **Terminal** de Mac y Linux. Cada comando va en su
propia línea: cópialo y pégalo tal cual. Si `python` no existe, usa `python3` (Mac y Linux) o `py` (Windows).

## 0. Revisa que tienes Python

```bash
python --version
```

Debe responder `Python 3.` y algo más. Entra a la carpeta donde guardaste `saltos.py`, `jefe.py` y `comprobar.py`.

## 1. Los cinco saltos

```bash
python saltos.py
```

Debe imprimir esto, renglón por renglón:

```text
Hola, mundo
Sigues vivo
0
1
2
¡Doble!
```

- `Hola, mundo` sale del salto 1, `print("Hola, mundo")`.
- El salto 2, `vidas = 3`, no imprime nada: solo guarda.
- `Sigues vivo` sale del salto 3, porque `vidas > 0` se cumple.
- `0`, `1` y `2` salen del salto 4: el `for` repite `print(n)` tres veces.
- `¡Doble!` sale del salto 5 cuando la última línea llama a `saltar()`.

Juega con él: abre `saltos.py`, cambia `vidas = 3` por `vidas = 0`, guarda y córrelo otra vez. Ya no sale
`Sigues vivo` ni los números. Regrésalo a `3` antes de seguir.

## 2. El jefe final

```bash
python jefe.py
```

Python se detiene antes de correr nada:

```text
  File "jefe.py", line 3
    print("¡Vencido!")
    ^^^^^
IndentationError: expected an indented block after 'if' statement on line 2
```

## 3. Vence al jefe con cuatro espacios

Abre `jefe.py` en tu editor. La línea 3 está pegada a la izquierda; ponle cuatro espacios al inicio para que quede así:

```python
vidas = 3
if vidas > 0:
    print("¡Vencido!")
```

Guarda y córrelo otra vez:

```bash
python jefe.py
```

Debe imprimir `¡Vencido!`.

## 4. Comprueba el nivel completo

```bash
python comprobar.py
```

Termina con `OK: cinco saltos y jefe vencido.` No cambia tus archivos: el jefe corregido lo prueba en una carpeta
temporal. Si ya corregiste tu `jefe.py`, te avisará que debía fallar; regrésale la línea 3 sin espacios para volver a
jugar.
