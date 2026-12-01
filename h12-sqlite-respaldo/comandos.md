# Respalda tu base SQLite y restáurala tras un borrado · la guía del video

## 1. Lo que necesitas

- **Node.js 26** (https://nodejs.org/). Trae SQLite incluido para los scripts. Comprueba la versión:

  ```bash
  node --version
  ```

- **El programa `sqlite3`**, el de línea de comandos del proyecto SQLite. Node no lo trae: `.backup` y `.restore` son
  comandos de este programa.
- Esta carpeta, con `crear.js`, `contar.js` y `package.json`. No hay dependencias: **no corras `npm install`**.

**En Windows, usa Git Bash:** los comandos de esta guía se copian tal cual.

### Instalar `sqlite3` en Windows

1. En https://sqlite.org/download.html, en la parte de Windows, descarga
   `sqlite-tools-win-x64-3540100.zip` (o el que tenga el número más nuevo).
2. Descomprímelo en una carpeta fuera de tu proyecto, por ejemplo `C:\sqlite`, de modo que quede `C:\sqlite\sqlite3.exe`.
3. En Git Bash, agrega esa carpeta al `PATH` de la sesión y comprueba:

   ```bash
   export PATH="$PATH:/c/sqlite"
   sqlite3 --version
   ```

   El `export` dura lo que dura esa ventana de Git Bash: repítelo si abres otra.

En macOS y Linux, comprueba primero con `sqlite3 --version`; si no lo tienes, está en la misma página de descargas.

## 2. Córrelo, comando por comando

Desde esta carpeta, uno por uno.

**1. Crea la base con veinte mil tareas:**

```bash
npm start
```

```text
Tareas: 20000
```

`npm start` corre `node --disable-warning=ExperimentalWarning crear.js`. El script borra `datos.db` si ya existía (así
cada corrida empieza igual), crea la tabla `tareas (id, texto)` y mete 20 000 tareas falsas. Las inserciones van entre
`BEGIN` y `COMMIT`: una sola transacción para las veinte mil, en vez de una por cada fila, que en un archivo sería mucho
más lento.

**2. Respáldala:**

```bash
sqlite3 datos.db ".backup respaldo.db"
```

No imprime nada. `sqlite3` abre `datos.db`, corre lo que va entre comillas como si lo escribieras y termina. `.backup`
copia la base completa a `respaldo.db` (si ya existía, la reemplaza). Comprueba que está:

```bash
ls *.db
```

```text
datos.db
respaldo.db
```

**3. El error:**

```bash
sqlite3 datos.db "DELETE FROM tareas;"
```

Un `DELETE` **sin `WHERE`** borra todas las filas de la tabla. Compruébalo:

```bash
npm run contar
```

```text
Tareas: 0
```

**4. Restaura:**

```bash
sqlite3 datos.db ".restore respaldo.db"
```

No imprime nada. `.restore` reemplaza el contenido de `datos.db` con el de `respaldo.db`. Compruébalo:

```bash
npm run contar
```

```text
Tareas: 20000
```

## 3. Lo que conviene recordar

- **«En caliente» quiere decir sin apagar tu app.** `.backup` usa la interfaz de respaldo en línea de SQLite: copia la
  base mientras está en uso, sin bloquearla todo el tiempo, y deja una copia consistente.
- **Copiar el archivo a mano no es lo mismo.** sqlite.org explica que copiar el archivo de la base es seguro solo si no
  hay transacciones en curso mientras se copia; si tu app está escribiendo, la copia puede salir dañada.
- **Para restaurar, cierra tu app.** `.restore` escribe sobre la base: si otro programa la tiene ocupada, `sqlite3`
  reintenta unas pocas veces y luego se rinde con un error.
- **Al restaurar vuelves al momento del respaldo.** Todo lo que cambió después se pierde. Respalda antes de cualquier
  cambio grande: una migración, un `DELETE` o un `UPDATE` a mano.
- **`.backup` y `.restore` no son SQL.** Son comandos del programa `sqlite3` (por eso empiezan con punto). Desde un
  script de Node no los puedes mandar con `db.exec()`.

## 4. Practica en cinco minutos

Parte de la base con sus 20 000 tareas y su respaldo (los pasos 1 y 2 de la sección 2).

**1. Un respaldo con fecha.** Así no pisas el de ayer:

```bash
sqlite3 datos.db ".backup respaldo-$(date +%F).db"
ls *.db
```

Aparece un archivo como `respaldo-2026-12-01.db`, con la fecha de hoy. `$(date +%F)` lo pone Git Bash antes de correr
el comando.

**2. Revisa un respaldo sin restaurarlo.** Abre el respaldo como cualquier base:

```bash
sqlite3 respaldo.db "SELECT count(*) FROM tareas;"
```

```text
20000
```

**3. Borra solo una parte y regrésala:**

```bash
sqlite3 datos.db "DELETE FROM tareas WHERE id > 15000;"
npm run contar
```

```text
Tareas: 15000
```

```bash
sqlite3 datos.db ".restore respaldo.db"
npm run contar
```

```text
Tareas: 20000
```

**4. Otra forma de copiar en caliente: `VACUUM INTO`.** Es SQL, así que también lo puedes correr desde Node con
`db.exec()`. Usa un nombre de archivo que no exista:

```bash
sqlite3 datos.db "VACUUM INTO 'copia.db';"
sqlite3 copia.db "SELECT count(*) FROM tareas;"
```

```text
20000
```

Fuentes: `https://sqlite.org/cli.html`, `https://sqlite.org/backup.html`, `https://sqlite.org/howtocorrupt.html`,
`https://sqlite.org/lang_delete.html`, `https://sqlite.org/download.html` y
`https://nodejs.org/docs/latest-v26.x/api/sqlite.html`, consultadas el 1 de diciembre de 2026.
