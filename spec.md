# Spec: billytoledo.com (ronda 3)

Referencia: https://blood-lang.org/. Reemplaza la dirección editorial con serifa de la ronda 2.

## Decisiones

- Fondo negro `#0a0a0a`, texto hueso `#e3e1dd`, gris `#8a8a8a`, carmesí `#dc1f3a`.
- IBM Plex Mono para el texto, Anton para el logotipo. Títulos de sección en mayúsculas.
- Sellos resaltados (palabras clave en negro sobre caja roja con borde de tinta) y grano de papel. Solo CSS y SVG.
- Sin sonido, animación de tinta, canvas, pestañas ni botón de copiar.
- Inglés en `/`, español en `/es/`. Sin JavaScript y sin imágenes.
- El visitante contacta (dbtoledoa@gmail.com) y ve proyectos. Sin blog, LinkedIn ni teléfono.
- El texto se sigue editando en `build.py`.

## La página

Una columna de hasta 1220px. En cada sección, título a la izquierda y contenido a la derecha; en móvil, apilados.

1. **Hero:** marca `>_` y BILLY TOLEDO en rojo (~48px), párrafo de presentación con 2 a 4 sellos, correo en una caja gris (`mailto:`). Enlaces a GitHub y al otro idioma arriba a la derecha.
2. **Proyectos:** tabla compacta: nombre, qué hace, tecnología, enlace.
3. **Experiencia:** una fila por puesto: periodo, empresa, rol, una línea.
4. **Stack:** lista por grupos.
5. **Contacto:** correo y GitHub.

## Proyectos

| Proyecto | Tecnología | Enlace |
|---|---|---|
| The Jewelry Tray Factory (backend y panel) | Laravel 12, Filament | thejewelrytrayfactory.com |
| Radio CLASSIC | Vue 3 | classicforever.pe |
| Fast Pig (panel) | Laravel, PostgreSQL | sin enlace |
| agent-conciliator (en construcción) | Laravel, Vue, Laravel AI | github.com/w4xccino/agent-conciliator |
| Infraestructura Docker | Docker, nginx-proxy, Komodo | sin enlace |
| Mini-PaaS | Docker (por confirmar) | sin enlace (repo no público) |

## Experiencia

Fuente: `~/career-ops/cv.md`. Si cambia el CV, actualizar aquí y en `build.py`.

| Periodo | Empresa | Rol | Qué hice |
|---|---|---|---|
| mar 2025 – dic 2026 | The Jewelry Tray Factory (Miami, remoto) | Backend Developer | Migré el backend de Laravel 8 a 12 y construí el panel y las APIs. |
| jul 2024 – actualidad | Nexus (remoto) | DevOps / Cloud Engineer, consultor | Servidores, contenedores, despliegue continuo y monitoreo. |
| ene 2023 – actualidad | APSELOM (Arequipa) | Software Developer | ERPs, CRMs y webs en Laravel, con integraciones SAP y de pagos. |
| ago – dic 2022 | YUPANNA (Arequipa) | Software Developer | Guías de remisión electrónicas integradas con SUNAT. |
| mar 2020 – jul 2022 | Freelance (Cusco) | NodeJS Developer | Web y streaming en vivo para una radio. |

En `/` van los mismos datos en inglés. No se publican teléfono ni LinkedIn, aunque están en el CV.

## Stack

- **Backend:** PHP, Laravel, Node.js, Python
- **Frontend:** JavaScript, Vue, HTML, CSS
- **Datos:** MySQL, MariaDB, PostgreSQL
- **DevOps:** Docker, Nginx, GitHub Actions, Bitbucket Pipelines, Komodo
- **Cloud:** GCP, AWS, Azure, Hetzner, DigitalOcean
- **IA:** Claude Code, Codex, servidores MCP

## Pendiente

- [ ] Confirmar la tecnología de Mini-PaaS.

## Criterios de aceptación

| # | Criterio |
|---|---|
| 1 | El hero se ve entero en la primera pantalla a 1440, 768 y 390 px |
| 2 | Sin scroll horizontal a 390 px (la tabla se apila) |
| 3 | Sin JavaScript, imágenes, video ni librerías |
| 4 | Contraste AA (`#dc1f3a` da 4.1:1 sobre negro: el texto rojo pequeño y los sellos usan un carmesí algo más claro), foco visible |
| 5 | Título, descripción, favicon y `og.png` en el estilo nuevo, sin emojis |
