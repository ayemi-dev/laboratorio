# ¡Gol! 740 pruebas: el marcador del taller de ayemi.org

Narramos como un partido la sección **«En el taller»** de [ayemi.org/proyectos](https://ayemi.org/proyectos#taller):
los proyectos con el código avanzado que todavía no tienen su ficha. Cada uno trae **un dato**, y ese dato es el que sube
en el marcador. Nada se suma ni se redondea: las cifras van tal cual las muestra la página.

Video de la serie **Web moderna** del Laboratorio de Ayemi.

## Los cuatro jugadores

La sección, el 24 de diciembre de 2026:

| # | Proyecto | Estado | El dato de la tarjeta |
|---|---|---|---|
| 1 | Una API pública con contrato, llaves y límites | Demo en pruebas | 154 pruebas · 37 recorridos e2e |
| 2 | Reservas con pago y recordatorio por WhatsApp | Demo en pruebas | 363 pruebas automatizadas |
| 3 | Un medidor de consumo eléctrico con ESP32 | En construcción | Firmware, broker y panel listos |
| 4 | Facturación electrónica CFDI 4.0 | En construcción | 740 pruebas · 96 % de cobertura |

- **Demo en pruebas:** la demo ya corre en un entorno de pruebas (en la página, su punto cian late).
- **En construcción:** el código avanza; aún no hay entorno público (su punto de cobre queda quieto).

## ¿De dónde salen las cifras?

De la bitácora de cada proyecto: cada vez que se corren sus pruebas automatizadas, se anota cuántas hay. La página
publica la cifra revisada el 23 de diciembre de 2026. Un **recorrido e2e** (de punta a punta) es una prueba que usa el
sistema como lo usaría una persona, de principio a fin; la **cobertura** dice qué parte del código ejecutan las pruebas.

## ¿Por qué el taller no trae capturas ni enlaces?

Porque todavía no tienen ficha. La página lo dice así: «Proyectos con el código avanzado que todavía no tienen su ficha.
Cuando la tengan, aparecerán arriba con video, capturas y demo.» En el video, la «repetición en cámara lenta» de cada
proyecto es la captura real de **su tarjeta** en la página.

## Lo que hay en esta carpeta

- [`marcador.html`](marcador.html): un marcador que cuenta los cuatro datos como goles. Ábrelo con doble clic; no
  necesita instalar nada ni internet.
- [`comandos.md`](comandos.md): cómo abrirlo y cómo leer los datos de la página tú mismo, con la consola del navegador.

## Para tomar en cuenta

- Las cifras de la página cambian cuando cambian las pruebas. Si quieres las del día, usa el renglón de la consola de
  [`comandos.md`](comandos.md) y cámbialas en la lista `JUGADAS` de `marcador.html`.
- Un número de pruebas no dice si un proyecto está terminado: dice cuánto se revisa solo cada vez que cambia el código.
- ¿Cuál terminamos primero? Cuéntanos en los comentarios del video.
