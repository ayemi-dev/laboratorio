# Comandos · Dibujo esto solo con código

No necesitas instalar nada: un editor de texto y un navegador. Los comandos funcionan en **Git Bash** (Windows) y en la
**Terminal** de Mac y Linux; cada uno va en su propia línea, cópialo y pégalo tal cual. Si prefieres no usar la
terminal, crea el archivo desde tu editor y ábrelo con doble clic.

## 1. Crea la carpeta y el archivo

```bash
mkdir mi-robot
cd mi-robot
touch robot.html
```

`mkdir` crea la carpeta, `cd` entra en ella y `touch` crea el archivo vacío.

## 2. Pega el robot

Abre `robot.html` con tu editor (VS Code, el Bloc de notas o el que tengas), pega dentro el contenido de
[`robot.html`](robot.html) de esta carpeta y guarda.

## 3. Ábrelo en tu navegador

En Windows (Git Bash):

```bash
start robot.html
```

En Mac:

```bash
open robot.html
```

En Linux:

```bash
xdg-open robot.html
```

Verás el robot dibujarse en unos 4 segundos y, después, saltar, saludar y parpadear sin parar. Para verlo dibujarse
otra vez, **recarga la página** (F5, o Cmd + R en Mac).

## Practica en cinco minutos

Cambia una cosa, guarda y recarga el navegador:

1. **Más rápido:** en el renglón 57 cambia `i * .35` por `i * .15`. Los trazos salen casi juntos. Cambia también
   `4.4s` por `2.2s` en el renglón 15, para que la vida empiece cuando termine el dibujo.
2. **Otro color:** en el renglón 41 cambia el rojo del corazón `#F0475E` por el ámbar `#F5A524`.
3. **Una figura más:** pega este botón justo después del corazón (después del renglón 43):

   ```html
   <circle class="t" cx="100" cy="188" r="4" stroke="#F5A524"/>
   ```

   No tienes que tocar el JavaScript: como lleva la clase `t`, entra solo en la fila de trazos. Como ahora son doce
   figuras, cambia `4.4s` por `4.8s` en el renglón 15.

Y para el reto: borra el robot (de `<g class="vivo" style="--a: salto">` a su `</g>`) y dibuja otra cosa con `<path>`,
`<circle>` y `<rect>`, todas con `class="t"`.

## Si algo no sale

- **No se ve nada:** revisa que el archivo termine en `.html` (no `robot.html.txt`) y que pegaste todo, desde
  `<!doctype html>` hasta `</script>`.
- **Se ve el robot completo de golpe, con el borde granulado y sin dibujarse:** falta el `<script>` del final; sin
  `pathLength`, la raya de 1 y el hueco de 2 miden unidades del dibujo, no la figura entera. Vuelve a pegar los
  renglones 52 a 59.
- **Una figura nueva no se dibuja:** le falta `class="t"`.
- **Un cambio no aparece:** guarda el archivo y recarga la página.
