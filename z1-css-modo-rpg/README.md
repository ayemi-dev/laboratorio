# Aprende CSS subiendo de nivel

Un menú de cuatro botones («Atacar», «Magia», «Objeto» y «Huir») empieza en el nivel 1: cada botón en su propio
renglón, pegado al de abajo, con esquinas filosas. En el video, Emi recorre una mazmorra y cada cofre o enemigo le
enseña una propiedad de CSS. Aquí tienes los mismos dos archivos para subir de nivel tú: [`index.html`](index.html) no
cambia nunca; todo pasa en [`estilos.css`](estilos.css), en cinco pasos.

## Ábrelo

1. Descarga `index.html` y `estilos.css` en la misma carpeta.
2. Abre `index.html` con doble clic: se ve en tu navegador.
3. Para empezar en el nivel 1, deja en `estilos.css` solo los renglones 1 a 17 y recarga. Luego agrega cada paso.

## Los cinco pasos (los del video)

Los puntos son del juego del video: sirven para llevar la cuenta, no miden nada de CSS.

| Paso | Dónde | Renglones | Propiedad | Puntos | Qué cambia |
|---|---|---|---|---|---|
| 1 | Cofre | 19 a 22 | `display: flex` | +10 ALINEAR | Los cuatro botones se ponen en fila |
| 2 | Enemigo | 24 a 27 | `gap: 16px` | +5 ESPACIO | 16 píxeles de aire entre cada botón |
| 3 | Cofre | 29 a 32 | `border-radius: 12px` | +3 ESTILO | Las esquinas se redondean |
| 4 | Enemigo | 34 a 40 | `transition: transform .3s` | +8 MOVIMIENTO | Al pasar el ratón, el botón crece despacio, en 0.3 segundos |
| 5 | Jefe final | 42 a 46 | `display: grid` y `grid-template-columns: repeat(2, 1fr)` | +15 DISEÑO | El menú se vuelve una rejilla de dos columnas iguales |

Al final suman 41 puntos de experiencia: la barra se llena y subes de nivel.

## Cómo funciona

**Nivel 1.** Los botones llevan `display: block`: cada uno ocupa su propio renglón. Es el punto de partida, para que
el primer cofre tenga algo que ordenar.

**Alinear con flex.** `display: flex` en `.menu` hace que sus hijos (los botones) se acomoden en una fila, uno junto a
otro, cada uno del ancho de su texto.

**Espacio con gap.** `gap: 16px` deja el mismo espacio entre cada botón. Sirve igual en flex que en grid, y no tienes
que poner márgenes a cada botón.

**Estilo con border-radius.** `border-radius: 12px` redondea las cuatro esquinas del borde de cada botón.

**Movimiento con transition.** `.btn:hover` agranda el botón un 15 % con `transform: scale(1.15)` cuando pasas el
ratón encima. Sin `transition`, el cambio pasa de golpe; con `transition: transform .3s`, tarda 0.3 segundos, al crecer
y al volver.

**Diseño con grid.** El jefe final cambia `display: flex` por `display: grid` (la regla de más abajo gana) y
`grid-template-columns: repeat(2, 1fr)` pide dos columnas, cada una con una parte igual del ancho: los cuatro botones
quedan en dos filas de dos. El `gap: 16px` del paso 2 sigue funcionando, ahora entre filas y entre columnas.

## Pruébalo

- **Más aire:** cambia `16px` por `32px` en el renglón 26.
- **Más redondo:** cambia `12px` por `40px` en el renglón 31.
- **Tres columnas:** cambia `repeat(2, 1fr)` por `repeat(3, 1fr)` en el renglón 45.
- **Más lento:** cambia `.3s` por `1s` en el renglón 36.

## Para tomar en cuenta

- **En el celular**, `:hover` no siempre se activa: MDN advierte que esta pseudoclase da problemas en pantallas
  táctiles. El menú se ve igual; solo no crece al tocarlo.
- `system-ui` toma la letra de la interfaz de cada sistema: en Windows, en un Mac o en un teléfono los botones pueden
  verse con letras un poco distintas.
- ¿Qué propiedad te falta desbloquear? Cuéntanos en los comentarios del video.

Verificado el 22 de diciembre de 2026 en MDN Web Docs (las fechas de cada página están en las fuentes del video). Todas
las propiedades que usa el menú son Baseline «ampliamente disponibles».

---
Guía: CC BY-SA 4.0 · Código: MIT
