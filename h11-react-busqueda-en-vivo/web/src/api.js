// La dirección de tu API, desde .env
const API = import.meta.env.VITE_API_URL;

// GET /buscar?q=...: total y 5 mejores
async function buscar(texto) {
  const url = new URL(`${API}/buscar`);
  url.searchParams.set('q', texto);
  const res = await fetch(url);
  if (!res.ok) {
    throw new Error(res.status);
  }
  return res.json();
}

export { buscar };
