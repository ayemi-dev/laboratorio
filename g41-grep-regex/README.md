# grep y una expresión regular: todos los correos en una línea

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi y continuación de
[La terminal, nivel 7: encuentra cualquier cosa con find y grep](../g26-terminal-buscar/),
[La terminal, nivel 10: fzf](../g37-fzf-buscador/) y
[La terminal, nivel 12: find y xargs](../g39-find-xargs/). Allí se buscaban archivos; aquí `grep` busca **dentro** de
ellos con una expresión regular: saca todos los correos de un proyecto y los cuenta, en una sola línea.

## La idea: una expresión, cada coincidencia en su renglón, y contar

```bash
grep -rEo '\w+@\w+\.\w+' . | wc -l
```

Cuenta los correos de la carpeta donde estás y de todas las de adentro.

| Parte | Qué hace |
|---|---|
| `-r` | Busca en todas las carpetas de adentro |
| `-E` | Lee el patrón como expresión regular extendida |
| `-o` | Saca solo lo que coincide, cada coincidencia en su propio renglón |
| `\w+@\w+\.\w+` | La expresión: letras, arroba, letras, un punto de verdad y letras |
| `wc -l` | Cuenta los renglones: uno por correo |

Para verlos en color:

```bash
grep -rEo --color=auto '\w+@\w+\.\w+' .
```

Y las fechas, con la misma idea:

```bash
grep -rEo '[0-9]{4}-[0-9]{2}-[0-9]{2}' . | wc -l
```

En el proyecto de práctica:

| Paso | Resultado |
|---|---|
| Archivos que arma `practica.sh` | `5` |
| Correos, contando repetidos (`-o` y `wc -l`) | `15` |
| Correos distintos (`-h`, `sort -u` y `wc -l`) | `10` |
| Renglones con al menos un correo (`-c`, sumando los cinco archivos) | `12` |
| Fechas `AAAA-MM-DD` | `11` |
| En `pedidos.log`: `-c` contra `-o` | `4` renglones, `6` correos |

## Archivos

| Archivo | Para qué |
|---|---|
| [`practica.sh`](practica.sh) | Arma el caso del video: `mi-tienda/`, cinco archivos chicos con datos falsos (correos de dominios de ejemplo y fechas inventadas) |
| [`comandos.md`](comandos.md) | La expresión pieza por pieza, la de fechas, `-c` contra `-o`, las trampas y la práctica de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| GNU grep | https://www.gnu.org/software/grep/ |
| Manual de `grep` (`-E`, `-o`, `-c`, `-n`, `-r`, `--color`, `\w`) | https://man7.org/linux/man-pages/man1/grep.1.html |
| Sintaxis de las expresiones regulares (`.`, `+`, `{n}`, `[0-9]`) | https://man7.org/linux/man-pages/man7/regex.7.html |
| Manuales de `wc` y `sort` (GNU coreutils) | https://man7.org/linux/man-pages/man1/wc.1.html y https://man7.org/linux/man-pages/man1/sort.1.html |
| Dominios de ejemplo (IANA) | https://www.iana.org/help/example-domains |
| Videos anteriores de la serie | [`../g26-terminal-buscar/`](../g26-terminal-buscar/), [`../g37-fzf-buscador/`](../g37-fzf-buscador/) y [`../g39-find-xargs/`](../g39-find-xargs/) |

Datos verificados el 20 de diciembre de 2026 en la página de manual de GNU grep, en regex(7) de Linux man-pages y en
las de GNU coreutils. Ayemi no tiene relación con GNU ni con la Free Software Foundation.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
