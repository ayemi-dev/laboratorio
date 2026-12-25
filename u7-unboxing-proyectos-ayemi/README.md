# Unboxing de proyectos: la galería de ayemi.org, tarjeta por tarjeta

Abrimos la caja y salieron las ocho tarjetas de nuestra galería de proyectos, tal como están en
[ayemi.org/proyectos](https://ayemi.org/proyectos). Ninguna se redibujó: cada una es una **captura real** de la
página, tomada con un Chrome de verdad en tamaño de teléfono por el script [`capturar_tarjetas.py`](capturar_tarjetas.py),
que también puedes usar con tu propia página.

## Lo que salió de la caja

La galería, el 24 de diciembre de 2026: **4 proyectos publicados**, **3 demos del laboratorio** y **4 más en el
taller** (las tres cifras de la cabecera de la página).

### Publicados

| # | Tarjeta | Qué es | Lo que trae | Para verla por dentro |
|---|---|---|---|---|
| 1 | Una caja de tienda que sigue vendiendo sin internet | Proyecto demostrativo | Video de 36 s · Demo en vivo | [ayemi.org/proyectos/inventario-pos](https://ayemi.org/proyectos/inventario-pos) |
| 2 | Una tienda donde venden varios negocios y el pago se reparte solo | Proyecto demostrativo | Video de 40 s · Demo guiada | [ayemi.org/proyectos/marketplace-multivendedor](https://ayemi.org/proyectos/marketplace-multivendedor) |
| 3 | Integrador de sistemas con webhooks y colas | Proyecto demostrativo | Video de 52 s · Demo guiada | [ayemi.org/proyectos/integrador-webhooks](https://ayemi.org/proyectos/integrador-webhooks) |
| 4 | Un sitio que explica la rectificación industrial de ITA en dos idiomas | Caso de cliente | Video de 12 s | [ayemi.org/casos/ita-2026](https://ayemi.org/casos/ita-2026) |

### En el taller

Proyectos con el código avanzado que todavía no tienen su ficha. Por eso no traen captura: traen su dato.

| # | Tarjeta | Estado | El dato de la tarjeta |
|---|---|---|---|
| 5 | Una API pública con contrato, llaves y límites | Demo en pruebas | 154 pruebas · 37 recorridos e2e |
| 6 | Reservas con pago y recordatorio por WhatsApp | Demo en pruebas | 363 pruebas automatizadas |
| 7 | Un medidor de consumo eléctrico con ESP32 | En construcción | Firmware, broker y panel listos |
| 8 | Facturación electrónica CFDI 4.0 | En construcción | 740 pruebas · 96 % de cobertura |

Los del taller aparecen en [ayemi.org/proyectos#taller](https://ayemi.org/proyectos#taller). Cuando tengan su ficha,
subirán a «Publicados» con video, capturas y demo.

## Captura tu propia galería

`capturar_tarjetas.py` abre la página en Chrome con tamaño de teléfono (540 × 960 a doble resolución), **acepta el aviso
de cookies con un clic de verdad**, recorre la página para que carguen todas las imágenes y guarda:

- `galeria-completa.png`: la página entera;
- `cifras.png`: el bloque de cifras de la cabecera;
- `tarjeta-NN-….png`: cada tarjeta, tal cual se ve;
- `marco-NN-….png`: la captura de cada proyecto en su marco de navegador;
- `tarjetas.json`: el texto de cada tarjeta, leído de la página (título, etiqueta, dato, píldoras y dónde queda cada
  parte dentro de la imagen).

Los pasos, uno por línea, están en [`comandos.md`](comandos.md).

## Para tomar en cuenta

- **¿Por qué no basta con `chrome --screenshot`?** Porque toma la foto en cuanto carga: la página sale a medio animar
  y con el aviso de cookies encima. El script espera, da el clic y pide **movimiento reducido**, así cada tarjeta sale
  quieta y completa.
- El script lee **solo lo que la página muestra**. Si mañana cambia una cifra, la captura y `tarjetas.json` cambian con
  ella: nada se escribe a mano.
- Sirve con otra galería si sus tarjetas usan la clase `luz-tarjeta`; si no, cambia ese selector en el script.
- ¿Cuál quieres ver por dentro? Cuéntanos en los comentarios del video.

---
Datos leídos el 24 de diciembre de 2026 en ayemi.org/proyectos. Las tarjetas «Proyecto demostrativo» son demos de
Ayemi, no trabajo para clientes. Video de la serie Web moderna. Guía: CC BY-SA 4.0.
