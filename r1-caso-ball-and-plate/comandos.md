# La simulación del ball and plate · paso a paso

Guía del video. Necesitas **Python 3.10 o más reciente**. El modelo y las ganancias están explicados en
[`README.md`](README.md).

## 1. Instala lo que usa

```text
python -m pip install numpy pillow
```

Para armar el video al final necesitas también **ffmpeg** en el PATH (opcional: sin ffmpeg salen solo las imágenes).

## 2. Mira qué pasa en cada lado, sin dibujar nada

En la carpeta donde está `simulacion_ball_and_plate.py`:

```text
python simulacion_ball_and_plate.py --solo-datos
```

Debe decir:

```text
Sin sintonizar: Kp 0.3 · Ki 0.05 · Kd 0 → se sale de la placa a los 3.99 s
Sintonizado: Kp 0.55 · Ki 0.05 · Kd 0.35 → queda a menos de 5 mm del centro desde 2.52 s
```

## 3. Mueve las ganancias

`--kp`, `--ki` y `--kd` cambian el lado **sin sintonizar**; el sintonizado se queda igual para comparar. Por ejemplo,
dale un poco de derivativa:

```text
python simulacion_ball_and_plate.py --kp 0.3 --ki 0.05 --kd 0.2 --solo-datos
```

Ahora la bola ya no se sale (queda al centro desde los 3.71 s). Prueba también:

```text
python simulacion_ball_and_plate.py --kp 0.55 --ki 0.05 --kd 1.0 --solo-datos
python simulacion_ball_and_plate.py --kp 0.55 --ki 0.5 --kd 0.35 --solo-datos
```

Si quieres más tiempo de simulación, súmale `--segundos 10`.

## 4. Saca una imagen de un instante

```text
python simulacion_ball_and_plate.py --cuadro 4
```

Deja `cuadro-4.png` en la carpeta actual: el segundo 4, justo cuando la bola de la izquierda cruza el borde.

## 5. Saca todos los cuadros (y el video)

```text
python simulacion_ball_and_plate.py --salida cuadros
```

Escribe un PNG por cuadro en `cuadros/` (30 por segundo, 7.5 s) y, si encuentra ffmpeg, también
`cuadros/simulacion.mp4`.

La fuente es Plus Jakarta Sans si está en `../marca/fuentes/`; si no, usa la de Pillow. Para otra fuente, pasa su ruta
con `--fuente`.
