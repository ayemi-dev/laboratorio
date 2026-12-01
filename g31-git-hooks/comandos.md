# Un gancho que frena tus claves antes del commit · los comandos del video

| Comando | Qué hace |
|---|---|
| `bash practica.sh` | Arma `practica-hook/`: un commit («Primera versión») y un `.env` con una clave FALSA, sin guardar |
| `cd practica-hook` | Entra al repositorio de práctica |
| `cat ../pre-commit` | Muestra el gancho: tres renglones, el último corre gitleaks |
| `cp ../pre-commit .git/hooks/` | Copia el gancho a la carpeta de ganchos del repositorio |
| `chmod +x .git/hooks/pre-commit` | Le da permiso de ejecución |
| `git add .` | Prepara todo lo nuevo para el commit, también `.env` |
| `git commit -m "agrega .env"` | Git corre el gancho primero: gitleaks encuentra la clave y el commit se cancela |
| `git log --oneline` | Muestra un solo commit, «Primera versión»: la clave no entró |

## El gancho, renglón por renglón

```sh
#!/bin/sh
# frena el commit si hay una clave
gitleaks git --pre-commit --staged -v
```

- `#!/bin/sh`: con qué se corre el script.
- `gitleaks git --pre-commit --staged`: revisa **solo lo que preparaste** con `git add`, lo que está a punto de entrar
  al commit. Es el mismo comando que usa el gancho oficial de gitleaks.
- `-v`: muestra cada hallazgo (archivo, renglón y regla).
- Si gitleaks encuentra una clave, termina con el código **1**. Git ve que el gancho terminó con error y **no crea el
  commit**. Si no encuentra nada, termina con **0** y el commit sigue normal.

**Con claves reales, agrega `--redact`** para que gitleaks no imprima la clave en tu terminal:

```sh
gitleaks git --pre-commit --redact --staged -v
```

(En el video no se usa porque la clave es FALSA y así se ve qué encontró.)

## Lo que debe salir

- `bash practica.sh`: `Listo: practica-hook con una clave FALSA en .env`.
- `cp` y `chmod`: nada.
- `git add .`: nada.
- `git commit -m "agrega .env"`: el dibujo de gitleaks, el hallazgo (`RuleID: aws-access-token`, `File: .env`,
  `Line: 2`) y al final `leaks found: 1`. Git no imprime nada más: no hay commit nuevo.
- `git log --oneline`: un solo renglón, `… Primera versión`.

## Avisos

- **Solo en tu copia:** los ganchos viven en `.git/hooks/`, que no se sube con `git push` ni se copia al clonar. Cada
  persona del equipo tiene que instalarlo en su copia.
- **Se puede saltar:** `git commit --no-verify` (o `-n`) no corre el gancho. Es una red de seguridad, no un candado.
  Por eso sigue usando `.gitignore` para tu `.env` (el [video anterior](../g23-gitignore-secretos/)).
- **El permiso de ejecución:** Git ignora un gancho que no tiene permiso de ejecución; en Mac y Linux, sin
  `chmod +x` el gancho no corre. En Git Bash no estorba: córrelo igual.
- **Si ya tenías un `pre-commit`:** `cp` lo reemplaza. Mira antes si existe con `ls .git/hooks/`.
- **gitleaks tiene que estar instalado** y a la mano de Git (en el `PATH`). Si no lo está, el gancho termina con error
  porque no encuentra el comando, y el commit también se cancela.
- La clave del repositorio de práctica es FALSA: tiene la forma de una llave de acceso de AWS para que gitleaks la
  reconozca, pero dice EJEMPLO y FALSA y no da acceso a nada. En `practica.sh` la línea que la crea termina en
  `# gitleaks:allow` para que el propio gancho de este repositorio no la bloquee.

## Practica en cinco minutos (sin GitHub)

En Git Bash, la Terminal de Mac o Linux, en una carpeta de práctica. Descarga [`practica.sh`](practica.sh) y
[`pre-commit`](pre-commit) en esa carpeta y arma el repositorio:

```bash
bash practica.sh
cd practica-hook
```

Instala el gancho:

```bash
cat ../pre-commit
cp ../pre-commit .git/hooks/
chmod +x .git/hooks/pre-commit
```

Intenta guardar la clave y comprueba que no entró:

```bash
git add .
git commit -m "agrega .env"
git log --oneline
```

Para ponerlo en tu propio proyecto, copia `pre-commit` a `.git/hooks/` de ese repositorio y dale `chmod +x`.

Fuentes: documentación oficial de Git (`githooks`, https://git-scm.com/docs/githooks, versión 2.54.0; y `git-commit`,
https://git-scm.com/docs/git-commit, versión 2.55.0), el libro Pro Git («Git Hooks»,
https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks) y el repositorio oficial de gitleaks
(https://github.com/gitleaks/gitleaks, versión 8.30.1), consultados el 1 de diciembre de 2026.
