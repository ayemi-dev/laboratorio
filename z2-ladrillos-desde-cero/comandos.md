# Cómo funciona el juego de ladrillos, etapa por etapa

Todo está en [`ladrillos.html`](ladrillos.html). Ábrelo con doble clic en tu navegador para jugar, y con cualquier
editor de texto para leerlo. Los números de línea son los del archivo.

## 0. El lienzo (líneas 1 a 6)

```html
<canvas width="400" height="400"></canvas>
```

Un `<canvas>` es un rectángulo de píxeles en blanco donde JavaScript puede dibujar. Este mide 400 × 400. La página no
tiene margen (`margin:0`), así que el lienzo empieza justo en la esquina de arriba a la izquierda.

## 1. Muro (líneas 7 a 26)

```js
const armar = () =>
  tonos.forEach((color, f) => {
    for (let x = 35; x < 400; x += 66)
      muro.push({ x, y: 91 + f * 26, color });
  });
```

`getContext('2d')` da el «pincel» del lienzo. `caja()` pinta un rectángulo con `fillRect`, del color de `fillStyle`.

El dibujo va por **capas**: `capas` es una lista de funciones de dibujo, `pintar()` las llama todas en orden y `capa(f)`
agrega una y vuelve a pintar. La primera capa es el fondo; cada etapa nueva se suma encima.

`armar()` recorre los cuatro colores de `tonos` (una fila por color) y, en cada fila, pone un ladrillo cada 66 píxeles:
6 por fila, 24 en total. Cada ladrillo guarda su **centro** (`x`, `y`) y su color; se dibuja de 62 × 22.

## 2. Paleta (líneas 27 a 31)

```js
addEventListener('pointermove', e =>
  [paleta, piloto] = [e.clientX - 40, null]);
```

`paleta` es la x de la esquina izquierda de la paleta (mide 80 de ancho). El evento `pointermove` llega cada vez que el
puntero (por ejemplo, el mouse) cambia de lugar. `clientX` es la x del puntero en la ventana; como el
lienzo empieza en la esquina, es también la x del juego. Restarle 40 centra la paleta en el puntero. Al moverlo,
`piloto` vale `null` y el control es tuyo.

## 3. Pelota (líneas 32 a 35)

```js
const bola = { x: 90, y: 330, vx: 3, vy: -7 };
```

La pelota es una posición (`x`, `y`, su centro) y una velocidad: cuántos píxeles avanza en cada paso en horizontal
(`vx`) y en vertical (`vy`). `vy` negativa es hacia arriba, porque en el lienzo la `y` crece hacia abajo.

## 4. Rebote (líneas 36 a 54)

```js
setInterval(() => {
  ...
}, 16);
```

`setInterval` llama a la función una y otra vez, cada 16 ms (unas 60 veces por segundo). En cada paso:

1. Si hay piloto, mueve la paleta (etapa 7).
2. La pelota avanza su velocidad.
3. **Paredes:** si sale por un lado, `vx` cambia de signo; si llega arriba, baja (`vy = 7`).
4. **Paleta:** `d` dice dónde pegó la pelota en la paleta, de −0.5 (orilla izquierda) a 0.5 (orilla derecha). Si pegó,
   sube (`vy = -7`) y sale más inclinada cuanto más lejos del centro: `vx = d * 10`.
5. **Ladrillos:** `findIndex(toca)` busca el primer ladrillo que la pelota toca (o −1 si ninguno). `splice(i, 1)` lo
   saca de la lista y devuelve lo que sacó: ese es `roto`. Si hubo `roto`, la pelota rebota.
6. Si la pelota se escapó por abajo, vuelve a aparecer en `y = 330`.
7. Corre las **reglas** de las etapas siguientes (`reglas`), dándoles `roto`, y vuelve a pintar.

## 5. Puntaje (líneas 55 a 63)

```js
reglas.push(roto => puntos += roto ? 10 : 0);
```

Una regla nueva: si en este paso se rompió un ladrillo, suma 10. `texto()` escribe en el lienzo con `fillText`, en
blanco y con la letra que le pidas; la capa nueva escribe «Puntos: N» arriba a la izquierda.

## 6. Nivel ganado (líneas 64 a 84)

```js
if (!muro.length) {
  for (let k = 0; k < 160; k++)
    chispa(200, 230, tonos[k % 4]);
  nivel++; aviso = 90; armar();
}
```

Cada **chispa** es un cuadrito con posición, velocidad al azar (`Math.random()`), color y `vida`. En cada paso avanza,
cae un poco (`vy += 0.25`) y pierde vida; cuando llega a 0, se borra.

- Cada ladrillo roto suelta 9 chispas de su color.
- Si el muro quedó vacío, salen 160 chispas de los cuatro colores desde el centro, sube el `nivel`, `aviso` vale 90
  pasos (un segundo y medio) y `armar()` pone el muro otra vez.
- Mientras `aviso` sea mayor que 0, se escribe «¡Nivel 2!» en grande (con comillas invertidas, una plantilla de texto
  que mete el número dentro).

## 7. Piloto (líneas 85 a 89)

```js
piloto = () => paleta = bola.x - 40
  + lados[puntos / 10 % 4];
```

El piloto pone la paleta bajo la pelota, pero un poco corrida: si la pelota pegara siempre en el centro, subiría
derecho para siempre. El desvío sale de la lista `lados` y cambia con cada ladrillo roto, así que la pelota sale cada
vez con otro ángulo y recorre todo el muro. No aprende ni predice: es una regla fija.

## Retos de cinco minutos

Abre `ladrillos.html` en un editor de texto, cambia lo que dice cada reto, guarda y recarga la página.

1. **Más rápido.** En la línea 54, cambia `}, 16);` por:

   ```js
   }, 10);
   ```

2. **Otra fila de ladrillos.** En la línea 12, agrega un quinto color a la lista:

   ```js
     '#22C79B', '#22CDEE', '#8E9BF2'], blanco = '#F4F7FA';
   ```

3. **Más chispas.** En la línea 70, cambia `k < 9` por `k < 30`:

   ```js
     for (let k = 0; roto && k < 30; k++)
   ```

¿Qué juego construimos después? Cuéntanos en los comentarios del video.
