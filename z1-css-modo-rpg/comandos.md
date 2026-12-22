# Aprende CSS subiendo de nivel · paso a paso

Guía del video. Aquí no hay comandos de terminal: lo que se copia y pega tal cual son dos archivos,
[`index.html`](index.html) y [`estilos.css`](estilos.css). Solo necesitas un navegador.

## 1. Los pasos

1. Guarda index.html y estilos.css en la misma carpeta
2. Deja en estilos.css solo los renglones 1 a 17
3. Abre index.html con doble clic
4. Agrega cada bloque de abajo al final de estilos.css y recarga

## 2. Nivel 1

Los renglones 1 a 17 de `estilos.css` dan la letra, el color y el relleno de los botones, y `display: block` los pone
cada uno en su renglón. Recarga: cuatro botones apilados, con esquinas filosas.

## 3. Cofre: +10 ALINEAR

```css
.menu {
  display: flex;
}
```

Los botones se ponen en fila.

## 4. Enemigo: +5 ESPACIO

```css
.menu {
  gap: 16px;
}
```

El mismo espacio entre todos.

## 5. Cofre: +3 ESTILO

```css
.btn {
  border-radius: 12px;
}
```

Adiós, esquinas filosas.

## 6. Enemigo: +8 MOVIMIENTO

```css
.btn {
  transition: transform .3s;
}
.btn:hover {
  transform: scale(1.15);
}
```

Pasa el ratón sobre un botón: crece despacio. Borra el primer bloque y vuelve a probar: ahora brinca de golpe.

## 7. Jefe final: +15 DISEÑO

```css
.menu {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
}
```

Dos columnas iguales: dos filas de dos botones. Con esto suman 41 puntos y subes de nivel.

## 8. Pruébalo

- Cambia `repeat(2, 1fr)` por `repeat(4, 1fr)`: los cuatro en fila, todos del mismo ancho.
- Cambia `scale(1.15)` por `scale(1.3)`: crece el doble.
- ¿Qué propiedad te falta desbloquear? Cuéntanos en los comentarios del video.

---
Guía: CC BY-SA 4.0 · Código: MIT
