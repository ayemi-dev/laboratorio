# Tu mensaje cruza el océano

Video de la serie **Web desde cero** del Laboratorio Ayemi, contado en un pizarrón verde con gis. Si ya viste
[qué pasa cuando escribes una dirección web](../x7-que-pasa-url-pizarra/), aquí va **el viaje físico**: por dónde pasan
tus datos hasta llegar al otro lado del mar, y cómo regresan.

## El viaje en seis pasos

| Paso | Qué pasa | Cómo lo dice la fuente |
|---|---|---|
| 1. Paquetes | Tu mensaje viaja partido en **paquetes**, pedacitos de datos | «When data is sent across the web, it is sent in multiple small chunks called packets.» (MDN, How the web works) |
| 2. Router | El **router** de tu casa une tu red con las demás | «we divide computers into separate local networks and connect these networks using a device called a router.» (MDN, How does the Internet work?) |
| 3. DNS | El **DNS** traduce el nombre del servidor a su **dirección IP**, como una libreta de direcciones | «The Domain Name System (DNS) is like an address book for websites.» (MDN, How the web works) · «this process of mapping a domain name to the appropriate IP address is known as a DNS lookup.» (MDN, glosario) |
| 4. De router en router | Cada router decide a dónde mandar cada paquete; internet es una red de redes unidas por cables | «a router is a networking device that decides where to direct data packets.» (MDN, glosario) · «We just need the physical medium (cables) to connect all these routers.» (MDN, How does the Internet work?) |
| 5. Bajo el mar | Entre continentes, los paquetes cruzan por **cables submarinos** | «More than 99 per cent of international data traffic is carried by a network of about 500 submarine telecommunications cables spanning over 1.7 million kilometres worldwide.» (UIT, 27 de febrero de 2025) |
| 6. El regreso | El servidor responde, y la respuesta también viaja en paquetes que tu equipo arma | «The browser assembles the small chunks into a complete web page and displays it to you.» (MDN, How the web works) |

¿Y si se pierde un paquete? Se pide **solo ese**: «it's quicker and easier for the client to request the missing
packets rather than an entire file.» (MDN, How the web works)

¿Y si se rompe un cable? Pasa más de lo que crees: la UIT cuenta «an average of 150 to 200 faults reported globally each
year» (27 de febrero de 2025) y «Over 170 cable repairs were reported worldwide in 2025» (nota de contexto, abril de
2026).

## ¿Cuánto tarda? Mídelo tú

El video termina con una pregunta: **¿cuánto crees que tarda?** No te damos el número: depende de dónde estés tú y de
dónde esté el servidor. En [`comandos.md`](comandos.md) lo mides con `ping` (el tiempo de ida y vuelta) y ves el camino,
router por router, con `tracert` (o `traceroute` en Mac y Linux).

## Archivos

| Archivo | Para qué |
|---|---|
| [`comandos.md`](comandos.md) | Cada comando, cómo leer su salida y una práctica de cinco minutos |

## Fuentes

| Recurso | Enlace |
|---|---|
| UIT · comunicado del 27/02/2025 | https://www.itu.int/en/mediacentre/Pages/PR-2025-02-27-submarine-cables-summit-nigeria.aspx |
| UIT · comunicado del 10/07/2026 | https://www.itu.int/en/mediacentre/Pages/PR-2026-07-10-Submarine-cable-resilience-report.aspx |
| UIT · Submarine cable resilience | https://www.itu.int/en/mediacentre/backgrounders/Pages/submarine-cable-resilience.aspx |
| MDN · How the web works | https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works |
| MDN · How does the Internet work? | https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/How_does_the_Internet_work |
| MDN · glosario: DNS, Router, Packet | https://developer.mozilla.org/en-US/docs/Glossary/DNS · https://developer.mozilla.org/en-US/docs/Glossary/Router · https://developer.mozilla.org/en-US/docs/Glossary/Packet |
| Microsoft · ping y tracert | https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ping · https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tracert |
| ping y traceroute en Linux | https://man7.org/linux/man-pages/man8/ping.8.html · https://man7.org/linux/man-pages/man8/traceroute.8.html |
| Video anterior de esta parte | [`../x7-que-pasa-url-pizarra/`](../x7-que-pasa-url-pizarra/) |

Datos verificados el 23 de diciembre de 2026 en la UIT (Unión Internacional de Telecomunicaciones), en MDN Web Docs
(«How the web works», modificada el 20 de julio de 2026; «How does the Internet work?», modificada el 4 de septiembre de
2026) y en la documentación de ping y tracert de Microsoft. Ayemi no tiene relación con la UIT, Mozilla ni Microsoft.

---
Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
