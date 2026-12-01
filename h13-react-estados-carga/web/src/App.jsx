import { useEffect, useState } from 'react';
import { pedirTareas } from './api.js';
import { Esqueleto, Fallo, Lista } from './Caras.jsx';

export default function App() {
  const [tareas, setTareas] = useState([]);
  const [carga, setCarga] = useState(true);
  const [error, setError] = useState(false);
  const [intento, setIntento] = useState(0);

  // El efecto de H5: con intento en las
  // dependencias, reintentar vuelve a pedir
  useEffect(() => {
    let ignorar = false;
    pedirTareas()
      .then((datos) => {
        if (!ignorar) setTareas(datos);
      })
      .catch(() => {
        if (!ignorar) setError(true);
      })
      .finally(() => {
        if (!ignorar) setCarga(false);
      });
    return () => {
      ignorar = true;
    };
  }, [intento]);

  function reintentar() {
    setError(false);
    setCarga(true);
    setIntento(intento + 1);
  }

  // Cuatro caras, en este orden
  let cara;
  if (carga) {
    cara = <Esqueleto />;
  } else if (error) {
    cara = <Fallo alPulsar={reintentar} />;
  } else if (tareas.length === 0) {
    cara = <p>Aún no hay tareas.</p>;
  } else {
    cara = <Lista tareas={tareas} />;
  }

  return (
    <main aria-busy={carga}>
      <h1>Mis tareas</h1>
      {cara}
    </main>
  );
}
