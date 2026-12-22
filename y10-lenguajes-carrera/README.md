# ¿Quién gana? Lenguajes 2019 a 2025, en carrera

Pieza suelta del Laboratorio Ayemi. En el video, los lenguajes más usados según la Encuesta de Desarrolladores de Stack
Overflow corren como en una carrera, año por año. Aquí está la tabla completa con la fuente y la fecha de cada año, para
que no dependas de nuestra palabra, y un programa para correr la carrera en tu terminal.

## El top 8 de cada año

Porcentaje de quienes respondieron la pregunta de lenguajes y dijeron haber trabajado con ese lenguaje en el último
año (grupo «All Respondents»). Las cifras van **tal como las publica cada página**: por eso unos años tienen un decimal,
otros dos y 2024 y 2025 algunos enteros.

| Puesto | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| 1 | JavaScript 67.8 | JavaScript 67.7 | JavaScript 64.96 | JavaScript 65.36 | JavaScript 63.61 | JavaScript 62.3 | JavaScript 66 |
| 2 | HTML/CSS 63.5 | HTML/CSS 63.1 | HTML/CSS 56.07 | HTML/CSS 55.08 | HTML/CSS 52.97 | HTML/CSS 52.9 | HTML/CSS 61.9 |
| 3 | SQL 54.4 | SQL 54.7 | Python 48.24 | SQL 49.43 | Python 49.28 | Python 51 | SQL 58.6 |
| 4 | Python 41.7 | Python 44.1 | SQL 47.08 | Python 48.07 | SQL 48.66 | SQL 51 | Python 57.9 |
| 5 | Java 41.1 | Java 40.2 | Java 35.35 | TypeScript 34.83 | TypeScript 38.87 | TypeScript 38.5 | Bash/Shell 48.7 |
| 6 | Bash/Shell/PowerShell 36.6 | Bash/Shell/PowerShell 33.1 | Node.js 33.91 | Java 33.27 | Bash/Shell 32.37 | Bash/Shell 33.9 | TypeScript 43.6 |
| 7 | C# 31.0 | C# 31.4 | TypeScript 30.19 | Bash/Shell 29.07 | Java 30.55 | Java 30.3 | Java 29.4 |
| 8 | PHP 26.4 | PHP 26.2 | C# 27.86 | C# 27.98 | C# 27.62 | C# 27.1 | C# 27.8 |

### Lo que no se puede comparar tal cual

- **Bash/Shell:** en 2019 y 2020 la opción era «Bash/Shell/PowerShell» (las dos juntas). Desde 2021, PowerShell va
  aparte. La caída de 2020 a 2021 no quiere decir que menos gente use la terminal: cambió la pregunta. En 2023 la opción
  se llamó «Bash/Shell (all shells)».
- **Node.js:** solo en 2021 aparece en la lista de lenguajes (sexto, 33.91 %). En los demás años de esta tabla no está
  en esa lista, así que no tiene barra en esos años. No inventamos su valor.
- **TypeScript:** en 2019 (décimo, 21.2 %) y 2020 (noveno, 25.4 %) estaba fuera del top 8; entra en 2021.
- **2024:** la página muestra Python y SQL con **51 %** cada uno: empate en la cifra publicada (Python aparece primero
  en la lista).
- **Cada año responde gente distinta**, y cuánta cambia mucho (de 31,771 a 87,585 respuestas a esta pregunta). Es una
  encuesta a quienes quisieron responder, no un censo: sirve para ver tendencias de la comunidad de Stack Overflow, no
  para decir cuánta gente usa cada lenguaje en el mundo.
- En el video, las barras se deslizan de un año al siguiente para que la carrera se vea: **ese movimiento es solo
  animación**. Los números que se leen en pantalla son siempre los publicados.

## Las fuentes de cada año

| Año | Resultados | Publicados | Respuestas a la pregunta de lenguajes |
|---|---|---|---|
| 2019 | https://survey.stackoverflow.co/2019/ | 9 de abril de 2019 ([anuncio](https://stackoverflow.blog/2019/04/09/the-2019-stack-overflow-developer-survey-results-are-in/)) | 87,354 |
| 2020 | https://survey.stackoverflow.co/2020/ | 27 de mayo de 2020 ([anuncio](https://stackoverflow.blog/2020/05/27/2020-stack-overflow-developer-survey-results/)) | 57,378 |
| 2021 | https://survey.stackoverflow.co/2021/ | 2 de agosto de 2021 ([anuncio](https://stackoverflow.blog/2021/08/02/2021-stack-overflow-developer-survey-results/)) | 83,052 |
| 2022 | https://survey.stackoverflow.co/2022/ | 22 de junio de 2022 ([anuncio](https://stackoverflow.blog/2022/06/22/asked-and-answered-the-results-for-the-2022-developer-survey-are-here/)) | 71,547 |
| 2023 | https://survey.stackoverflow.co/2023/ | 13 de junio de 2023 ([anuncio](https://stackoverflow.blog/2023/06/13/developer-survey-results-are-in/)) | 87,585 |
| 2024 | https://survey.stackoverflow.co/2024/technology | 24 de julio de 2024 ([comunicado](https://stackoverflow.co/company/press/archive/stack-overflow-2024-developer-survey-gap-between-ai-use-trust/)) | 60,171 |
| 2025 | https://survey.stackoverflow.co/2025/technology | 29 de julio de 2025 ([comunicado](https://stackoverflow.co/company/press/archive/stack-overflow-2025-developer-survey/)) | 31,771 |

## La respuesta: ¿quién ganó en 2026?

El video cierra preguntando quién ganó en 2026. **Spoiler:** la página de resultados de 2026
(https://survey.stackoverflow.co/2026/technology) dice que JavaScript es el lenguaje más usado **por duodécimo año
seguido**, con **62.0 %**. Le siguen SQL (58.4 %), HTML/CSS (58.2 %), Python (58.0 %), Bash/Shell (51.3 %), TypeScript
(43.8 %), Java (27.6 %) y C# (27.1 %). Ojo: SQL, HTML/CSS y Python quedaron a menos de medio punto entre sí. Esa página
cuenta 8,742 personas que usaron JavaScript; la base de la pregunta no es la misma que la de los años anteriores, así
que tómalo como la foto de 2026, no como una barra más de la tabla de arriba.

## Corre la carrera en tu terminal

En [`comandos.md`](comandos.md) está cómo correr [`carrera.py`](carrera.py): dibuja con texto el top 8 de cada año,
uno tras otro. Solo necesita Python 3, sin instalar nada más, o una celda de Google Colab.

## Archivos

| Archivo | Para qué |
|---|---|
| [`carrera.py`](carrera.py) | La carrera de 2019 a 2025 en la terminal, con las cifras publicadas |
| [`comandos.md`](comandos.md) | Cómo correrla, qué debe mostrar y una práctica de cinco minutos |

Datos verificados el 21 de diciembre de 2026 en las páginas de resultados de la Encuesta de Desarrolladores de Stack
Overflow de 2019 a 2026, en el blog y en los comunicados de prensa de Stack Overflow. Ayemi no tiene relación con Stack
Overflow ni con quienes crean estos lenguajes.

---
Guía: CC BY-SA 4.0 · ¿Necesitas tu página o tu sistema a la medida? Lo construimos: https://ayemi.org/enlaces
