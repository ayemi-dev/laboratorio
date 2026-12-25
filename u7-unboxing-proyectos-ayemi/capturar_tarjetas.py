"""Captura, una por una, las tarjetas de una galería de proyectos.

Abre la página en un Chrome de verdad con tamaño de teléfono (540 × 960 a 2×),
acepta el aviso de cookies con un clic, recorre la página y guarda:

  galeria-completa.png ..... la página entera, de arriba abajo
  cifras.png ............... el bloque de cifras de la cabecera
  tarjeta-NN-<nombre>.png .. cada tarjeta, tal cual se ve
  marco-NN-<nombre>.png .... la captura en su marco de navegador (si la tiene)
  tarjetas.json ............ el texto de cada tarjeta, leído de la página

Uso (desde la carpeta de este archivo):

  python capturar_tarjetas.py
  python capturar_tarjetas.py --url https://ayemi.org/proyectos --salida capturas

Necesita Python 3.10 o más nuevo, el paquete playwright y Google Chrome.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

from playwright.sync_api import sync_playwright


def nombre_corto(texto: str, largo: int = 40) -> str:
    """«Una caja de tienda…» → «una-caja-de-tienda…», sin acentos."""
    sin_acentos = unicodedata.normalize("NFD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", sin_acentos.lower()).strip("-")[:largo].rstrip("-")


def texto_de(elemento, selector: str) -> str:
    encontrados = elemento.locator(selector)
    return encontrados.first.inner_text().strip() if encontrados.count() else ""


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Captura las tarjetas de una galería de proyectos")
    ap.add_argument("--url", default="https://ayemi.org/proyectos")
    ap.add_argument("--salida", default="capturas")
    args = ap.parse_args()

    salida = Path(args.salida)
    salida.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        try:
            navegador = p.chromium.launch(channel="chrome")
        except Exception:
            navegador = p.chromium.launch()
        pagina = navegador.new_page(
            viewport={"width": 540, "height": 960},
            device_scale_factor=2,
            locale="es-MX",
            reduced_motion="reduce",
        )
        pagina.goto(args.url, wait_until="networkidle")

        aviso = pagina.get_by_role("button", name="Entendido")
        if aviso.count() and aviso.first.is_visible():
            aviso.first.click()
            pagina.wait_for_timeout(500)

        # Recorre la página para que carguen todas las imágenes diferidas.
        alto = pagina.evaluate("document.documentElement.scrollHeight")
        for y in range(0, alto + 960, 480):
            pagina.mouse.wheel(0, 480)
            pagina.wait_for_timeout(120)
        pagina.evaluate("window.scrollTo(0, 0)")
        pagina.wait_for_load_state("networkidle")
        pagina.wait_for_timeout(800)

        pagina.screenshot(path=salida / "galeria-completa.png", full_page=True)

        cifras = []
        bloque = pagina.locator("header dl")
        if bloque.count():
            bloque.first.screenshot(path=salida / "cifras.png")
            for caja in bloque.first.locator(":scope > div").all():
                cifras.append({"valor": texto_de(caja, "dd"), "texto": texto_de(caja, "dt")})

        tarjetas = []
        for n, tarjeta in enumerate(pagina.locator("li.luz-tarjeta").all(), start=1):
            titulo = texto_de(tarjeta, "h3")
            base = f"{n:02d}-{nombre_corto(titulo)}"
            tarjeta.scroll_into_view_if_needed()
            pagina.wait_for_timeout(300)
            tarjeta.screenshot(path=salida / f"tarjeta-{base}.png")

            marco = tarjeta.locator(".luz-marco")
            archivo_marco = ""
            if marco.count():
                archivo_marco = f"marco-{base}.png"
                marco.first.screenshot(path=salida / archivo_marco)

            # Dónde queda cada parte dentro de la imagen de la tarjeta (en píxeles
            # de la imagen, a 2×): sirve para recortar sin redibujar nada.
            caja_tarjeta = tarjeta.bounding_box()

            def caja(selector: str) -> list[int] | None:
                encontrados = tarjeta.locator(selector)
                if not encontrados.count() or not caja_tarjeta:
                    return None
                b = encontrados.first.bounding_box()
                if not b:
                    return None
                x, y = b["x"] - caja_tarjeta["x"], b["y"] - caja_tarjeta["y"]
                return [round(v * 2) for v in (x, y, x + b["width"], y + b["height"])]

            enlace = tarjeta.locator("h3 a")
            parrafos = [t.strip() for t in tarjeta.locator("p").all_inner_texts()]
            tarjetas.append({
                "numero": n,
                "titulo": titulo,
                "enlace": enlace.first.get_attribute("href") if enlace.count() else "",
                "etiqueta": next((t.strip() for t in tarjeta.locator("span").all_inner_texts() if t.strip()), ""),
                "dato": parrafos[1] if len(parrafos) > 1 else "",
                "pildoras": [t.strip() for t in tarjeta.locator("ul li").all_inner_texts()],
                "tarjeta": f"tarjeta-{base}.png",
                "marco": archivo_marco,
                "cajas": {
                    "marco": caja(".luz-marco"),
                    "titulo": caja("h3"),
                    "resumen": caja("p"),
                    "dato": caja("p >> nth=1"),
                },
            })

        # Primero se guarda todo; luego se cierra el navegador.
        datos = {"url": args.url, "cifras": cifras, "tarjetas": tarjetas}
        (salida / "tarjetas.json").write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
        for c in cifras:
            print(f"cifra · {c['valor']} {c['texto']}")
        for t in tarjetas:
            extra = f" · {t['dato']}" if t["dato"] else ""
            print(f"{t['numero']:02d} · {t['etiqueta']} · {t['titulo']}{extra}")
        print(f"OK: {len(tarjetas)} tarjetas en {salida}", flush=True)

        navegador.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
