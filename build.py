#!/usr/bin/env python3
"""Genera index.html (en) y es/index.html. Edita el texto aquí y corre: python3 build.py"""
import pathlib

ROOT = pathlib.Path(__file__).parent
URL = "https://billytoledo.com/"
MAIL = "dbtoledoa@gmail.com"
LINKS = [  # nombre, enlace (None = sin enlace)
    ("The Jewelry Tray Factory", "https://thejewelrytrayfactory.com"),
    ("CLASSIC radio", "https://classicforever.pe"),
    ("Fast Pig", None),
    ("agent-conciliator", "https://github.com/w4xccino/agent-conciliator"),
    ("Docker infrastructure", None),
    ("Mini-PaaS", None),
]
T = {
    "en": dict(
        title="Billy Toledo | Developer", desc="Laravel and DevOps developer from Peru.",
        intro="Hi, I’m Billy Toledo, a developer from Peru with more than 6 years working on backends. I work mostly in Laravel and I run my own deployments.",
        work="Work", email="Email", other=("es/", "Español", "es"),
        names={},
        notes=["Backend and admin panel of an online store.", "Website and live player for a radio station.",
               "Admin panel for a meat distributor.", "Reads payment vouchers with AI. In progress.",
               "Client apps in containers, PHP 7.4 to 8.5.", "Creates isolated WordPress and Ghost instances."],
    ),
    "es": dict(
        title="Billy Toledo | Desarrollador", desc="Desarrollador Laravel y DevOps de Perú.",
        intro="Hola, soy Billy Toledo, desarrollador de Perú con más de 6 años trabajando en backend. Trabajo sobre todo con Laravel y me encargo de mis propios despliegues.",
        work="Proyectos", email="Correo", other=("../", "English", "en"),
        names={"CLASSIC radio": "Radio CLASSIC", "Docker infrastructure": "Infraestructura Docker"},
        notes=["Backend y panel de una tienda en línea.", "Web y player en vivo de una radio.",
               "Panel administrativo para una comercializadora de carnes.", "Lee vouchers de pago con IA. En construcción.",
               "Apps de clientes en contenedores, de PHP 7.4 a 8.5.", "Crea instancias aisladas de WordPress y Ghost."],
    ),
}


def page(lang):
    t = T[lang]
    a = "" if lang == "en" else "../"
    url = URL + ("" if lang == "en" else "es/")
    href, label, hl = t["other"]
    items = []
    for (name, link), note in zip(LINKS, t["notes"]):
        name = t["names"].get(name, name)
        title = f'<a href="{link}">{name}</a>' if link else name
        items.append(f"<li><h2>{title}</h2><p>{note}</p></li>")
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{URL}">
<link rel="alternate" hreflang="es" href="{URL}es/">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}assets/og.png">
<link rel="icon" href="{a}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300&display=swap">
<link rel="stylesheet" href="{a}style.css">
</head>
<body>
<header><p>Billy Toledo</p><nav><a href="https://github.com/w4xccino">GitHub</a><a href="mailto:{MAIL}">{t['email']}</a><a href="{href}" hreflang="{hl}" lang="{hl}">{label}</a></nav></header>
<main>
<h1>{t['intro']}</h1>
<ul aria-label="{t['work']}">{''.join(items)}</ul>
</main>
</body>
</html>
"""


(ROOT / "es").mkdir(exist_ok=True)
(ROOT / "index.html").write_text(page("en"))
(ROOT / "es/index.html").write_text(page("es"))
