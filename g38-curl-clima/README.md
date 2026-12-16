# curl te dibuja el clima en la terminal

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi y continuación de
[La terminal sin miedo: diez comandos para empezar](../g4-terminal-sin-miedo/) y
[La terminal: lee y filtra un JSON grande con jq](../g35-jq-json/). `curl` pide una página por internet y te la
muestra en la terminal; [wttr.in](https://github.com/chubin/wttr.in) es un servicio del clima hecho para eso: a `curl`
le contesta con el clima **dibujado con letras**.

## La idea: el clima, dibujado

```bash
curl 'es.wttr.in/Oaxaca?0'
```

| Parte | Qué hace |
|---|---|
| `es.` | El texto sale en español |
| `Oaxaca` | La ciudad (cámbiala por la tuya; si tiene espacios, usa `+`: `Ciudad+de+Mexico`) |
| `?0` | Solo el clima de ahora, sin la tabla de tres días |

Sale algo así (el clima y los números son los de la hora en que lo corres):

```text
Pronóstico del tiempo en: Oaxaca

      \   /     Despejado
       .-.      15 °C
    ― (   ) ―   ↘ 6 km/h
       `-’      10 km
      /   \     0.0 mm
```

El dibujo es el cielo de ese momento (sol, nubes, lluvia…) y al lado van los grados y el viento.

## Solo la temperatura, en una línea

```bash
curl 'es.wttr.in/Oaxaca?format=%t\n'
```

`format` pide una sola línea y `%t` es la temperatura. El `\n` del final hace que el prompt quede en su renglón. Las
**comillas simples** van en los dos comandos: sin ellas, Bash toma el `?` como comodín y el `\n` no llega como tal.

## Archivos

| Archivo | Para qué |
|---|---|
| [`comandos.md`](comandos.md) | Cada comando del video, más opciones, el clima en JSON para jq, los avisos y la práctica de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| wttr.in (README: uso, formatos e idiomas) | https://github.com/chubin/wttr.in |
| Ayuda del servicio (todas las opciones) | https://wttr.in/:help |
| Videos anteriores de la serie | [`../g4-terminal-sin-miedo/`](../g4-terminal-sin-miedo/) y [`../g35-jq-json/`](../g35-jq-json/) |

Datos verificados el 10 de diciembre de 2026 en github.com/chubin/wttr.in y en `wttr.in/:help` (licencia Apache 2.0).
Ayemi no tiene relación con wttr.in ni con GitHub.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
