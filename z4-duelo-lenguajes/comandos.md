# Comandos · El golpe final en tu terminal

En esta carpeta hay dos programas de una línea que hacen lo mismo: `pelea.py` (Python) y `pelea.js` (JavaScript). Los
dos escriben `¡Pelea!` en la terminal. No cambian nada en tu computadora: solo imprimen.

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux. Necesitas Python 3 para el primero y
Node.js para el segundo. Cada comando va en su propia línea: cópialo y pégalo tal cual. En algunas computadoras con
Windows el comando de Python se llama `py` en vez de `python`; en Mac y Linux puede llamarse `python3`.

## 1. Revisa que los tengas

```bash
python --version
```

```bash
node --version
```

Cada uno debe responder con un número de versión. Si dice «command not found», instala el que falte desde
https://www.python.org/downloads/ o https://nodejs.org/en/download y abre otra terminal.

## 2. Descarga los programas

Descarga [`pelea.py`](pelea.py) y [`pelea.js`](pelea.js) desde esta carpeta del repositorio y entra en la carpeta donde
los guardaste (por ejemplo, Descargas):

```bash
cd ~/Downloads
```

Si tu carpeta se llama distinto, cambia `Downloads` por su nombre.

## 3. Turno de Python

```bash
python pelea.py
```

Debe mostrar:

```text
¡Pelea!
```

## 4. Turno de JavaScript

```bash
node pelea.js
```

Debe mostrar:

```text
¡Pelea!
```

Mismo resultado: empate.

## 5. JavaScript en el navegador (sin instalar nada)

JavaScript también corre dentro del navegador. Abre cualquier página, presiona F12 (o Ctrl + Shift + J; en Mac,
Cmd + Option + J), entra a la pestaña **Consola**, pega esta línea y presiona Enter:

```js
console.log("¡Pelea!");
```

## Para practicar

1. Cambia el texto de los dos programas por tu nombre de equipo y vuelve a correrlos.
2. Suma dos números en cada lenguaje: `print(2 + 3)` en `pelea.py` y `console.log(2 + 3);` en `pelea.js`. Los dos
   deben mostrar `5`.
3. Prueba el tipado dinámico: en Python, `x = 5` y luego `x = "cinco"` en la siguiente línea, y al final
   `print(x)`. En JavaScript, `let x = 5;`, luego `x = "cinco";` y al final `console.log(x);`. Los dos aceptan el
   cambio de tipo.

## Si algo no sale

- **Los signos ¡ salen raros en Windows:** en Git Bash, corre antes `export PYTHONIOENCODING=utf-8` y vuelve a
  intentar. En el navegador siempre se ven bien.
- **«No such file or directory»:** no estás en la carpeta donde guardaste los archivos. Escribe `ls` para ver qué hay
  en la carpeta actual.
- **«python: command not found»:** prueba con `py` o `python3`.
