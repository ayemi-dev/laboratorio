// Comprueba el cuarto completo: corre candados.js con este mismo Node,
// revisa las tres combinaciones y explica qué tipo de valor salió en cada una.
// Uso: node comprobar.js

const { execFileSync } = require("node:child_process");
const path = require("node:path");

const esperado = ["'object'", "0.30000000000000004", "''"];

const salida = execFileSync(process.execPath, [path.join(__dirname, "candados.js")], {
  encoding: "utf8",
});
const renglones = salida.trim().split(/\r?\n/);

console.log(`Node ${process.version}`);

const acertijos = [
  ["typeof null", typeof null],
  ["0.1 + 0.2", 0.1 + 0.2],
  ["[] + []", [] + []],
];

let abiertos = 0;
acertijos.forEach(([codigo, valor], i) => {
  const combinacion = renglones[i];
  const ok = combinacion === esperado[i];
  if (ok) abiertos += 1;
  console.log(
    `Candado ${i + 1} · ${codigo} · combinación ${combinacion} · tipo ${typeof valor}` +
      ` · ${ok ? "abierto" : "CERRADO, se esperaba " + esperado[i]}`
  );
});

console.log(`0.1 + 0.2 === 0.3 · ${0.1 + 0.2 === 0.3}`);
console.log(`Math.abs(0.1 + 0.2 - 0.3) < Number.EPSILON · ${Math.abs(0.1 + 0.2 - 0.3) < Number.EPSILON}`);
console.log(`([] + []).length · ${([] + []).length}`);

if (abiertos !== 3 || renglones.length !== 3) {
  console.error("FALLA: algún candado no abrió.");
  process.exit(1);
}
console.log("OK: tres candados abiertos. Saliste del cuarto.");
