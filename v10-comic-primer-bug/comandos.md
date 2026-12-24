# Comandos · Caza el bug como en 1947

`bitacora.py` imprime la entrada de la bitácora de la Harvard Mark II del 9 de septiembre de 1947 con sus fuentes, y
simula un panel de 100 relés con uno trabado para que lo encuentres **por mitades**: la misma idea que usa
`git bisect` para encontrar el cambio que metió un error. No cambia nada en tu computadora y no usa internet: solo
imprime.

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux, si tienes Python 3. Cada comando va en su
propia línea: cópialo y pégalo tal cual. En algunas computadoras con Windows el comando se llama `py` en vez de
`python`; en Mac y Linux puede llamarse `python3`.

## 1. Descarga el programa

Descarga [`bitacora.py`](bitacora.py) desde esta carpeta del repositorio y entra en la carpeta donde lo guardaste
(por ejemplo, Descargas):

```bash
cd ~/Downloads
```

Si tu carpeta se llama distinto, cambia `Downloads` por su nombre.

## 2. Lee la bitácora

```bash
python bitacora.py
```

Muestra la fecha, la hora (15:45), la nota original en inglés con su traducción y los enlaces de las fuentes.

## 3. Caza el relé trabado

```bash
python bitacora.py --cazar
```

Debe mostrar:

```text
Panel de 100 relés. Uno está trabado. Busquemos por mitades.
Prueba 1: relés   1 a  50: bien. El bug está más adelante.
Prueba 2: relés  51 a  75: FALLA. El bug está aquí.
Prueba 3: relés  51 a  63: bien. El bug está más adelante.
Prueba 4: relés  64 a  69: bien. El bug está más adelante.
Prueba 5: relés  70 a  72: FALLA. El bug está aquí.
Prueba 6: relés  70 a  71: FALLA. El bug está aquí.
Prueba 7: relés  70 a  70: FALLA. El bug está aquí.
¡Encontrado! Relé 70, en 7 pruebas en vez de 100.
Como en la bitácora de 1947: relé 70... y una polilla adentro.
¿Cuál fue tu peor bug?
```

Esconde la polilla en otro relé (del 1 al 100) y vuelve a cazarla:

```bash
python bitacora.py --cazar 42
```

Si eliges uno que no existe, te pide un relé del 1 al 100.

## Sin instalar nada: en Google Colab

Abre https://colab.research.google.com, crea un cuaderno nuevo, pega todo el contenido de `bitacora.py` en una celda y
cambia la última línea, `sys.exit(main(sys.argv[1:]))`, por esta:

```python
main(["--cazar"])
```

Pulsa el botón de ejecutar de la celda. Colab es gratis y corre en el navegador, con límites de uso que pueden variar.

## Practica en cinco minutos

1. Abre `bitacora.py` y cambia `RELES = 100` por `RELES = 1000`. Caza la polilla: ¿cuántas pruebas necesitas ahora?
   (Pista: cada prueba parte el problema a la mitad.)
2. Revisa en qué prueba cambia de «bien» a «FALLA». Así trabaja `git bisect` con tus commits: marcas uno bueno y uno
   malo, y te lleva por mitades hasta el que metió el bug.

Probado el 23 de diciembre de 2026 con Python 3.12.10 en Git Bash (Windows).
