# Comandos · El marcador del taller

No necesitas instalar nada: solo un navegador (Chrome, Edge, Firefox o Safari).

## 1. Abre el marcador

Descarga `marcador.html` y ábrelo con doble clic. Pulsa **Jugar**: el marcador cuenta los cuatro datos, uno por jugada,
y canta «¡GOL!» en cada cifra (en el medidor, que no tiene cifra, dice «¡LISTOS!»). **Siguiente jugada** los pasa uno
por uno.

Si prefieres abrirlo desde la terminal, entra a la carpeta donde lo guardaste y usa la línea de tu sistema:

```powershell
start marcador.html
```

```bash
open marcador.html
```

```bash
xdg-open marcador.html
```

La primera es para Windows (PowerShell); la segunda, para Mac; la tercera, para Linux.

## 2. Lee los datos de la página tú mismo

1. Abre la sección en tu navegador:

   ```text
   https://ayemi.org/proyectos#taller
   ```

2. Abre la consola: tecla **F12** (en Mac, **Cmd + Opción + J** en Chrome) y la pestaña **Console** (Consola).
3. Pega este renglón y pulsa **Enter**:

   ```js
   [...document.querySelectorAll('#taller li.luz-tarjeta')].map(function (li) { return li.querySelector('h3').textContent + ' · ' + li.querySelector('p.font-mono').textContent; }).join('\n')
   ```

Debe responder con los cuatro proyectos y su dato (las cifras son las del día en que lo corras):

```text
Una API pública con contrato, llaves y límites · 154 pruebas · 37 recorridos e2e
Reservas con pago y recordatorio por WhatsApp · 363 pruebas automatizadas
Un medidor de consumo eléctrico con ESP32 · Firmware, broker y panel listos
Facturación electrónica CFDI 4.0 · 740 pruebas · 96 % de cobertura
```

Si Chrome te pide escribir `allow pasting` antes de pegar, escríbelo, pulsa **Enter** y vuelve a pegar el renglón.

## 3. Pon las cifras del día en tu marcador

Abre `marcador.html` con un editor de texto, busca `const JUGADAS` y cambia `valor` y `dato` de cada jugada por lo que
te dio la consola. Guarda y recarga la página.
