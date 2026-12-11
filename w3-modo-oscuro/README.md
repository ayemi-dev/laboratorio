# La misma tarjeta, ahora con modo oscuro

Video de la serie **Web desde cero** del Laboratorio Ayemi y continuación de
[los tres pilares de la web](../w1-tres-pilares-web/) y de
[la misma tarjeta con Tailwind CSS](../w2-tailwind-css/).

**¿Tú usas el modo oscuro o el claro? ¿Por qué?**

## El caso

La tarjeta «Me gusta» de los videos anteriores ahora **se pone oscura sola** cuando tu teléfono o tu computadora
cambian a modo oscuro. No tiene botón: la página lee la preferencia del sistema (o del navegador) con
`prefers-color-scheme`.

| Carpeta | Cómo cambia de tema |
|---|---|
| [`a-mano/`](a-mano/) | Un bloque `@media (prefers-color-scheme: dark)` al final de [`estilos.css`](a-mano/estilos.css) con los colores oscuros |
| [`tailwind/`](tailwind/) | Clases con el prefijo `dark:` en [`index.html`](tailwind/index.html) (Tailwind CSS 4.3.5) |

| | Tema claro | Tema oscuro |
|---|---|---|
| Fondo de la página | `#e2e8f0` | `#0e1217` |
| Tarjeta | `#ffffff` | `#1a1d21` |
| Texto | `#0e1217` | `#e2e8f0` |
| Botón | `#0bc5ea` con texto `#0e1217` | igual |

En W1 y W2 el fondo de la página era siempre oscuro; aquí en tema claro es gris claro, para que el cambio se vea.

## Córrelo

- **A mano:** abre `a-mano/index.html` en tu navegador (doble clic). No necesita instalar nada.
- **Tailwind:** necesitas Node.js y una terminal (en Windows, Git Bash). Desde la carpeta `tailwind`:

```bash
npm install
npm run css
```

Luego abre `tailwind/index.html` en tu navegador. Cambia tu sistema a modo oscuro y mira la página: cambia sola. Para
probarlo sin tocar el sistema, sigue la sección 3 de [`comandos.md`](comandos.md).

## Programas y sitios

| Recurso | Enlace |
|---|---|
| `prefers-color-scheme` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme |
| `@media` (MDN) | https://developer.mozilla.org/en-US/docs/Web/CSS/@media |
| Modo oscuro en Tailwind | https://tailwindcss.com/docs/dark-mode |
| Probarlo en Chrome sin cambiar el sistema | https://developer.chrome.com/docs/devtools/rendering/emulate-css |
| Video anterior: la misma tarjeta con Tailwind CSS | [`../w2-tailwind-css/`](../w2-tailwind-css/) |

Datos verificados el 3 de diciembre de 2026 en MDN, tailwindcss.com y developer.chrome.com. Tailwind CSS 4.3.5,
licencia MIT. Ayemi no tiene relación con Mozilla, Tailwind Labs ni Google.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
