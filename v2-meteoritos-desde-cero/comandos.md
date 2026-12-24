# Cómo funciona el juego de meteoritos, etapa por etapa

Todo está en [`meteoritos.html`](meteoritos.html). Ábrelo con doble clic en tu navegador para jugar, y con cualquier
editor de texto para leerlo. Los números de línea son los del archivo.

## 0. El lienzo (líneas 1 a 6)

```html
<canvas width="400" height="400"></canvas>
```

Un `<canvas>` es un rectángulo de píxeles donde JavaScript puede dibujar. Este mide 400 × 400. La página no tiene
margen (`margin:0`), así que el lienzo empieza justo en la esquina de arriba a la izquierda.

## 1. Cielo (líneas 7 a 26)

```js
reglas.push(() => t++, () => cielo.forEach(
  s => s.y = (s.y + s.z * ritmo / 2) % 400));
```

`getContext('2d')` da el «pincel» del lienzo y `caja()` pinta un rectángulo con `fillRect`, del color de `fillStyle`.

El juego se arma con dos listas:

- `capas`: funciones de **dibujo**. `pintar()` las llama todas en orden y `capa(f)` agrega una y vuelve a pintar.
- `reglas`: funciones que **cambian** el juego. `setInterval` las corre todas cada 16 ms (unas 60 veces por segundo) y
  luego pinta.

Cada estrella tiene una capa `z` de 1 a 3: las de la capa 3 son más grandes, más claras y bajan más rápido. Eso es el
**paralaje**: lo cercano se mueve más que lo lejano, y parece que la nave avanza. El `% 400` (operador resto) regresa
arriba la estrella que sale por abajo.

## 2. Nave (líneas 27 a 37)

```js
addEventListener('pointermove', e =>
  [nave.x, piloto] = [e.clientX, null]);
```

El evento `pointermove` llega cada vez que el puntero (por ejemplo, el mouse) cambia de lugar. `clientX` es la x del
puntero en la ventana; como el lienzo empieza en la esquina, es también la x del juego. Al moverlo, `piloto` vale
`null` y el control es tuyo.

La nave son tres rectángulos: cuerpo, alas y una llama cuyo largo cambia con `t % 9`, así que parpadea.

## 3. Meteoritos (líneas 38 a 52)

```js
if (t % 20 == 0) rocas.push(roca());
```

Cada 20 pasos nace un meteorito arriba, en una x al azar (`Math.random()`), con radio de 10 a 24 y velocidad de 1.5 a
3.5. En cada paso baja su velocidad por `ritmo`. `salen` cuenta los que pasaron de abajo en este paso y `filter` los
borra de la lista.

## 4. Choque (líneas 53 a 70)

```js
const i = rocas.findIndex(m => Math.hypot(
  m.x - nave.x, m.y - nave.y) < m.r + 10);
```

`Math.hypot` da la distancia entre el centro del meteorito y el de la nave. Si es menor que el radio más 10, se tocan.
`findIndex` devuelve el primero que toca (o −1 si ninguno).

Al chocar: `splice` saca ese meteorito, la nave baja a `y = 480` (fuera del lienzo) y salen 99 chispas en todas
direcciones (`Math.cos` y `Math.sin` del ángulo). Cada chispa se frena un poco en cada paso (`v *= 0.96`) y cambia de
blanco a ámbar y a rojo mientras se frena. La nave sube 2 píxeles por paso hasta volver a `y = 340` (70 pasos, poco más
de un segundo); mientras sube, nada le pega.

## 5. Puntaje (líneas 71 a 78)

```js
reglas.push(() => puntos =
  nave.y > 340 ? 0 : puntos + salen);
```

Cada meteorito que sale por abajo es uno esquivado. Si la nave está volviendo de un choque, el contador queda en 0.
`texto()` escribe con `fillText`; la capa nueva pone «Esquivados: N» arriba a la izquierda.

## 6. Velocidad (líneas 79 a 82)

```js
reglas.push(() => ritmo = Math.min(3,
  1 + (puntos / 20 | 0)));
```

`puntos / 20 | 0` es la división sin decimales: con 0 a 19 esquivados da 0, con 20 a 39 da 1, y así. `ritmo` es 1, 2
o 3 (`Math.min` no lo deja pasar de 3), y multiplica la velocidad de los meteoritos y de las estrellas. Arriba a la
derecha se lee «x1», «x2» o «x3».

## 7. Piloto (líneas 83 a 99)

```js
for (let x = 20; x < 390; x += 15) {
```

El piloto prueba 25 lugares a lo ancho. Para cada uno imagina los 39 pasos siguientes: dónde estaría la nave si va hacia
ese lugar (`ir()` no la deja moverse más de 6 píxeles por paso) y dónde estaría cada meteorito. Cada choque imaginado
suma riesgo, más si está cerca (`99 / k`), y moverse lejos suma un poco. La nave va hacia el lugar con menos riesgo. No
aprende: hace la misma cuenta en cada paso.

## Retos de cinco minutos

Abre `meteoritos.html` en un editor de texto, cambia lo que dice cada reto, guarda y recarga la página.

1. **Lluvia de meteoritos.** En la línea 43, cambia `t % 20` por `t % 8`:

   ```js
     if (t % 8 == 0) rocas.push(roca());
   ```

2. **Más chispas.** En la línea 61, cambia `a < 99` por `a < 300`:

   ```js
       for (let a = 0; a < 300; a++) chispas.push(
   ```

3. **Velocidad sin límite.** En la línea 80, cambia `Math.min(3,` por `Math.min(9,`:

   ```js
   reglas.push(() => ritmo = Math.min(9,
   ```

¿Cuántos meteoritos esquivas tú? Cuéntanos en los comentarios del video.
