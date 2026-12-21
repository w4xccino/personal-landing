# Spec: billytoledo.com (ronda 2)

Referencia: https://getcoleman.com/. Una pantalla, un párrafo con enlaces y un control que cambia el texto.
La versión que hay en el repo es un borrador de la ronda 1 y no se publica.

## Decisiones

- Sobrio editorial, muy minimalista. Sin aliens, TV, chistes ni foto de Arequipa.
- Colores: blanco cálido y texto casi negro, sin color de acento.
- Inglés en `/`, español en `/es/`.
- El visitante contacta (dbtoledoa@gmail.com) y ve proyectos. Sin blog, LinkedIn ni teléfono.

## La página

Se rechazó antes el borrador "nombre gigante" por poco elegante.

Se mantiene: minimalista, sin capturas ni imágenes, lista de proyectos, EN y ES.

Dirección: editorial con serifa, fondo blanco cálido. Fuera el nombre gigante, las mayúsculas anchas y la franja final.
Elegido el boceto B (revista), ya aplicado: Newsreader, declaración grande y proyectos en tres columnas.

## Proyectos

| Proyecto | Enlace |
|---|---|
| The Jewelry Tray Factory (backend y panel) | thejewelrytrayfactory.com |
| Radio CLASSIC | classicforever.pe |
| Fast Pig (panel) | sin enlace |
| agent-conciliator (en construcción) | github.com/w4xccino/agent-conciliator |
| Infraestructura Docker | sin enlace |
| Mini-PaaS | sin enlace (repo no público) |

## Criterios de aceptación

| # | Criterio |
|---|---|
| 1 | El párrafo se ve entero en la primera pantalla a 1440, 768 y 390 px |
| 2 | Sin JavaScript |
| 4 | Contraste AA, foco visible, `prefers-reduced-motion` respetado |
| 5 | Título, descripción, favicon y Open Graph sin emojis |
| 6 | Sin imágenes, video ni librerías en la página |
| 7 | `lint.mjs` sin FAIL |

`inspect.mjs` falla por falta de imágenes, párrafo inicial largo y fondo cálido; los tres son decisiones tomadas y se aceptan.
