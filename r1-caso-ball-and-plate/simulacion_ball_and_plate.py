"""Simulación de una balanza ball and plate (bola sobre placa) vista desde arriba.

Laboratorio Ayemi · R1 · caso real (datos anónimos). Pantalla dividida:
a la izquierda «PID sin sintonizar» (la bola oscila y se sale), a la derecha
«PID sintonizado» (la bola vuelve al centro y se queda).

Es un modelo SENCILLO y honesto, no una réplica de una balanza real:

- La bola rueda sin resbalar. Por eje, su aceleración es
      a = (5/7) · g · sen(θ)
  donde θ es la inclinación de la placa en ese eje. El 5/7 sale de que la
  inercia de giro de una esfera maciza se suma a la de traslación
  (Bodson, Universidad de Utah, «Ball and Beam», ecuación 2).
- Los dos ejes se tratan por separado: un PID para x y otro para y, con las
  mismas ganancias.
- El servo no llega al instante: la placa sigue al ángulo pedido con un retraso
  de primer orden (constante de tiempo TAU_SERVO) y nunca pasa de ANGULO_MAX.
- La posición se «mide» 50 veces por segundo con un ruido pequeño (RUIDO_M),
  como el de una pantalla táctil resistiva; la derivada se filtra.
- No hay holgura, fricción ni rebotes: con ellos, sintonizar sería más difícil.

Uso (Python 3.10 o más reciente, con numpy y Pillow):

    python simulacion_ball_and_plate.py --solo-datos
    python simulacion_ball_and_plate.py --cuadro 3.0
    python simulacion_ball_and_plate.py --salida cuadros
    python simulacion_ball_and_plate.py --kp 0.3 --ki 0.05 --kd 0.2 --solo-datos

Con --salida escribe un PNG por cuadro; si encuentra ffmpeg (en el PATH o en la
variable AYEMI_FFMPEG), además arma simulacion.mp4 en esa carpeta.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

# --- Física y planta -------------------------------------------------------
G = 9.81                 # m/s², gravedad
FACTOR_ESFERA = 5 / 7    # esfera maciza que rueda sin resbalar
MEDIA_PLACA = 0.10       # m: la placa mide 20 × 20 cm; el centro es (0, 0)
RADIO_BOLA = 0.0125      # m: bola de 25 mm (solo para dibujar)
TAU_SERVO = 0.08         # s: retraso del servo que inclina la placa
ANGULO_MAX = np.radians(12)   # la placa no se inclina más de 12°
DT = 0.002               # s: paso de la física
DT_CONTROL = 0.02        # s: el control lee y corrige 50 veces por segundo
RUIDO_M = 0.0015         # m: ruido de medición (1.5 mm, desviación estándar)
FILTRO_DERIVADA = 0.3    # 0 a 1: cuánto pesa la derivada nueva (filtro paso bajo)
INTEGRAL_MAX = 0.15      # m·s: límite del término integral (anti-acumulación)

# Arranque igual en los dos lados: la bola suelta lejos del centro.
POSICION_INICIAL = (0.060, -0.045)   # m
VELOCIDAD_INICIAL = (0.0, 0.030)     # m/s
SEMILLA = 7                          # el mismo ruido en cada corrida

# --- Ganancias (en radianes de placa por metro de error) -------------------
# Sin sintonizar: la proporcional empuja a la bola hacia el centro, pero sin
# derivativa nada la frena; con el retraso del servo y la integral, cada vaivén
# sale más grande que el anterior hasta que la bola cruza el borde (unos 4 s).
SIN_SINTONIZAR = {"kp": 0.3, "ki": 0.05, "kd": 0.0}
# Sintonizado: la derivativa frena la bola antes de que se pase del centro.
# Lazo cerrado aproximado: s² + 7·Kd·s + 7·Kp → ωn ≈ 1.96 rad/s, ζ ≈ 0.62.
SINTONIZADO = {"kp": 0.55, "ki": 0.05, "kd": 0.35}

# --- Dibujo (tokens del Manual de Identidad v2.2) ---------------------------
ANCHO, ALTO = 824, 960
FPS = 30
SEGUNDOS = 7.5
LIENZO = "#0E1217"        # Grafito 900 (--ay-lienzo)
SUPERFICIE = "#1A1D21"    # Grafito 800 (--ay-superficie)
BORDE = "#24282E"         # Grafito 700 (--ay-borde)
BORDE_FUERTE = "#333941"  # Grafito 600 (--ay-borde-fuerte)
TEXTO = "#E2E8F0"         # Grafito 100 (--ay-texto)
TEXTO_SUAVE = "#949CA8"   # Grafito 300 (--ay-texto-suave)
ACENTO = "#0BC5EA"        # Cian 500 (--ay-acento)
ACENTO_ACTIVO = "#08A0C0" # Cian 600 (--ay-acento-activo), la estela
EXITO = "#22C79B"         # --ay-exito
ERROR = "#F0475E"         # --ay-error

LADO_PLACA = 368          # px que mide la placa en pantalla
ESCALA = LADO_PLACA / (2 * MEDIA_PLACA)   # px por metro
SEPARACION = 40           # px entre los dos paneles
Y_PLACA = 250             # px: borde de arriba de las placas


@dataclass
class Resultado:
    t: np.ndarray
    pos: np.ndarray           # (n, 2) en metros
    salio_en: float | None    # segundo en que la bola cruzó el borde
    quieta_en: float | None   # segundo desde el que queda a menos de 5 mm del centro


def simular(kp: float, ki: float, kd: float, segundos: float = SEGUNDOS) -> Resultado:
    """Integra la bola y los dos PID. Devuelve la trayectoria muestreada a FPS."""
    rng = np.random.default_rng(SEMILLA)
    pos = np.array(POSICION_INICIAL, dtype=float)
    vel = np.array(VELOCIDAD_INICIAL, dtype=float)
    angulo = np.zeros(2)          # inclinación real de la placa
    pedido = np.zeros(2)          # inclinación que pide el PID
    integral = np.zeros(2)
    derivada = np.zeros(2)
    error_previo = None
    salio_en = None

    pasos = int(round(segundos / DT))
    cada_control = int(round(DT_CONTROL / DT))
    cada_cuadro = int(round(1 / (FPS * DT)))
    muestras_t, muestras_pos = [], []

    for i in range(pasos + 1):
        t = i * DT
        if i % cada_cuadro == 0:
            muestras_t.append(t)
            muestras_pos.append(pos.copy())
        if i % cada_control == 0 and salio_en is None:
            medida = pos + rng.normal(0.0, RUIDO_M, 2)
            error = -medida                       # la referencia es el centro
            integral = np.clip(integral + error * DT_CONTROL, -INTEGRAL_MAX, INTEGRAL_MAX)
            if error_previo is not None:
                nueva = (error - error_previo) / DT_CONTROL
                derivada = (1 - FILTRO_DERIVADA) * derivada + FILTRO_DERIVADA * nueva
            error_previo = error
            pedido = np.clip(kp * error + ki * integral + kd * derivada, -ANGULO_MAX, ANGULO_MAX)
        if salio_en is None:
            angulo += (pedido - angulo) * DT / TAU_SERVO
            acel = FACTOR_ESFERA * G * np.sin(angulo)
        else:
            acel = np.zeros(2)                    # fuera de la placa ya no la controla nadie
        vel += acel * DT
        pos += vel * DT
        if salio_en is None and np.max(np.abs(pos)) > MEDIA_PLACA:
            salio_en = t

    t_arr = np.array(muestras_t)
    pos_arr = np.array(muestras_pos)
    quieta_en = None
    if salio_en is None:
        dist = np.hypot(pos_arr[:, 0], pos_arr[:, 1])
        fuera = np.nonzero(dist >= 0.005)[0]
        if len(fuera) == 0:
            quieta_en = 0.0
        elif fuera[-1] + 1 < len(t_arr):
            quieta_en = float(t_arr[fuera[-1] + 1])
    return Resultado(t_arr, pos_arr, salio_en, quieta_en)


def cargar_fuente(ruta: Path | None, tam: int) -> ImageFont.ImageFont:
    """Plus Jakarta Sans en peso 700 si está; si no, la fuente de Pillow."""
    candidatos = [ruta] if ruta else []
    candidatos.append(Path(__file__).resolve().parent.parent / "marca" / "fuentes" / "PlusJakartaSans[wght].ttf")
    for c in candidatos:
        if c and c.exists():
            fuente = ImageFont.truetype(str(c), tam)
            try:
                fuente.set_variation_by_axes([700])
            except (OSError, AttributeError):
                pass
            return fuente
    return ImageFont.load_default(size=tam)


def texto_centrado(d: ImageDraw.ImageDraw, cx: float, y: float, s: str, fuente, color: str) -> None:
    ancho = d.textlength(s, font=fuente)
    d.text((cx - ancho / 2, y), s, font=fuente, fill=color)


def dibujar_placa(res: Resultado, k: int) -> Image.Image:
    """La placa vista desde arriba, en su propia imagen: lo que sale del borde se corta."""
    placa = Image.new("RGB", (LADO_PLACA, LADO_PLACA), LIENZO)
    d = ImageDraw.Draw(placa)
    d.rounded_rectangle([0, 0, LADO_PLACA - 1, LADO_PLACA - 1], radius=16,
                        fill=SUPERFICIE, outline=BORDE_FUERTE, width=3)
    c = LADO_PLACA / 2
    d.line([c - 18, c, c + 18, c], fill=BORDE_FUERTE, width=3)
    d.line([c, c - 18, c, c + 18], fill=BORDE_FUERTE, width=3)

    def a_px(p):
        return c + p[0] * ESCALA, c - p[1] * ESCALA

    # Estela: el último segundo de recorrido.
    desde = max(0, k - FPS)
    puntos = [a_px(p) for p in res.pos[desde:k + 1]]
    if len(puntos) > 1:
        d.line(puntos, fill=ACENTO_ACTIVO, width=4, joint="curve")
    bx, by = a_px(res.pos[k])
    r = RADIO_BOLA * ESCALA
    d.ellipse([bx - r, by - r, bx + r, by + r], fill=ACENTO)
    # El borde va encima: la bola que se sale se ve «caer» por la orilla.
    d.rounded_rectangle([0, 0, LADO_PLACA - 1, LADO_PLACA - 1], radius=16, outline=BORDE_FUERTE, width=3)
    return placa


def dibujar_panel(img, d, x0, titulo, ganancias, res: Resultado, k: int, fuentes, ok_texto, mal_texto):
    f31, f49 = fuentes
    cx = x0 + LADO_PLACA / 2
    texto_centrado(d, cx, 96, titulo[0], f49, TEXTO)
    texto_centrado(d, cx, 96 + 58, titulo[1], f49, ACENTO)
    img.paste(dibujar_placa(res, k), (int(round(x0)), Y_PLACA))
    t = res.t[k]

    kp, ki, kd = ganancias["kp"], ganancias["ki"], ganancias["kd"]
    y_g = Y_PLACA + LADO_PLACA + 28
    texto_centrado(d, cx, y_g, f"Kp {kp:g} · Ki {ki:g}", f31, TEXTO_SUAVE)
    texto_centrado(d, cx, y_g + 42, f"Kd {kd:g}", f31, TEXTO_SUAVE)
    y_e = y_g + 120
    if res.salio_en is not None and t >= res.salio_en:
        texto_centrado(d, cx, y_e, mal_texto, f49, ERROR)
    elif res.quieta_en is not None and t >= res.quieta_en + 0.5:
        texto_centrado(d, cx, y_e, ok_texto, f49, EXITO)


def cuadro(k: int, izq: Resultado, der: Resultado, g_izq, g_der, fuentes) -> Image.Image:
    img = Image.new("RGB", (ANCHO, ALTO), LIENZO)
    d = ImageDraw.Draw(img)
    f31, _ = fuentes
    # Etiqueta «Simulación», siempre visible.
    etiqueta = "Simulación"
    ancho = d.textlength(etiqueta, font=f31)
    d.rounded_rectangle([2, 8, ancho + 66, 64], radius=16, fill=SUPERFICIE, outline=BORDE_FUERTE, width=2)
    d.ellipse([22, 28, 38, 44], fill=ACENTO)
    d.text((50, 16), etiqueta, font=f31, fill=TEXTO)
    x_izq = (ANCHO - 2 * LADO_PLACA - SEPARACION) / 2
    x_der = x_izq + LADO_PLACA + SEPARACION
    dibujar_panel(img, d, x_izq, ("PID sin", "sintonizar"), g_izq, izq, k, fuentes, "Al centro", "Se salió")
    dibujar_panel(img, d, x_der, ("PID", "sintonizado"), g_der, der, k, fuentes, "Al centro", "Se salió")
    return img


def buscar_ffmpeg() -> str | None:
    return os.environ.get("AYEMI_FFMPEG") or shutil.which("ffmpeg")


def main() -> int:
    p = argparse.ArgumentParser(description="Ball and plate con PID: sin sintonizar contra sintonizado.")
    p.add_argument("--kp", type=float, help="Kp del lado sin sintonizar")
    p.add_argument("--ki", type=float, help="Ki del lado sin sintonizar")
    p.add_argument("--kd", type=float, help="Kd del lado sin sintonizar")
    p.add_argument("--segundos", type=float, default=SEGUNDOS)
    p.add_argument("--salida", type=Path, help="carpeta para los cuadros PNG (y simulacion.mp4)")
    p.add_argument("--cuadro", type=float, help="saca un solo cuadro en ese segundo (cuadro-<s>.png)")
    p.add_argument("--fuente", type=Path, help="ruta de PlusJakartaSans[wght].ttf")
    p.add_argument("--solo-datos", action="store_true", help="solo imprime qué pasa en cada lado")
    a = p.parse_args()

    g_izq = dict(SIN_SINTONIZAR)
    for clave in ("kp", "ki", "kd"):
        if getattr(a, clave) is not None:
            g_izq[clave] = getattr(a, clave)
    izq = simular(**g_izq, segundos=a.segundos)
    der = simular(**SINTONIZADO, segundos=a.segundos)

    for nombre, g, r in (("Sin sintonizar", g_izq, izq), ("Sintonizado", SINTONIZADO, der)):
        estado = (f"se sale de la placa a los {r.salio_en:.2f} s" if r.salio_en is not None
                  else f"queda a menos de 5 mm del centro desde {r.quieta_en:.2f} s" if r.quieta_en is not None
                  else "sigue moviéndose al final")
        print(f"{nombre}: Kp {g['kp']:g} · Ki {g['ki']:g} · Kd {g['kd']:g} → {estado}")
    if a.solo_datos:
        return 0

    fuentes = (cargar_fuente(a.fuente, 31), cargar_fuente(a.fuente, 49))
    if a.cuadro is not None:
        k = min(int(round(a.cuadro * FPS)), len(izq.t) - 1)
        destino = (a.salida or Path(".")) / f"cuadro-{a.cuadro:g}.png"
        destino.parent.mkdir(parents=True, exist_ok=True)
        cuadro(k, izq, der, g_izq, SINTONIZADO, fuentes).save(destino)
        print(f"Cuadro: {destino}")
        return 0

    carpeta = a.salida or Path("cuadros")
    carpeta.mkdir(parents=True, exist_ok=True)
    for k in range(len(izq.t)):
        cuadro(k, izq, der, g_izq, SINTONIZADO, fuentes).save(carpeta / f"{k:04d}.png")
    print(f"{len(izq.t)} cuadros en {carpeta}")
    ffmpeg = buscar_ffmpeg()
    if ffmpeg:
        mp4 = carpeta / "simulacion.mp4"
        subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-framerate", str(FPS),
                        "-i", str(carpeta / "%04d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                        str(mp4)], check=True)
        print(f"Video: {mp4}")
    else:
        print("No encontré ffmpeg: quedan solo los PNG.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
