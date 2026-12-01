import { Database } from 'node:sqlite';
import { rmSync } from 'node:fs';

// Empieza de cero en cada corrida
rmSync('datos.db', { force: true });
const db = new Database('datos.db');

// Datos falsos para practicar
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

// Veinte mil tareas en el archivo
db.exec(`CREATE TABLE tareas (
  id INTEGER PRIMARY KEY,
  texto TEXT NOT NULL
)`);
const insertar = db.prepare(`
  INSERT INTO tareas (texto)
  VALUES (?)`);
db.exec('BEGIN');
for (let i = 0; i < 20000; i++) {
  insertar.run([verbos[i % 7],
    cosas[i % 11], lugares[i % 13]]
    .join(' '));
}
db.exec('COMMIT');

console.log('Tareas:', db.prepare(
  'SELECT count(*) AS n FROM tareas'
).get().n);
db.close();
