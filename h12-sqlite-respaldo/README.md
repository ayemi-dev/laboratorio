# Respalda tu base SQLite y restáurala tras un borrado

Duodécimo video de la serie **Desarrollo web: stacks y frameworks** del Laboratorio Ayemi y continuación de
[SQLite, la base de datos que es un solo archivo](../h3-sqlite/) y [SQLite nivel 2: JOIN e índices](../h4-sqlite-join-indices/).
Veinte mil tareas de práctica en un archivo, un respaldo en caliente con `.backup`, un `DELETE` sin `WHERE` que las
borra todas y un `.restore` que las regresa.

## Qué hay en esta carpeta

| Archivo | Qué hace |
|---|---|
| `crear.js` | Borra `datos.db` si existe, lo crea de nuevo con la tabla `tareas (id, texto)` y le mete 20 000 tareas falsas en una sola transacción. Imprime cuántas hay |
| `contar.js` | Abre `datos.db` e imprime cuántas tareas tiene |
| `package.json` | Dos scripts: `npm start` corre `crear.js` y `npm run contar` corre `contar.js`. Sin dependencias |
| [`comandos.md`](comandos.md) | La guía paso a paso: instalar `sqlite3`, cada comando explicado y una práctica de cinco minutos |

## Córrelo

Necesitas **Node.js 26**, el programa **`sqlite3`** (cómo instalarlo en Windows, en [`comandos.md`](comandos.md)) y,
en Windows, **Git Bash**. No hay dependencias: **no corras `npm install`**. Desde esta carpeta, uno por uno:

```bash
npm start
sqlite3 datos.db ".backup respaldo.db"
ls *.db
sqlite3 datos.db "DELETE FROM tareas;"
npm run contar
sqlite3 datos.db ".restore respaldo.db"
npm run contar
```

Lo que sale (sin las líneas de `>` ni las líneas en blanco que imprime npm):

```text
$ npm start
Tareas: 20000
$ sqlite3 datos.db ".backup respaldo.db"
$ ls *.db
datos.db
respaldo.db
$ sqlite3 datos.db "DELETE FROM tareas;"
$ npm run contar
Tareas: 0
$ sqlite3 datos.db ".restore respaldo.db"
$ npm run contar
Tareas: 20000
```

`.backup`, `DELETE` y `.restore` no imprimen nada cuando salen bien.

### Notas

- **Los datos son falsos.** Se generan combinando siete verbos, once cosas y trece lugares por número de fila, sin
  azar: siempre son las mismas 20 000 tareas.
- **`.backup` y `.restore` son del programa `sqlite3`**, no de SQL: no los puedes mandar con `db.exec()` desde Node.
  Lo que va entre comillas después del nombre de la base, el programa lo corre como si lo escribieras, y termina.
- **En caliente:** `.backup` usa la interfaz de respaldo de SQLite, hecha para copiar una base en uso sin bloquearla
  todo el tiempo, y deja una copia consistente.
- **Por qué no copiar el archivo y ya:** sqlite.org dice que copiar el archivo de la base es seguro solo si no hay
  transacciones en curso mientras se copia. Con `.backup` no dependes de eso.
- **Al restaurar vuelves al momento del respaldo:** lo que cambió después se pierde. Respalda antes de cualquier cambio
  grande.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| El programa `sqlite3`, `.backup` y `.restore` | https://sqlite.org/cli.html |
| La interfaz de respaldo en línea | https://sqlite.org/backup.html |
| Copiar la base durante una transacción (sección 1.2) | https://sqlite.org/howtocorrupt.html |
| `DELETE` | https://sqlite.org/lang_delete.html |
| Descarga de `sqlite3` (Windows: `sqlite-tools-win-x64`) | https://sqlite.org/download.html |
| Módulo `node:sqlite` (Node.js 26) | https://nodejs.org/docs/latest-v26.x/api/sqlite.html |
| Videos anteriores: SQLite | [`../h3-sqlite/`](../h3-sqlite/), [`../h4-sqlite-join-indices/`](../h4-sqlite-join-indices/) y [`../h10-sqlite-fts5/`](../h10-sqlite-fts5/) |

Datos verificados el 1 de diciembre de 2026 en `sqlite.org` y en la documentación oficial de Node.js. Ayemi no tiene
relación con el proyecto SQLite, con OpenJS Foundation ni con npm, Inc.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
