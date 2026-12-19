# find y xargs: borra los .log gigantes de un golpe

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi y continuación de
[La terminal, nivel 7: encuentra cualquier cosa con find y grep](../g26-terminal-buscar/) y
[La terminal, nivel 10: fzf encuentra cualquier archivo con cinco letras](../g37-fzf-buscador/). Allí `find` y fzf
buscaban; aquí `find` elige los registros que pesan de más y `xargs` se los pasa a `rm`: un solo comando limpia todo el
proyecto.

## La idea: elegir, probar en seco y borrar

```bash
find . -name '*.log' -size +1M | wc -l
```

Cuenta cuántos `.log` de más de 1 MB hay en la carpeta donde estás y en todas las de adentro.

```bash
find . -name '*.log' -size +1M -print0 |
xargs -0 -n 1 echo rm
```

**En seco:** con `echo` delante de `rm` no se borra nada; te imprime cada `rm` que haría, uno por renglón. Revisa la
lista.

```bash
find . -name '*.log' -size +1M -print0 |
xargs -0 -n 1 rm
```

**De verdad:** el mismo comando, sin `echo`. Borrar no se deshace: `rm` no manda nada a la papelera.

Los comandos que terminan en `|` siguen en el renglón de abajo: pégalos juntos, como un solo comando.

En el repositorio de práctica:

| Paso | Resultado |
|---|---|
| `du -sh .` antes | `120M` |
| `.log` de más de 1 MB (`wc -l`) | `7` |
| `du -sh .` después | `2.9M` |
| `.log` que quedan (`find . -name '*.log' \| wc -l`) | `21` (los de 1 MB o menos) |

## Archivos

| Archivo | Para qué |
|---|---|
| [`practica.sh`](practica.sh) | Arma el caso del video: `mi-api/`, unos 120 MB de datos falsos (registros grandes y chicos, un CSV y el código de una API pequeña) en un repositorio de Git vacío |
| [`comandos.md`](comandos.md) | Cada comando del video por partes, los avisos y la práctica de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| GNU findutils (`find` y `xargs`) | https://www.gnu.org/software/findutils/ |
| Manual de `find` (`-name`, `-size`, `-print0`) | https://man7.org/linux/man-pages/man1/find.1.html |
| Manual de `xargs` (`-0`, `-n`, `-r`) | https://man7.org/linux/man-pages/man1/xargs.1.html |
| Manuales de `du`, `wc` y `rm` (GNU coreutils) | https://man7.org/linux/man-pages/man1/du.1.html, https://man7.org/linux/man-pages/man1/wc.1.html y https://man7.org/linux/man-pages/man1/rm.1.html |
| Videos anteriores de la serie | [`../g26-terminal-buscar/`](../g26-terminal-buscar/) y [`../g37-fzf-buscador/`](../g37-fzf-buscador/) |

Datos verificados el 19 de diciembre de 2026 en las páginas de manual de GNU findutils y GNU coreutils. Ayemi no tiene
relación con GNU ni con la Free Software Foundation.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
