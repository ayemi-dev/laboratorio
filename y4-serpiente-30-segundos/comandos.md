# Cómo funciona la serpiente, pieza por pieza

Todo está en [`serpiente.html`](serpiente.html). Ábrelo con doble clic en tu navegador para jugar, y con cualquier
editor de texto para leerlo. Los números de línea son los del archivo.

## 0. El lienzo (líneas 1 a 6)

```html
<canvas width="400" height="400"></canvas>
```

Un `<canvas>` es un rectángulo de píxeles en blanco donde JavaScript puede dibujar. Este mide 400 × 400.

## 1. Tablero (líneas 7 a 22)

```js
const g = c.getContext('2d');
const N = 20, T = 20, capas = [];
```

`getContext('2d')` da el «pincel» del lienzo. `N` es el número de celdas por lado y `T` el tamaño de cada celda en
píxeles: 20 × 20 = 400, justo el ancho del lienzo.

`capas` es una lista de funciones de dibujo. `pintar()` las llama todas en orden, y `capa(f)` agrega una y vuelve a
pintar. Así cada pieza nueva se suma encima de las anteriores. `celda()` pinta un cuadro con `fillRect`, que dibuja un
rectángulo relleno con el color de `fillStyle`.

## 2. Serpiente (líneas 23 a 26)

```js
let serp = [6, 5, 4].map(x => ({ x, y: 10 }));
```

La serpiente es una lista de celdas: `{ x: 6, y: 10 }`, `{ x: 5, y: 10 }` y `{ x: 4, y: 10 }`. La primera es la
cabeza y se pinta más clara.

## 3. Comida (líneas 27 a 37)

```js
do comida = { x: azar(), y: azar() };
while (serp.some(p => igual(p, comida)));
```

`Math.random()` da un número entre 0 y 1 (sin llegar a 1); multiplicado por 20 y redondeado hacia abajo, da una
columna o fila de 0 a 19. El `do … while` repite el sorteo hasta caer en una celda que no ocupe la serpiente. La primera
comida siempre está en `{ x: 14, y: 10 }`, delante de la serpiente.

## 4. Movimiento (líneas 38 a 61)

```js
setInterval(() => {
  ...
}, 100);
```

`setInterval` llama a la función una y otra vez, cada 100 ms. En cada paso:

1. La cabeza nueva es la cabeza actual más la dirección (`mas`).
2. Si la cabeza nueva sale del tablero o pisa la serpiente (`choca`), la página se recarga y empieza de nuevo.
3. Si no, la cabeza se agrega al frente (`unshift`). Si había comida ahí, sale otra comida y la serpiente queda un
   cuadro más larga; si no, se quita la cola (`pop`) y el largo no cambia.

Las flechas del teclado llegan en `e.key` como `ArrowUp`, `ArrowDown`, `ArrowLeft` y `ArrowRight`. Al tocar una,
`piloto` vale `null` y el control es tuyo.

## 5. Puntaje (líneas 62 a 68)

```js
const puntos = serp.length - 3;
g.fillText('Puntos: ' + puntos, 12, 30);
```

La serpiente empieza con 3 celdas y crece una por comida: los puntos son su largo menos 3. `fillText` escribe el texto
en el lienzo con la letra de `g.font`.

## 6. IA simple (líneas 69 a 77)

```js
piloto = () => [...dirs]
  .sort((a, b) => costo(a) - costo(b))[0];
```

En cada paso, la IA prueba las cuatro direcciones. `costo` vale 999 si esa dirección choca y, si no, la distancia a la
comida contando celdas en horizontal más celdas en vertical. Se queda con la de menor costo. Es una IA «codiciosa»:
no planea a futuro, así que a veces se encierra sola y el juego vuelve a empezar.

## Retos de cinco minutos

Abre `serpiente.html` en un editor de texto, cambia lo que dice cada reto, guarda y recarga la página.

1. **Más rápida.** En la línea 55, cambia `}, 100);` por:

   ```js
   }, 60);
   ```

2. **Que no se dé la vuelta.** Hoy, si vas a la derecha y tocas la flecha izquierda, chocas contigo. En la línea 60,
   cambia `if (d) { piloto = null; dir = d; }` por:

   ```js
   if (d && (d.x !== -dir.x || d.y !== -dir.y)) {
     piloto = null; dir = d;
   }
   ```

3. **Otra comida.** En la línea 37, cambia `'#F0475E'` por otro color, por ejemplo:

   ```js
   capa(() => celda(comida, '#F5A524', 18));
   ```

¿Qué juego hacemos después? Cuéntanos en los comentarios del video.
