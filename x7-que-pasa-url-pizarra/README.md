# ¿Qué pasa en el segundo en que escribes una dirección web?

Video de la serie **Web desde cero** del Laboratorio Ayemi, contado en una pizarra dibujada a mano. Si ya viste
[los tres pilares de la web](../w1-tres-pilares-web/), aquí va lo que pasa **antes** de que tu navegador reciba el HTML,
el CSS y el JavaScript.

## La idea: cuatro pasos en fila

Escribes `ayemi.org` y das Enter. Según MDN («How the web works»):

| Paso | Qué pasa | Cómo lo dice MDN |
|---|---|---|
| 1. DNS | Tu navegador busca la **dirección real** (la dirección IP) del servidor. El DNS es como una **libreta de direcciones** de los sitios | «The browser goes to the DNS server and finds the real address of the server that the website lives on.» · «The Domain Name System (DNS) is like an address book for websites.» |
| 2. Conexión segura | Con **HTTPS**, todo lo que viaja entre tu navegador y el servidor va **cifrado** con **TLS** | «It uses TLS to encrypt all communication between a client and a server.» |
| 3. Petición | Tu navegador manda una **petición HTTP** pidiendo una copia de la página | «The browser sends an HTTP request message to the server, asking it to send a copy of the website to the client.» |
| 4. Respuesta | El servidor responde **«200 OK»** y manda los archivos en **paquetes** pequeños, que tu navegador arma | «the server sends the client a "200 OK" message» · «as a series of small chunks called packets.» · «The browser assembles the small chunks into a complete web page and displays it to you.» |

¿Por qué en paquetes? Si se pierde uno, se pide **solo ese**: «it's quicker and easier for the client to request the
missing packets rather than an entire file.»

## Míralo con tus propios ojos

En [`comandos.md`](comandos.md) hay tres comandos que enseñan el paso 1 (`nslookup`), el paso 2 (`curl -v`) y el
paso 4 (`curl -I`) con una página real, y cómo leer cada salida. En Windows 10 y 11 no necesitas instalar curl:
«curl is also shipped by Microsoft as part of Windows 10 and 11» (curl.se/windows).

## Archivos

| Archivo | Para qué |
|---|---|
| [`comandos.md`](comandos.md) | Cada comando, cómo leer su salida y una práctica de cinco minutos |

## Fuentes

| Recurso | Enlace |
|---|---|
| MDN · How the web works | https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works |
| MDN · What is a domain name? | https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/What_is_a_domain_name |
| MDN · Overview of HTTP | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview |
| MDN · HTTPS y TLS (glosario) | https://developer.mozilla.org/en-US/docs/Glossary/HTTPS · https://developer.mozilla.org/en-US/docs/Glossary/TLS |
| MDN · 200 OK | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/200 |
| curl · manual | https://curl.se/docs/manpage.html |
| nslookup (Microsoft) | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup |
| Video anterior de esta parte | [`../w1-tres-pilares-web/`](../w1-tres-pilares-web/) |

Datos verificados el 20 de diciembre de 2026 en MDN Web Docs («How the web works», modificada el 20 de julio de 2026),
en el manual de curl 8.24.1 y en la documentación de nslookup de Microsoft. Ayemi no tiene relación con Mozilla, curl
ni Microsoft.

---
Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
