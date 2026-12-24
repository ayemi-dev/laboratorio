# Comandos · El noticiero del cómputo en tu terminal

`noticiero.py` da las cinco noticias del video, de 1946 a 1989, letra por letra como un teletipo, cada una con su
fecha, su fuente oficial y el enlace. No cambia nada en tu computadora y no usa internet: solo imprime.

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux, si tienes Python 3. Cada comando va en su
propia línea: cópialo y pégalo tal cual. En algunas computadoras con Windows el comando se llama `py` en vez de
`python`; en Mac y Linux puede llamarse `python3`.

## 1. Descarga el programa

Descarga [`noticiero.py`](noticiero.py) desde esta carpeta del repositorio y entra en la carpeta donde lo guardaste
(por ejemplo, Descargas):

```bash
cd ~/Downloads
```

Si tu carpeta se llama distinto, cambia `Downloads` por su nombre.

## 2. Mira la emisión

```bash
python noticiero.py
```

Escribe las cinco noticias letra por letra, con un segundo de pausa entre una y otra. Al final dice:

```text
Fin de la emisión. ¿Qué noticia no sabías?
```

Para verla toda de una vez, sin esperar:

```bash
python noticiero.py --sin-pausa
```

## 3. Una sola noticia

```bash
python noticiero.py --noticia 5
```

Debe mostrar:

```text
================================================================
NOTICIA 5 DE 5 · MARZO DE 1989
>> NACE LA WEB
En el CERN se escribe la primera propuesta de la World Wide Web.
El 30 de abril de 1993, el CERN libera su código sin regalías.
Fuente: CERN
https://home.cern/science/computing/the-birth-of-the-web/short-history-web/
```

Si pides una que no existe (`--noticia 9`), te dice que elijas de 1 a 5.

## Sin instalar nada: en Google Colab

Abre https://colab.research.google.com, crea un cuaderno nuevo, pega todo el contenido de `noticiero.py` en una celda y
cambia la última línea, `sys.exit(main(sys.argv[1:]))`, por esta:

```python
main(["--sin-pausa"])
```

Pulsa el botón de ejecutar de la celda. Colab es gratis y corre en el navegador, con límites de uso que pueden variar.

## Practica en cinco minutos

1. Abre `noticiero.py` y cambia `ANCHO = 64` por `ANCHO = 40`: los renglones se parten más cortos, el texto no cambia.
2. Agrega una sexta noticia a `NOTICIAS`, con su fecha, su titular, su detalle, su fuente y el enlace oficial, y corre
   `python noticiero.py --noticia 6`. Regla del noticiero: si no tiene fuente oficial, no sale al aire.

Probado el 23 de diciembre de 2026 con Python 3.12.10 en Git Bash (Windows).
