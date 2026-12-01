// La dirección de tu API, desde .env
const API = import.meta.env.VITE_API_URL;

// GET /tareas (el pedirTareas de H5)
async function pedirTareas() {
  const res = await fetch(`${API}/tareas`);
  if (!res.ok) {
    throw new Error(res.status);
  }
  return res.json();
}

export { pedirTareas };
