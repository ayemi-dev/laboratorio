// Escape room de JavaScript: tres candados, tres acertijos reales.
// Cada línea imprime la combinación de un candado tal como la muestra
// la consola interactiva de Node: los textos van entre comillas simples.

const { inspect } = require("node:util");

console.log(inspect(typeof null)); // candado 1
console.log(inspect(0.1 + 0.2)); // candado 2
console.log(inspect([] + [])); // candado 3
