# La misma tarjeta, ahora con Tailwind CSS

Video de la serie **Web desde cero** del Laboratorio Ayemi y continuación de
[los tres pilares de la web](../w1-tres-pilares-web/) y de
[React, Vite y Tailwind](../c3-react-vite-tailwind/).

**¿Ya conocías Tailwind o eres de CSS a mano?**

## El caso

En el video anterior hicimos una tarjeta con un botón «Me gusta» usando HTML, CSS y JavaScript. Aquí está **la misma
tarjeta dos veces**. A 384 px de ancho, ambas se ven iguales:

| Carpeta | Cómo se diseña |
|---|---|
| [`a-mano/`](a-mano/) | Una hoja de estilos aparte, [`estilos.css`](a-mano/estilos.css), con un selector y una regla por cada detalle |
| [`tailwind/`](tailwind/) | Clases de utilidad de Tailwind CSS 4.3.5 dentro del HTML ([`index.html`](tailwind/index.html)); cada clase hace una sola cosa |

Las dos usan el mismo [`contador.js`](a-mano/contador.js).

## Cómo se lee una clase

| Clase | Qué CSS escribe Tailwind | En palabras |
|---|---|---|
| `p-4` | `padding: calc(var(--spacing) * 4);` con `--spacing: 0.25rem` | Relleno de `1rem` por los cuatro lados |
| `rounded-xl` | `border-radius: var(--radius-xl);` con `--radius-xl: 0.75rem` | Esquinas redondeadas de `0.75rem` |
| `hover:bg-cian-claro` | `bg-cian-claro`, pero solo con `:hover` | El fondo cambia al pasar el mouse |

La tabla completa, clase por clase, está en [`comandos.md`](comandos.md).

## Córrelo

Necesitas Node.js y una terminal (en Windows, Git Bash). La versión a mano no necesita nada: abre
`a-mano/index.html` en tu navegador. Para la de Tailwind, desde la carpeta `tailwind`:

```bash
npm install
npm run css
```

`npm run css` lee `entrada.css` y tus archivos, y escribe `salida.css` solo con las clases que usas. Abre
`tailwind/index.html` en tu navegador y ponlo al lado de `a-mano/index.html`.

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Clases de utilidad | https://tailwindcss.com/docs/styling-with-utility-classes |
| Variantes como `hover:` | https://tailwindcss.com/docs/hover-focus-and-other-states |
| Relleno (`p-4`) | https://tailwindcss.com/docs/padding |
| Esquinas (`rounded-xl`) | https://tailwindcss.com/docs/border-radius |
| Variables de tema (`@theme`) | https://tailwindcss.com/docs/theme |
| Instalación con su línea de comandos | https://tailwindcss.com/docs/installation/tailwind-cli |
| Video anterior: los tres pilares de la web | [`../w1-tres-pilares-web/`](../w1-tres-pilares-web/) |

Datos verificados el 2 de diciembre de 2026 en tailwindcss.com. Tailwind CSS 4.3.5, licencia MIT. Ayemi no tiene
relación con Tailwind Labs.

---
Código: MIT · Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
