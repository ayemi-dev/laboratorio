import { Database } from 'node:sqlite';

// Abre el archivo y cuenta las tareas
const db = new Database('datos.db');

console.log('Tareas:', db.prepare(
  'SELECT count(*) AS n FROM tareas'
).get().n);
db.close();
