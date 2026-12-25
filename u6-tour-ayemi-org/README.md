# Tour por ayemi.org

Video de la ronda de estilos del Laboratorio: **así se ve Ayemi ahora**. Esta guía es el mapa del recorrido: cada
sección de la portada de [ayemi.org](https://ayemi.org/), con su ancla, qué tocar y qué pasa cuando lo tocas.

Revisada el **24 de diciembre de 2026** sobre la página en producción. Si algo cambió desde entonces, manda la página.

## El recorrido

| # | Sección | Ancla | Qué tocar | Qué pasa |
|---|---|---|---|---|
| 1 | Portada | [`ayemi.org/#inicio`](https://ayemi.org/#inicio) | Mueve el puntero sobre el circuito o haz clic en él | Un pulso de corriente viaja por las pistas. Arriba: «Tienes una idea. La convertimos en algo que funciona.» |
| 2 | Qué construimos | [`ayemi.org/#que-construimos`](https://ayemi.org/#que-construimos) | En la tarjeta de Hardware, los botones de placa (Chispa, Enlace, Impulso) y de vista (Perspectiva, Cara superior, Cara inferior) | Cambia la placa que ves. Son cuatro líneas: Plataformas, Automatización, Integraciones y Hardware, cada una con una demostración con datos de ejemplo. |
| 3 | Cómo trabajamos | [`ayemi.org/#como-trabajamos`](https://ayemi.org/#como-trabajamos) | Baja despacio | Cuatro paradas, siempre en el mismo orden: entender cómo trabajas hoy, diseñar con rango, construir a la vista y entregar con llaves. |
| 4 | Sin cajas negras | [`ayemi.org/#sin-cajas-negras`](https://ayemi.org/#sin-cajas-negras) | El botón «Ver los planos» | La página entra en modo planos: cada bloque muestra su registro, la norma que lo justifica y quién lo decidió. |
| 5 | Es tuyo | [`ayemi.org/#es-tuyo`](https://ayemi.org/#es-tuyo) | Nada: léelo | «Lo construimos. Es tuyo.» |

## Con qué está hecha

La página usa React, Vite, Tailwind CSS, React Router y react-i18next (lo dice su `package.json`). El estilo visual se
llama «Luz y materia»: aurora, cristal y el campo de circuitos de la portada.

## El modo captura

Cada sección se puede pedir sola, sin cabecera ni pie, al tamaño de una red social:

```text
https://ayemi.org/?captura=inicio&formato=9x16
```

Secciones: `inicio`, `que-construimos`, `como-trabajamos`, `sin-cajas-negras` y `es-tuyo`. Formatos: `4x5`, `9x16`,
`1x1` y `og`. Así sacamos material para redes directo de la página. Los comandos para fotografiarla con Chrome están en
[`comandos.md`](comandos.md).

## Archivos

- `README.md`: este mapa.
- `comandos.md`: abrir y fotografiar cada sección, un comando por renglón.

Video de la serie de estilos del Laboratorio Ayemi (pieza suelta).
