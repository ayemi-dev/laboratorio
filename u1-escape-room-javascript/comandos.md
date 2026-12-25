# Comandos · Escape room de JavaScript

Funciona igual en **Git Bash** o **PowerShell** (Windows) y en la **Terminal** de Mac y Linux. Cada comando va en su
propia línea: cópialo y pégalo tal cual.

## 0. Revisa que tienes Node

```bash
node --version
```

Debe responder una `v` y un número de versión. Entra a la carpeta donde guardaste `candados.js` y `comprobar.js`.

## 1. Abre los tres candados de una vez

```bash
node candados.js
```

Debe imprimir esto, renglón por renglón:

```text
'object'
0.30000000000000004
''
```

- `'object'` es la combinación del candado 1, `typeof null`.
- `0.30000000000000004` es la del candado 2, `0.1 + 0.2`.
- `''` es la del candado 3, `[] + []`: un texto vacío.

## 2. Uno por uno, en la consola de Node

Abre la consola interactiva:

```bash
node
```

Aparece el indicador `>`. Escribe cada acertijo y presiona Enter:

```js
typeof null
0.1 + 0.2
[] + []
```

Node responde `'object'`, `0.30000000000000004` y `''`. Prueba también estos dos:

```js
0.1 + 0.2 === 0.3
Math.abs(0.1 + 0.2 - 0.3) < Number.EPSILON
```

El primero da `false` y el segundo, `true`: así se comparan decimales. Para salir:

```js
.exit
```

## 3. Sin abrir la consola

Cada acertijo, en un solo comando (`-p` imprime el resultado; sin comillas, porque es texto suelto):

```bash
node -p "typeof null"
node -p "0.1 + 0.2"
node -p "([] + []).length"
```

Responden `object`, `0.30000000000000004` y `0`: el texto del candado 3 mide cero caracteres.

## 4. Comprueba el cuarto completo

```bash
node comprobar.js
```

Termina con `OK: tres candados abiertos. Saliste del cuarto.`
