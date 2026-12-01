import { useEffect, useState } from 'react';
import { buscar } from './api.js';

export default function App() {
  const [texto, setTexto] = useState('');
  const [total, setTotal] = useState(0);
  const [tareas, setTareas] = useState([]);
  const [error, setError] = useState(false);

  // Cada letra cambia texto: el efecto
  // vuelve a pedirle a la API
  useEffect(() => {
    let ignorar = false;
    buscar(texto)
      .then((datos) => {
        if (ignorar) return;
        setTotal(datos.total);
        setTareas(datos.tareas);
        setError(false);
      })
      .catch(() => {
        if (!ignorar) setError(true);
      });
    return () => {
      ignorar = true;
    };
  }, [texto]);

  return (
    <main>
      <h1>Buscar tareas</h1>
      <input
        value={texto}
        onChange={(e) =>
          setTexto(e.target.value)}
        placeholder="Escribe para buscar"
        aria-label="Buscar tareas"
      />
      {error ? (
        <p>No se pudo buscar.</p>
      ) : (
        <p>{total} coincidencias</p>
      )}
      <ul>
        {tareas.map((t) => (
          <li key={t.id}>{t.texto}</li>
        ))}
      </ul>
    </main>
  );
}
