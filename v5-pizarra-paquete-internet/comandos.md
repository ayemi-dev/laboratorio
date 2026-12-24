# Comandos · Tu mensaje cruza el océano

Tres comandos para ver tu propio viaje. Cada uno va en su propia línea: cópialo y pégalo tal cual. Ninguno cambia nada
en tu computadora: solo preguntan y muestran.

- **Windows:** en **Git Bash** o en la terminal de Windows (PowerShell o Símbolo del sistema), usa los bloques
  «Windows».
- **Mac y Linux:** en la Terminal, usa los bloques «Mac y Linux».

## 1. El DNS: el nombre se vuelve dirección

Igual en los tres sistemas:

```bash
nslookup ayemi.org
```

Abajo, después de `Name: ayemi.org`, salen uno o más renglones `Address` (o `Addresses`): esa es **la dirección IP**
que el DNS encontró para el nombre. Es el paso 3 del video. Si dice `Non-authoritative answer`, no es un error.

> La dirección puede ser distinta de la que vea otra persona o cambiar con el tiempo: por eso el video no muestra ningún
> número.

## 2. ¿Cuánto tarda? El tiempo de ida y vuelta

Windows:

```bash
ping -n 4 ayemi.org
```

Mac y Linux:

```bash
ping -c 4 ayemi.org
```

Los dos mandan **4** mensajes cortos y esperan la respuesta de cada uno. En Windows, `-n` es el número de mensajes
(«Specifies the number of echo Request messages be sent. The default is 4.»); en Mac y Linux, `-c` («Stop after sending
count ECHO_REQUEST packets.»).

Cada renglón de respuesta trae un `time=` (en Windows también puede salir `time<1ms`): es el **tiempo de ida y vuelta**
de ese mensaje, en milisegundos. Microsoft lo explica así: las respuestas se muestran «along with round-trip times». Al
final sale un resumen con el mínimo, el máximo y el promedio. **Esa es la respuesta a la pregunta del video, medida desde
tu casa.**

> Si un servidor no contesta `ping` (algunos no lo hacen), verás `Request timed out` o nada: prueba con otra dirección
> que uses a diario.

## 3. El camino, router por router

Windows:

```bash
tracert -h 15 ayemi.org
```

Mac y Linux:

```bash
traceroute -m 15 ayemi.org
```

Cada renglón numerado es **un salto**: un router por el que pasaron tus paquetes («determines the path taken to a
destination», dice Microsoft). `-h 15` (Windows) y `-m 15` (Mac y Linux) cortan la búsqueda en 15 saltos para que no
tarde mucho; sin ellos, el máximo es 30.

- Los tres tiempos de cada renglón son tres medidas de ida y vuelta hasta ese router.
- Un `*` significa que ese router no contestó a tiempo. Es normal: muchos no contestan.
- El primer salto suele ser **el router de tu casa** (paso 2 del video).

## Practica en cinco minutos

1. Corre el `ping` de tu sistema con una página que uses a diario y compara su promedio con el de `ayemi.org`.
2. Corre el `tracert` (o `traceroute`) y cuenta cuántos saltos hubo hasta el último renglón con respuesta.
3. Escribe en los comentarios del video tu promedio de `ping`: ¿le atinaste a tu respuesta?

## Avisos

- No pegues tus direcciones IP en público (ni en los comentarios): con el tiempo y el número de saltos basta.
- Los textos exactos de las salidas cambian según tu sistema y tu idioma; lo que importa es lo que se señala arriba: la
  dirección, el `time=` y los saltos.
- Si `traceroute` no existe en tu Linux, se instala con el gestor de paquetes de tu distribución.

---
Datos verificados el 23 de diciembre de 2026 en la documentación de ping y tracert de Microsoft (actualizada el 16 de
febrero de 2026), en las páginas de manual de ping (iputils 20250605) y traceroute (2.1.6) de man7.org y en MDN Web Docs.
Ayemi no tiene relación con Microsoft, Mozilla ni la UIT. Guía: CC BY-SA 4.0.
