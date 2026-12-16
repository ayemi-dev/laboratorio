# El «Me gusta» que no vuelve a 0: localStorage en tres líneas

Video de la serie **Desarrollo web** del Laboratorio Ayemi. Retoma la tarjeta de
[los tres pilares de la web](../w1-tres-pilares-web/) y sigue a
[carga, error y vacío bien hechos en React](../h13-react-estados-carga/): allí los datos venían de una API; aquí se
guardan en el propio navegador, sin servidor de datos.

**¿Qué te gustaría que tu página recordara?**

## El caso

En la tarjeta de W1, el botón «Me gusta» contaba bien, pero al recargar la página volvía a **0**: el archivo empezaba
siempre con `let total = 0;`. Con `localStorage`, la memoria del navegador para cada sitio, el número se queda
aunque recargues o cierres el navegador. Son **tres líneas** en `me-gusta.js`:

| Renglón | Línea | Qué hace |
|---|---|---|
| 5 | `let total = Number(localStorage.getItem("total"));` | **Lee** lo guardado. La primera vez no hay nada (`null`) y `Number(null)` da `0` |
| 6 | `cuenta.textContent = total;` | **Muestra** el número leído en el botón |
| 11 | `localStorage.setItem("total", total);` | **Guarda** el número en cada clic |

| Archivo | Qué tiene |
|---|---|
| [`index.html`](index.html) | La misma tarjeta de W1, sin cambios |
| [`estilos.css`](estilos.css) | Los mismos estilos de W1, sin cambios |
| [`me-gusta.js`](me-gusta.js) | El contador de W1 con sus tres líneas nuevas (5, 6 y 11) |

## Córrelo

Descarga la carpeta y, dentro de ella, levanta un servidor local (necesitas Python):

```bash
python -m http.server 8000
```

Abre `http://localhost:8000` en tu navegador, toca el botón y recarga la página. En `comandos.md` está por qué usamos
un servidor local y no el doble clic.

Para entender cada línea, cambiarla y ver qué pasa, sigue [`comandos.md`](comandos.md).

## Programas y sitios

| Recurso | Enlace |
|---|---|
| `Window.localStorage` (MDN) | https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage |
| `Storage.getItem()` (MDN) | https://developer.mozilla.org/en-US/docs/Web/API/Storage/getItem |
| `Storage.setItem()` (MDN) | https://developer.mozilla.org/en-US/docs/Web/API/Storage/setItem |
| `Storage.removeItem()` (MDN) | https://developer.mozilla.org/en-US/docs/Web/API/Storage/removeItem |
| Usar la API de Web Storage (MDN) | https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API/Using_the_Web_Storage_API |
| Conversión a número (MDN) | https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number#number_coercion |
| Ver y borrar localStorage en Chrome DevTools | https://developer.chrome.com/docs/devtools/storage/localstorage |
| Video anterior: los tres pilares de la web | [`../w1-tres-pilares-web/`](../w1-tres-pilares-web/) |

Datos verificados el 10 de diciembre de 2026 en MDN y en la documentación de Chrome DevTools. Ayemi no tiene relación
con Mozilla ni con Google.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
