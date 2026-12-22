# Comandos · La carrera de lenguajes en tu terminal

`carrera.py` dibuja con texto el top 8 de lenguajes de la Encuesta de Desarrolladores de Stack Overflow, de 2019 a 2025,
con las cifras tal como se publicaron. No cambia nada en tu computadora: solo imprime.

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux, si tienes Python 3. Cada comando va en su
propia línea: cópialo y pégalo tal cual. En algunas computadoras con Windows el comando se llama `py` en vez de
`python`; en Mac y Linux puede llamarse `python3`.

## 1. Descarga el programa

Descarga [`carrera.py`](carrera.py) desde esta carpeta del repositorio y entra en la carpeta donde lo guardaste (por
ejemplo, Descargas):

```bash
cd ~/Downloads
```

Si tu carpeta se llama distinto, cambia `Downloads` por su nombre.

## 2. Corre la carrera

```bash
python carrera.py
```

Muestra un año cada 1.5 segundos, de 2019 a 2025. Al final dice:

```text
JavaScript, primero los siete años. ¿Y en 2026? La respuesta está en README.md.
```

Para verla toda de una vez, sin esperar:

```bash
python carrera.py --sin-pausa
```

## 3. Un solo año

```bash
python carrera.py --anio 2024
```

Debe mostrar:

```text
=== 2024 ===
1. JavaScript               #################################### 62.3 %
2. HTML/CSS                 ############################## 52.9 %
3. Python                   ############################# 51 %
4. SQL                      ############################# 51 %
5. TypeScript               ###################### 38.5 %
6. Bash/Shell               ################### 33.9 %
7. Java                     ################# 30.3 %
8. C#                       ############### 27.1 %
```

Es el empate del video: Python y SQL, 51 % cada uno. Si pides un año sin datos (`--anio 2018`), te lo dice en vez de
inventar.

## Sin instalar nada: en Google Colab

Abre https://colab.research.google.com, crea un cuaderno nuevo, pega todo el contenido de `carrera.py` en una celda y
cambia la última línea, `sys.exit(main(sys.argv[1:]))`, por esta:

```python
main(["--sin-pausa"])
```

Pulsa el botón de ejecutar de la celda. Colab es gratis y corre en el navegador, con límites de uso que pueden variar.

## Practica en cinco minutos

1. Abre `carrera.py` y cambia `ANCHO = 40` por `ANCHO = 60`: las barras se alargan, los números no cambian.
2. Agrega el año 2026 a `DATOS` con las cifras de la sección «La respuesta» de [`README.md`](README.md) y corre
   `python carrera.py --anio 2026`. Recuerda que su base no es igual a la de los años anteriores.

Probado el 21 de diciembre de 2026 con Python 3.12.4 en Git Bash (Windows).
