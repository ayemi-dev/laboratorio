# Comandos · Flexbox en acuarela

No necesitas instalar nada: solo un navegador actual (Chrome, Edge, Firefox o Safari). Los pasos con teclas están para
Windows y Linux; en Mac, `Ctrl` es `Cmd` y `Shift` es `Mayús`.

## 1. Abre la página

Descarga `acuarela.html` y ábrelo con doble clic. Si prefieres la terminal, desde la carpeta donde lo guardaste:

En Windows (PowerShell o Git Bash):

```bash
start acuarela.html
```

En Mac:

```bash
open acuarela.html
```

En Linux:

```bash
xdg-open acuarela.html
```

Usa una ventana de al menos 940 píxeles de ancho para que el contenedor quepa entero.

## 2. Cambia los valores con los menús

1. En **justify-content**, elige `center`: las tres cajas se van al centro de la fila.
2. Elige `space-between`: la 1 se queda a la izquierda, la 3 se va a la derecha y la 2 queda en medio.
3. Elige `flex-end`: las tres se juntan a la derecha.
4. Marca **contenedor alto**: el contenedor crece y ya se ve el espacio para subir y bajar.
5. En **align-items**, elige `flex-end`: las cajas bajan. Con `center`, quedan a media altura.
6. Pon los dos menús en `center`: las cajas quedan centradas en las dos direcciones.

Debajo del contenedor se escribe la regla que resulta, con los valores que elegiste.

## 3. Ábrela ya acomodada

La página lee tres parámetros de la dirección: `justify`, `align` y `alto`. Escribe en la barra de direcciones, después
de `acuarela.html`, por ejemplo:

```text
?justify=center&align=center&alto=1
```

Los valores que acepta son los de los menús.

## 4. Pruébalo en las herramientas de desarrollo

1. Abre las herramientas de desarrollo con `F12` (o `Ctrl` + `Shift` + `I`).
2. Elige la herramienta de seleccionar elementos con `Ctrl` + `Shift` + `C` y haz clic en el borde del contenedor.
3. En el panel de estilos, busca la regla `.contenedor`.
4. Haz clic en el valor de `justify-content` y escribe otro, por ejemplo `space-between`, y pulsa `Enter`.
5. Haz lo mismo con `align-items` (marca antes **contenedor alto** para ver la diferencia).

Los menús (y los parámetros de la dirección) escriben el valor en el atributo `style` del contenedor, que manda sobre
la regla. Si ya moviste un menú y el cambio en el panel no hace nada, abre `acuarela.html` sin parámetros, recarga con
`F5` y prueba en el panel antes de tocar los menús.

## 5. Un reto de cinco minutos

Sin tocar el HTML, haz que las cajas queden **abajo a la derecha**. La respuesta son dos valores de la regla
`.contenedor`; compruébala con la página abierta así:

```text
?justify=flex-end&align=flex-end&alto=1
```
