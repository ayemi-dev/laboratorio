// Tu buscador de H10, ahora como API
// con Express y el CORS de H8
import express from 'express';
import { Database } from 'node:sqlite';

// En memoria: siempre empieza igual
const db = new Database(':memory:');

// Datos falsos de práctica (los de H10)
const verbos = ['Revisar', 'Cambiar',
  'Limpiar', 'Calibrar', 'Probar',
  'Soldar', 'Medir'];
const cosas = ['el sensor', 'la bomba',
  'el motor', 'la placa', 'el relevador',
  'la pantalla', 'el cable',
  'la batería', 'el ventilador',
  'la antena', 'el teclado'];
const lugares = ['del invernadero',
  'de la bodega', 'del taller',
  'de la cocina', 'del portón',
  'de la oficina', 'del techo',
  'del patio', 'de la entrada',
  'del sótano', 'del laboratorio',
  'de la azotea', 'del garaje'];
const notas = ['', ' hoy',
  ' y anotar la lectura',
  ' y otro sensor',
  ' antes del viernes'];

// 1. Veinte mil tareas y su buscador
db.exec(`
  CREATE TABLE tareas (
    id INTEGER PRIMARY KEY,
    texto TEXT NOT NULL
  );
  CREATE VIRTUAL TABLE buscador
    USING fts5(texto);
`);
const insertar = db.prepare(`
  INSERT INTO tareas (texto)
  VALUES (?)`);
for (let i = 0; i < 20000; i++) {
  const texto = [verbos[i % 7],
    cosas[i % 11], lugares[i % 13]]
    .join(' ') + notas[i % 5];
  insertar.run(texto);
}
db.exec(`
  INSERT INTO buscador (rowid, texto)
    SELECT id, texto FROM tareas;
`);

// 2. Cada palabra, como prefijo:
// sensor pat queda "sensor"* "pat"*
function aConsulta(q) {
  const palabras = String(q ?? '')
    .match(/[\p{L}\p{N}]+/gu) ?? [];
  return palabras
    .map((p) => `"${p}"*`)
    .join(' ');
}

// 3. GET /buscar?q=sensor%20pat
const mejores = db.prepare(`
  SELECT rowid AS id, texto
  FROM buscador
  WHERE buscador MATCH ?
  ORDER BY bm25(buscador)
  LIMIT 5`);
const contar = db.prepare(`
  SELECT count(*) AS total
  FROM buscador
  WHERE buscador MATCH ?`);

const app = express();
app.set('json spaces', 2); // lo ordena

// CORS: deja pasar a tu app de React
const ORIGEN = 'http://localhost:5173';
app.use((req, res, next) => {
  res.set('Access-Control-Allow-Origin',
    ORIGEN);
  next();
});

app.get('/buscar', (req, res) => {
  const consulta = aConsulta(req.query.q);
  if (!consulta) {
    return res.json({
      total: 0, tareas: [] });
  }
  res.json({
    total: contar.get(consulta).total,
    tareas: mejores.all(consulta),
  });
});

app.listen(3000, () => {
  console.log('API en el puerto 3000');
});
