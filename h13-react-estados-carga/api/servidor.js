// API de práctica de H13: tareas falsas
// y una red lenta a propósito
import express from 'express';

// Con npm run vacia, arranca sin tareas
const vacia = process.argv.includes('--vacia');

// Datos falsos de práctica
const textos = [
  'Revisar la bomba del sótano',
  'Calibrar el sensor del patio',
  'Cambiar el cable del taller',
  'Probar la antena de la azotea',
  'Limpiar el ventilador del garaje',
];
const tareas = vacia ? [] : textos.map(
  (texto, i) => ({ id: i + 1, texto }));

// Red lenta a propósito: así se alcanza
// a ver la carga (en local tarda casi 0)
const RETRASO = 1500;

const app = express();

// CORS: deja pasar a tu app de React
const ORIGEN = 'http://localhost:5173';
app.use((req, res, next) => {
  res.set('Access-Control-Allow-Origin',
    ORIGEN);
  next();
});

// GET /tareas: la lista, después del retraso
app.get('/tareas', (req, res) => {
  setTimeout(() => res.json(tareas), RETRASO);
});

app.listen(3000, () => {
  console.log(
    `API en el puerto 3000 (${tareas.length} tareas)`);
});
