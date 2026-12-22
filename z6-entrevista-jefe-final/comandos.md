# Comandos · Un proyecto con historia en Git

Para la pregunta 2 («Explícame Git en una frase») y la 3 («¿Por qué te contratamos sin experiencia?»): aquí creas un
proyecto con dos versiones, vuelves a la primera, regresas a la última y lo subes a GitHub para enseñarlo.

**Dónde:** en Windows, en **Git Bash**; en macOS o Linux, en la terminal. Copia **un comando por renglón**.
**Necesitas:** Git instalado (`git --version` debe responder con un número de versión).

## 1. Un proyecto con dos versiones

Crea la carpeta y empieza a guardar su historia:

```bash
mkdir mi-primer-proyecto
cd mi-primer-proyecto
git init
```

Primera versión:

```bash
echo "# Mi primer proyecto" > README.md
git add README.md
git commit -m "Primera versión del README"
```

Si Git te pide tu nombre y tu correo, configúralos una vez (cambia el texto entre comillas por el tuyo) y repite el
`git commit`:

```bash
git config --global user.name "Tu nombre"
git config --global user.email "tu-correo@ejemplo.com"
```

Segunda versión:

```bash
echo "Este proyecto guarda su historia con Git." >> README.md
git status
git add README.md
git commit -m "Segunda versión del README"
```

## 2. Mira la historia

```bash
git log --oneline
```

Verás dos renglones, uno por versión, cada uno con su identificador corto. Esa es «la historia de tu código».

## 3. Vuelve a la versión anterior y regresa

Ve a la versión de antes (`HEAD~1` es «una versión atrás»):

```bash
git switch --detach HEAD~1
cat README.md
```

El archivo tiene solo el título: es la primera versión. Regresa a la última:

```bash
git switch -
cat README.md
```

Ya tiene los dos renglones. Eso es lo que dice la respuesta del video: «volver a cualquier versión».

## 4. Súbelo a GitHub y fíjalo en tu perfil

1. En GitHub, crea un repositorio **vacío** llamado `mi-primer-proyecto` (sin README, sin licencia).
2. GitHub te muestra los comandos para subir un repositorio que ya existe en tu computadora: cópialos y pégalos en la
   terminal, dentro de `mi-primer-proyecto`.
3. En tu perfil, en la sección de repositorios fijados, elige tus mejores proyectos (hasta seis).

Ahora, cuando te pregunten «¿por qué te contratamos sin experiencia?», tienes algo que enseñar.

## Lo que hace cada comando

| Comando | Qué hace |
|---|---|
| `git init` | Crea un repositorio de Git vacío en la carpeta. |
| `git add README.md` | Prepara el archivo para la siguiente versión. |
| `git status` | Muestra qué cambió y qué está preparado. |
| `git commit -m "…"` | Guarda una versión con un mensaje que la describe. |
| `git log --oneline` | Muestra la historia, una versión por renglón. |
| `git switch --detach HEAD~1` | Te lleva a la versión anterior, solo para mirarla. |
| `git switch -` | Te regresa a donde estabas. |

Fuentes, en el manual oficial de Git (verificadas el 22 de diciembre de 2026):

- https://git-scm.com/docs/git-init: «Create an empty Git repository or reinitialize an existing one»
- https://git-scm.com/docs/git-add: «Add file contents to the index»
- https://git-scm.com/docs/git-status: «Show the working tree status»
- https://git-scm.com/docs/git-commit: «Record changes to the repository»
- https://git-scm.com/docs/git-log: «Show commit logs»; `--oneline`: «This is a shorthand for --pretty=oneline
  --abbrev-commit used together.»
- https://git-scm.com/docs/git-switch: «Switch branches»; `--detach`: «Switch to a commit for inspection and
  discardable experiments.»; «You may also specify - which is synonymous to @{-1}.»
- https://git-scm.com/docs/gitrevisions: «A suffix ~<n> to a revision parameter means the commit object that is the
  <n>th generation ancestor of the named commit object, following only the first parents.»
- Fijar repositorios en el perfil (hasta seis):
  https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/pinning-items-to-your-profile
