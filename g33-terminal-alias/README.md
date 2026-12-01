# La terminal, nivel 8: tus propios comandos con alias y funciones

Video de la serie **Herramientas de desarrollador** del Laboratorio Ayemi y octava parte de la terminal, después de [la terminal sin miedo](../g4-terminal-sin-miedo/), [tuberías, redirecciones y tu primer script](../g9-terminal-scripts/), [alias, historial y atajos](../g12-terminal-atajos/), [tuberías, grep y redirecciones](../g16-terminal-tuberias/), [variables de entorno y el PATH](../g18-terminal-variables/), [procesos, ps, kill y segundo plano](../g25-terminal-procesos/) y [encuentra cualquier cosa con find y grep](../g26-terminal-buscar/). Aquí, tres comandos de la terminal sin miedo (`mkdir`, `cd` y `cd ..`) se vuelven dos palabras tuyas. Se corre en **Git Bash** (Windows); en Linux funciona igual y en Mac va en `~/.zshrc`.

- Un **alias** es un nombre corto para un comando **fijo**: `sube` es `cd ..`.
- Un alias **no recibe datos en medio** del comando. Para eso está una **función**: `$1` es la primera palabra que escribes después de su nombre. `nueva proyecto` crea la carpeta `proyecto` y entra.
- Los dos van **al final** de tu `~/.bashrc`, y cada terminal nueva los tiene.

## El archivo de atajos

[`atajos.sh`](atajos.sh) (6 renglones): el alias `sube` y la función `nueva`. Empieza con un renglón vacío a propósito, para que no se pegue al último renglón de tu `.bashrc`.

## Los comandos del video

| Comando | Qué hace |
|---|---|
| `cat atajos.sh` | Muestra el alias y la función |
| `cat atajos.sh >> ~/.bashrc` | Los agrega **al final** de tu `.bashrc` (dos signos `>`) |
| `source ~/.bashrc` | Los carga en la terminal que ya tienes abierta |
| `nueva proyecto` | Crea la carpeta `proyecto` y entra |
| `pwd` | Confirma en qué carpeta estás |
| `sube` | Regresa a la carpeta de arriba |

La guía completa, paso por paso y con lo que debe salir, está en [`comandos.md`](comandos.md).

## Programas y sitios

| Recurso | Enlace |
|---|---|
| Página man de Bash (alias, funciones, redirecciones, `source`, `type`) | https://man7.org/linux/man-pages/man1/bash.1.html |
| Página man de mkdir | https://man7.org/linux/man-pages/man1/mkdir.1.html |
| Git for Windows (Git Bash) | https://gitforwindows.org/ |
| El `.bash_profile` que crea Git for Windows | https://github.com/git-for-windows/build-extra/blob/main/git-extra/bash_profile.sh |
| zsh: archivos de inicio | https://zsh.sourceforge.io/Doc/Release/Files.html |
| zsh: funciones | https://zsh.sourceforge.io/Doc/Release/Functions.html |
| zsh en Mac | https://support.apple.com/en-us/102360 |
| Video de origen: la terminal sin miedo | [`g4-terminal-sin-miedo/`](../g4-terminal-sin-miedo/) |

Datos verificados el 1 de diciembre de 2026. Ayemi no tiene relación con GNU, Git for Windows, Apple ni el proyecto zsh.

---
Guía: CC BY-SA 4.0 · Código: MIT · ¿Necesitas algo más específico? Lo construimos: https://ayemi.org/enlaces
