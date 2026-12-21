# Código de la trivia de HTML y CSS

Todo se comprueba en [`practica.html`](practica.html): ábrelo con doble clic en tu navegador. El código va tal cual:
puedes copiarlo y pegarlo.

## 1. Un enlace: la etiqueta `<a>`

```html
<a href="https://developer.mozilla.org/es/">Esto es un enlace</a>
```

El atributo `href` es el que dice a dónde lleva el enlace.

## 2. `color` pinta el texto

```css
.texto-cian {
  color: #0BC5EA;
}
```

`font-color` y `text-color` no existen en CSS: MDN no tiene ninguna página para ellas.

## 3. `rem` depende de la raíz

```css
.caja-rem {
  width: 10rem;
}
```

`1rem` vale el tamaño de letra de `<html>`. Muchos navegadores usan 16px, pero cada persona lo puede cambiar en su
configuración: por eso `practica.html` te dice cuánto vale **en tu navegador**. `em`, en cambio, usa el tamaño de letra
del propio elemento.

## 4. ¿Qué selector gana?

```html
<p id="menu" class="menu">¿De qué color salgo?</p>
```

```css
* { color: #E2E8F0; }
p { color: #F0475E; }
.menu { color: #F5A524; }
#menu { color: #22C79B; }
```

Sale verde: gana `#menu`. El peso se cuenta en tres columnas (ID, clase, etiqueta) y gana el que tenga más en la columna
de ID, sin importar las demás. `*` no suma nada.

## 5. ¿Cuánto mide de ancho?

```css
.caja {
  width: 100px;
  padding: 10px;
  border: 5px solid;
}
```

Mide **130px**: `width` es solo el contenido (100) y por fuera se suman el relleno de los dos lados (10 + 10) y el borde
de los dos lados (5 + 5). Es lo que hace `box-sizing: content-box`, el valor por defecto.

Si quieres que `width` sea el ancho total, agrega:

```css
box-sizing: border-box;
```

Con eso, la misma caja mide 100px: `practica.html` lo mide en su segunda caja.

## Práctica de cinco minutos

1. Abre `practica.html` y busca «Ancho en pantalla»: debe decir 130px.
2. Ábrelo en un editor de texto, cambia `padding: 10px;` por `padding: 20px;` en `.caja`, guarda y recarga: ¿cuánto
   mide ahora? (respuesta: 150px).
3. En la regla `#menu`, borra la línea `color` y recarga: ¿de qué color sale el párrafo? (respuesta: naranja, gana
   `.menu`).
4. En tu navegador, sube el tamaño de letra en la configuración y recarga: mira cómo cambia el ancho de `10rem`.
