# Esta placa abre una página: del QR en el cobre a ayemi.org

**Enlace por Ayemi** es una de nuestras placas educativas: ESP32-S3, 90 × 60 mm, dos capas. En su cara inferior, dibujado
en la serigrafía, lleva un **QR de 14 mm**. Lo escaneas con el celular y se abre su ficha en
[ayemi.org/pcb](https://ayemi.org/pcb#esp32). Esta guía explica cómo, con el código real, y te deja los comandos para
comprobarlo y hacer el tuyo.

Video de la saga B · PCB, después de [la placa por planchado](../b1-pcb-planchado/), [el perforado](../b2-pcb-perforado/)
y [la soldadura fría](../b3-soldadura-fria/): ahora una placa diseñada en Ayemi que lleva su propia dirección en el
cobre.

> **La verdad de la placa:** Enlace está en **Diseño completo** (ERC y DRC en 0, renders y firmware que compila) y
> **todavía no se fabrica**. La placa del video es su diseño en 3D, armado con sus archivos de fabricación (Gerber). El
> diseño es abierto: [pcb-ayemi/placas/enlace-esp32s3](https://github.com/ayemi-dev/pcb-ayemi/tree/main/placas/enlace-esp32s3).

## La cadena, en cuatro pasos

| # | Qué pasa | Dónde está |
|---|---|---|
| 1 | El QR guarda **una dirección corta**: `https://ayemi.org/p/esp32`. No guarda la página | La serigrafía de la cara inferior de la placa |
| 2 | El teléfono abre esa dirección y el servidor responde con una **redirección temporal** | `nginx.conf` de ayemi.org (o su equivalente en `vercel.json`) |
| 3 | La redirección manda a `/pcb#esp32`, la página de las placas | La cabecera `Location` de la respuesta |
| 4 | `#esp32` es el **id de la tarjeta** de Enlace: la página baja sola hasta ella | `GaleriaPlacas.jsx` |

### 1. El QR: versión 2-M, 25 × 25 módulos, 14 mm

El QR se genera con código, a partir de la dirección, con la biblioteca [segno](https://segno.readthedocs.io/) de Python:

```python
qr = segno.make(args.url, error="m", micro=False)
```

(`pcb-ayemi/tools/qr_serigrafia.py`, línea 66.) Para `https://ayemi.org/p/esp32` sale un QR **versión 2** con corrección
de errores **M**:

- **Versión 2 = 25 × 25 módulos.** La versión 1 tiene 21 × 21 y cada versión suma 4 módulos por lado (DENSO WAVE).
- **M recupera hasta el 15 % de los datos** si el QR se raya o se ensucia (segno: «M · recovers 15% of data»). Es el nivel
  que más se usa (DENSO WAVE: «Typically, Level M (15%) is most frequently selected.»).
- `micro=False` pide un QR normal y no un Micro QR (segno: «If set to False, a QR code is generated.»).
- En la placa mide **14 mm** de lado (`spec/pcb.yaml`, `lado_mm: 14`) y va **en espejo** en la serigrafía de la cara
  inferior, para que se lea bien al ver la placa por abajo.

Una dirección corta cabe en una versión más chica: menos módulos y, en los mismos 14 mm, cada módulo más grande.

### 2 y 3. La redirección temporal

En el servidor de ayemi.org, una regla por placa:

```nginx
location ~ ^/p/esp32/?$ { return 302 "/pcb#esp32"; }
```

(`ayemi-portfolio/nginx.conf`, línea 26. En `vercel.json` es la misma regla con `"permanent": false`, que responde 307.)

- **302 Found** y **307 Temporary Redirect** dicen lo mismo para un QR: el recurso se movió **por ahora** a la dirección de
  la cabecera `Location`, y el navegador la abre solo (MDN).
- **¿Por qué temporal?** Porque la dirección corta está en el cobre y no se puede cambiar, pero el destino sí: si mañana
  la ficha se muda, se cambia la regla y los QR de las placas ya hechas siguen funcionando. El código lo dice así:

  > La dirección corta es permanente porque está impresa en cobre; el destino puede cambiar. Por eso la redirección es
  > temporal (307/302): si la ficha se muda, se cambia el destino y los QR fabricados siguen funcionando.
  > (`ayemi-portfolio/src/config/placas.js`)

- La dirección corta vive en **tres sitios que deben coincidir**: `corto: 'esp32'` en `src/config/placas.js`, la regla de
  `vercel.json` y la de `nginx.conf`.

### 4. El ancla `#esp32`

Cada tarjeta de placa usa su nombre corto como id:

```jsx
<Tarjeta como="li" id={placa.slug} className="scroll-mt-20">
```

(`ayemi-portfolio/src/features/pcb/GaleriaPlacas.jsx`, línea 151.) Por eso `/pcb#esp32` baja directo a la tarjeta de
Enlace; `scroll-mt-20` deja aire arriba para que la barra de la página no la tape. En la tarjeta, el botón **«Inferior»**
muestra la cara de abajo de la placa, con el mismo QR.

## Pruébalo

Paso a paso en [`comandos.md`](comandos.md): ver la redirección con `curl`, leer el QR del render de la página con
OpenCV y hacer tu propio QR con segno.

## Si haces tu propia placa con QR

- Pon en el QR **una dirección corta tuya** que redirija a la página, no la dirección larga de la página.
- Usa **redirección temporal** (302 o 307) para poder cambiar el destino.
- Corrección **M** o más; **no** Micro QR; deja la **zona de silencio** (el margen claro alrededor).
- Comprueba que se lee **antes de fabricar**: en el render y en una impresión a escala 1:1.

## Documentación y fuentes

| Recurso | Enlace |
|---|---|
| La ficha de Enlace en ayemi.org | https://ayemi.org/pcb#esp32 |
| El diseño de Enlace (KiCad, Gerber, BOM y firmware) | https://github.com/ayemi-dev/pcb-ayemi/tree/main/placas/enlace-esp32s3 |
| MDN · 302 Found | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/302 |
| MDN · 307 Temporary Redirect | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/307 |
| MDN · cabecera Location | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Location |
| segno · `segno.make` y niveles de corrección | https://segno.readthedocs.io/en/latest/api.html |
| DENSO WAVE · corrección de errores | https://www.qrcode.com/en/about/error_correction.html |
| DENSO WAVE · versiones del QR | https://www.qrcode.com/en/about/version.html |

Verificado el 24 de diciembre de 2026 en el código de ayemi.org (commit `f772d3c`), en el repositorio de las placas
(commit `90946e3`), en MDN Web Docs, en la documentación de segno y en el sitio de DENSO WAVE. QR Code es marca
registrada de DENSO WAVE INCORPORATED. Ayemi no tiene relación con DENSO WAVE, con Mozilla ni con los autores de segno.

---
Guía: CC BY-SA 4.0 · ¿Tu prototipo necesita su propia placa? La diseñamos contigo: https://ayemi.org/pcb
