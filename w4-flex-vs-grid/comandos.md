# Flexbox o Grid: ¿cuál se rompe? · la guía

**¿Tú usas más Flexbox o Grid?** Esta guía tiene la galería completa, por qué la de Flexbox se descuadra al angostar
la ventana y una práctica de cinco minutos. No usa terminal ni instala nada: solo un navegador y un editor de texto.

## 1. Las dos galerías

Las dos usan el mismo HTML (seis `div` con la clase `tarjeta`) y el mismo espacio entre tarjetas (`gap: 16px`, que
sirve igual en Flexbox y en Grid). Solo cambia el contenedor. Al final de `estilos.css`:

```css
/* Flexbox */
.galeria-flex {
  display: flex;
  flex-wrap: wrap;
}

.galeria-flex .tarjeta {
  flex: 1 1 112px;
}

/* Grid */
.galeria-grid {
  display: grid;
  grid-template-columns:
    repeat(auto-fill, minmax(112px, 1fr));
}
```

- `flex-wrap: wrap` deja que las tarjetas pasen a otra línea cuando no caben.
- `flex: 1 1 112px` son tres valores, en este orden: cuánto **crece** la tarjeta (`flex-grow`), cuánto se **encoge**
  (`flex-shrink`) y su tamaño de partida (`flex-basis`). Con el primer `1`, cada tarjeta crece para llenar el espacio
  libre de su línea.
- `repeat(auto-fill, …)` repite la columna tantas veces como quepan sin desbordar.
- `minmax(112px, 1fr)` hace que cada columna mida al menos 112 px y, como máximo, `1fr`: una fracción del espacio
  disponible, igual para todas las columnas.

## 2. Por qué se descuadra Flexbox

Flexbox acomoda en **una dimensión** a la vez: una fila o una columna. Cuando las tarjetas pasan a otra línea, cada
línea funciona como un contenedor nuevo y el espacio se reparte **dentro de esa línea**, sin mirar las de arriba ni
las de abajo. Si en la ventana caben cinco por fila, la sexta queda sola en su línea y, como puede crecer, se estira
hasta ocupar todo el ancho.

Grid acomoda en **dos dimensiones**: filas y columnas al mismo tiempo. Las columnas son las mismas para todas las
filas, así que la sexta tarjeta se queda en la primera columna, del mismo ancho que las demás.

MDN lo resume con dos preguntas: si solo necesitas controlar el acomodo por fila **o** por columna, usa Flexbox; si
necesitas controlarlo por fila **y** por columna, usa Grid.

## 3. Pruébalo

1. Descarga `index.html` y `estilos.css` en la misma carpeta y abre `index.html` en tu navegador.
2. Con la ventana ancha, las dos galerías se ven iguales: seis tarjetas en una fila.
3. Arrastra el borde de la ventana para hacerla más angosta. Cuando caben cinco por fila, la tarjeta 6 de Flexbox
   ocupa toda la fila de abajo; la de Grid se queda en la primera columna. Cuando caben cuatro, las tarjetas 5 y 6 de
   Flexbox se reparten la fila de abajo.

## 4. Practica en cinco minutos

Abre `estilos.css` en tu editor. Después de cada cambio, guarda, recarga la página y angosta la ventana.

1. En `.galeria-flex .tarjeta`, cambia `flex: 1 1 112px;` por `flex: 0 1 112px;`. Con el primer valor en `0`, las
   tarjetas ya no crecen: dejan de estirarse, pero tampoco llenan el ancho y queda un hueco a la derecha.
2. Regresa a `flex: 1 1 112px;`. Ahora cambia `112px` por `200px` en las dos reglas: `flex: 1 1 200px;` y
   `minmax(200px, 1fr)`. Caben menos tarjetas por fila; en Grid siguen alineadas en sus columnas y, cuando la última
   fila queda incompleta, en Flexbox se vuelven a estirar.
3. Regresa todo como estaba (o vuelve a descargar los archivos).

## Fuentes

MDN, consultadas el 9 de diciembre de 2026: *Relationship of grid layout with other layout methods* (modificada el 7
de abril de 2026), *Basic concepts of flexbox* (27 de agosto de 2026), `flex` (16 de septiembre de 2026), `flex-grow`
(7 de octubre de 2026), `flex-wrap` (10 de septiembre de 2026), `repeat()` (7 de septiembre de 2026), `minmax()` (12 de
noviembre de 2026) y `gap` (17 de noviembre de 2026), en `https://developer.mozilla.org/en-US/docs/Web/CSS/`. Ayemi no
tiene relación con Mozilla.
