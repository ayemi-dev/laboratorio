# Comandos · ¿Qué pasa en el segundo en que escribes una dirección web?

Funciona igual en **Git Bash** (Windows) y en la **Terminal** de Mac y Linux. Cada comando va en su propia línea:
cópialo y pégalo tal cual. Ninguno cambia nada en tu computadora: solo preguntan y muestran.

## 1. El DNS: ¿cuál es la dirección real?

```bash
nslookup ayemi.org
```

`nslookup` le pregunta al DNS por un nombre. La salida tiene dos partes:

- Arriba, `Server` y `Address`: **quién te contestó** (el servidor de DNS que usa tu red).
- Abajo, después de `Name: ayemi.org`, uno o más renglones `Address` (o `Addresses`): **la dirección real** del
  servidor de la página. Es lo que tu navegador busca en el paso 1.

Si dice `Non-authoritative answer`, no es un error. Los servidores de DNS guardan las respuestas un rato; MDN lo
explica: guardan la información «for some time before it is automatically invalidated».

> La dirección puede ser distinta de la que vea otra persona, o cambiar con el tiempo: por eso el video no muestra
> ningún número.

## 2. La conexión segura: ¿se ve el TLS?

```bash
curl -v -o /dev/null https://ayemi.org
```

- `-v` hace que curl cuente lo que pasa por dentro («Make curl output verbose information during the operation»).
- `-o /dev/null` tira el contenido de la página para que no llene la pantalla (`-o`: «Write output to the given file
  instead of stdout»).

Busca, entre los renglones que empiezan con `*`, uno que mencione **TLS** (por ejemplo, la versión que usó la conexión).
Ese es el paso 2: antes de pedir nada, tu computadora y el servidor abren una conexión cifrada. Los renglones que
empiezan con `>` son **tu petición**; los que empiezan con `<`, **la respuesta**.

## 3. La respuesta: ¿dónde está el 200?

```bash
curl -I https://ayemi.org
```

`-I` trae **solo los encabezados** de la respuesta («Fetch the headers only»). El primer renglón empieza con `HTTP` y
trae el número **200**: es el «200 OK» del video, la forma en que el servidor dice que tu petición salió bien.

## Practica en cinco minutos

1. Corre `nslookup` con otra dirección que uses a diario y compara: cada nombre tiene su dirección real.
2. Corre `curl -I` con otra dirección que uses a diario y busca su primer renglón: ¿también trae un 200?
3. En `curl -v`, cuenta cuántos renglones empiezan con `>`: esa es toda tu petición.

## Avisos

- **En Windows usa Git Bash** para copiar los comandos tal cual (`/dev/null` es de Git Bash, Mac y Linux).
- Los textos exactos de las salidas cambian según tu sistema y tu versión de curl; lo que importa es lo que se señala
  arriba: la dirección, el renglón de TLS y el 200.

---
Datos verificados el 20 de diciembre de 2026 en MDN Web Docs («How the web works», «What is a domain name?», glosario de
HTTPS y TLS, 200 OK), en el manual de curl 8.24.1 y en la documentación de nslookup de Microsoft. Ayemi no tiene relación
con Mozilla, curl ni Microsoft. Guía: CC BY-SA 4.0.
