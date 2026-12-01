// Las caras de la lista que no son texto
// suelto: la carga, el error y los datos

// Carga: tres filas sin texto, con la
// forma de las tareas, que pulsan
export function Esqueleto() {
  return (
    <ul aria-hidden="true">
      <li className="hueso" />
      <li className="hueso" />
      <li className="hueso" />
    </ul>
  );
}

// Error: qué pasó y cómo salir de ahí
export function Fallo({ alPulsar }) {
  return (
    <div role="alert">
      <p>No se pudieron cargar.</p>
      <button onClick={alPulsar}>
        Reintentar
      </button>
    </div>
  );
}

// Datos: la lista de H5
export function Lista({ tareas }) {
  return (
    <ul>
      {tareas.map((t) => (
        <li key={t.id}>{t.texto}</li>
      ))}
    </ul>
  );
}
