# POV: hiciste git push --force a main un viernes

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi. Si ya viste
[Git: recupera una rama que borraste](../g29-git-reflog/), esto es lo mismo con un servidor de por medio: borraste
commits, los subiste a la fuerza a `main`… y los recuperas con `git reflog`.

## La idea: el servidor los perdió, tu repositorio no

`git push --force` reemplaza lo que hay en el servidor aunque se pierdan commits. Pero tu repositorio local anotó en el
**reflog** cada lugar por el que pasó HEAD, así que el commit «perdido» sigue a tu alcance.

| Paso | Comando | Qué hace |
|---|---|---|
| El accidente (1) | `git reset --hard HEAD~2` | Regresa tu `main` dos commits atrás: «Login» y «Carrito listo» salen de la rama |
| El accidente (2) | `git push --force origin main` | Sube eso a la fuerza: el servidor también los pierde |
| Comprobar el daño | `git log --oneline origin/main` | En el servidor solo queda «Inicio» |
| Buscar el commit | `git reflog` | Cada lugar por el que pasó HEAD; `HEAD@{1}` es «Carrito listo» |
| Regresar | `git reset --hard HEAD@{1}` | Tu `main` vuelve a «Carrito listo» |
| Subirlo otra vez | `git push origin main` | Sin forzar: es un avance de «Inicio» a «Carrito listo» |
| La próxima vez | `git push --force-with-lease origin main` | Fuerza solo si el servidor sigue donde lo viste; si alguien subió algo después, se niega |

Todo se hace en una **práctica sin internet ni cuentas**: [`practica.sh`](practica.sh) crea un «servidor» de práctica
(`servidor.git`, un repositorio en tu disco) y tu repositorio (`mi-repo`) con tres commits ya subidos.
[`companero.sh`](companero.sh) simula a alguien del equipo que sube «Pagos» para ver cómo se niega
`--force-with-lease`. Las fechas son fijas: los hashes te salen iguales que en el video.

> **Aviso:** el reflog es de **tu** repositorio. Si los commits perdidos eran de otra persona y nunca estuvieron en tu
> computadora, tu reflog no los tiene: los tiene el reflog de quien los hizo.

## Archivos

| Archivo | Para qué |
|---|---|
| [`practica.sh`](practica.sh) | Arma `practica-viernes/` con `servidor.git` y `mi-repo` (tres commits subidos) |
| [`companero.sh`](companero.sh) | Simula a alguien del equipo que sube «Pagos» al servidor de práctica |
| [`comandos.md`](comandos.md) | Cada comando del video, cómo leer la salida, los avisos y la práctica de cinco minutos |

## Programas y sitios

| Recurso | Enlace |
|---|---|
| `git push` (`--force` y `--force-with-lease`) | https://git-scm.com/docs/git-push |
| `git reflog` | https://git-scm.com/docs/git-reflog |
| `git reset` | https://git-scm.com/docs/git-reset |
| Pro Git: «Maintenance and Data Recovery» | https://git-scm.com/book/en/v2/Git-Internals-Maintenance-and-Data-Recovery |
| Video anterior de esta parte | [`../g29-git-reflog/`](../g29-git-reflog/) |

Datos verificados el 20 de diciembre de 2026 en la documentación oficial de Git (git-scm.com: `git-push` 2.55.0,
`git-reflog` 2.51.1 y `git-reset` 2.54.0) y en el libro Pro Git. Ayemi no tiene relación con Git ni con GitHub.

---
Guía: CC BY-SA 4.0 · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
