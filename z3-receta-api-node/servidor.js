// Receta: tu primera API (Laboratorio Ayemi)
// Ingredientes: Node.js, el módulo http, una ruta GET y un JSON.
const http = require("node:http");

const platillo = {
  platillo: "Tu primera API",
  chef: "Laboratorio Ayemi",
  ingredientes: ["Node.js", "módulo http", "ruta GET", "JSON"],
  listo: true,
};

const servidor = http.createServer((pedido, respuesta) => {
  if (pedido.method === "GET" && pedido.url === "/receta") {
    respuesta.writeHead(200, { "Content-Type": "application/json; charset=utf-8" });
    respuesta.end(JSON.stringify(platillo, null, 2));
    return;
  }
  respuesta.writeHead(404, { "Content-Type": "application/json; charset=utf-8" });
  respuesta.end(JSON.stringify({ error: "Esa receta no existe" }));
});

servidor.listen(3000, () => {
  console.log("Cocinando en http://localhost:3000/receta");
});
