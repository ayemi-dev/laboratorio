# Tu historial como mapa de metro · los comandos del video

| Comando | Qué hace |
|---|---|
| `bash practica.sh` | Arma `mi-pagina/` con cuatro ramas: `main`, `nueva-portada` y `contacto` (ya unidas a `main`) y `horario` (sin unir) |
| `cd mi-pagina` | Entra al repositorio de práctica |
| `git log --oneline` | Un commit por renglón, en una sola fila: no se ve qué venía de qué rama, ni la rama `horario` |
| `git log --graph --oneline` | Lo mismo, con las vías dibujadas a la izquierda: dónde salió cada rama y dónde se unió |
| `git log --graph --oneline --all` | Suma todas las ramas: aparece `horario`, que todavía no se une |
| `git config --global alias.grafo "log --graph --oneline --all"` | Crea el atajo `git grafo` en tu configuración global |
| `git grafo` | Lo mismo que `git log --graph --oneline --all` |

## Cómo leer el grafo

- Cada `*` es un commit. A su derecha: el **hash corto** y el **mensaje**.
- Las líneas `|`, `/` y `\` son las **vías**: unen cada commit con el anterior. Dos vías que se separan son una rama
  que sale; dos que se juntan, una unión (*merge*).
- Entre paréntesis va el **nombre de la rama** en el commit donde está. `HEAD -> main` quiere decir que tienes abierta
  `main`.
- Lo de arriba es lo más nuevo.

## El alias en dos renglones

En el video, el alias va en dos renglones para que quepa en la pantalla. En Git Bash o en la Terminal es el mismo
comando: la `\` al final del primer renglón dice que sigue en el siguiente.

```bash
git config --global alias.grafo \
  "log --graph --oneline --all"
```

Para ver qué guardó:

```bash
git config --global --get alias.grafo
```

Para quitarlo:

```bash
git config --global --unset alias.grafo
```

## Avisos

- **`--global` cambia tu configuración de Git**, la de tu usuario, no solo la de este repositorio: el atajo sirve en
  todos tus proyectos. Si lo quieres solo en un repositorio, quita `--global` y córrelo dentro de ese repositorio.
- **Los colores** salen solos cuando la salida va a una terminal. Si guardas la salida en un archivo, Git no los
  escribe.
- **Los nombres de las ramas** entre paréntesis también salen solos en la terminal. Si no los ves, agrega
  `--decorate`.
- **El paginador:** si el historial no cabe, Git lo abre en un visor; muévete con las flechas y sal con la tecla `q`.
- **¿Por qué hay uniones si nadie hizo conflicto?** El script une las ramas con `git merge --no-ff`: así cada unión
  queda como su propio commit y se ve en el grafo, aunque Git pudiera haber avanzado en línea recta.
- El autor del repositorio de práctica («Práctica») es de práctica y solo vive en la configuración de ese repositorio:
  `practica.sh` no toca tu configuración global.

## Practica en cinco minutos (sin GitHub)

En Git Bash, la Terminal de Mac o Linux, en una carpeta de práctica vacía. Descarga [`practica.sh`](practica.sh) en
esa carpeta y córrelo:

```bash
bash practica.sh
cd mi-pagina
```

Arma el comando por partes y mira qué cambia cada vez:

```bash
git log --oneline
git log --graph --oneline
git log --graph --oneline --all
```

Crea el atajo y pruébalo:

```bash
git config --global alias.grafo "log --graph --oneline --all"
git grafo
```

Une la rama que faltaba y mira cómo se cierra su vía:

```bash
git merge --no-ff -m "Une horario" horario
git grafo
```

Ahora prueba `git grafo` en un proyecto tuyo: ¿se ve ordenado o es un enredo?
