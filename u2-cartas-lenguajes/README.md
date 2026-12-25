# Abre tu sobre de lenguajes

Pieza suelta del Laboratorio Ayemi. En el video se abre un sobre de cartas con brillo holográfico: cada carta es un
lenguaje de programación (JavaScript, Python, C, Go y Rust) con su rareza y tres estadísticas reales, y al final dos
cartas chocan en un duelo. Aquí están las cinco cartas con la fuente de cada número, para que no dependas de nuestra
palabra, y un programa para abrir tu propio sobre en la terminal.

**Spoiler:** el duelo termina 1 a 1. JavaScript es el más usado; Rust, el más admirado. El más usado no es el más
admirado.

## De dónde salen los números

Todos vienen de la **Encuesta de Desarrolladores de Stack Overflow 2026**, cuyos resultados se publicaron el **6 de
octubre de 2026** (https://survey.stackoverflow.co/2026/technology). Se levantó del 23 de junio al 5 de agosto de 2026
con 30,903 respuestas válidas de 169 países; la pregunta de lenguajes la respondieron 14,099 personas («All
Respondents»).

| Estadística | Qué mide |
|---|---|
| **USO** | Porcentaje que dijo haber programado a fondo con ese lenguaje durante el último año |
| **ADMIRADO** | De quienes lo usaron, porcentaje que quiere seguir usándolo el próximo año |
| **DESEADO** | Porcentaje que quiere usarlo el próximo año |

Es una encuesta a quienes quisieron responder, no un censo: mide a esa comunidad, no a todo el mundo que programa.

## Las cinco cartas

| Carta | Rareza | USO | ADMIRADO | DESEADO |
|---|---|---|---|---|
| JavaScript | COMÚN | 62.0 % | 42.0 % | 27.8 % |
| Python | COMÚN | 58.0 % | 50.6 % | 33.4 % |
| C | RARA | 21.8 % | 45.9 % | 14.2 % |
| Go | ÉPICA | 16.5 % | 49.5 % | 17.7 % |
| Rust | LEGENDARIA | 18.0 % | 67.4 % | 26.3 % |

Cifras tal como las muestra la página de resultados (consultada el 24 de diciembre de 2026):
https://survey.stackoverflow.co/2026/technology/data/languages (USO) y
https://survey.stackoverflow.co/2026/technology/data/da-language (ADMIRADO y DESEADO).

### La rareza es del juego

No es una medida oficial: la inventamos para el juego y sale del USO.

- **COMÚN:** 50 % o más de uso (te sale en casi todos los sobres).
- **RARA:** de 20 a 49.9 %.
- **ÉPICA:** menos de 20 %.
- **LEGENDARIA:** la carta más admirada del sobre. Es Rust, con 67.4 %: dos de cada tres personas que lo usaron quieren
  seguir con él.

## El duelo

| Ronda | Estadística | JavaScript | Rust | Gana |
|---|---|---|---|---|
| 1 | USO | **62.0 %** | 18.0 % | JavaScript |
| 2 | ADMIRADO | 42.0 % | **67.4 %** | Rust |

JavaScript encabeza la lista de los más usados por duodécimo año seguido, según la propia encuesta. Rust tiene menos
gente, pero quien lo prueba se queda. Ninguno es «mejor»: depende de qué quieras construir.

## Abre tu propio sobre

`sobre.py` es un programa de Python (sin instalar nada más) que abre un sobre y te da una carta al azar, con sus tres
estadísticas. Los pasos están en [`comandos.md`](comandos.md).

## ¿Qué carta te salió a ti?

Cuéntanos en los comentarios del video qué carta te salió y con cuál lenguaje empezaste.

---

Ayemi no tiene relación con Stack Overflow ni con los proyectos de estos lenguajes. Los nombres de los lenguajes se usan
solo para identificarlos; las cartas, sus ilustraciones y el juego son diseño original de Ayemi.
