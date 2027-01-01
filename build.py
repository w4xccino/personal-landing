#!/usr/bin/env python3
"""Genera index.html (en) y es/index.html. Edita el texto aquí y corre: python3 build.py"""
import pathlib

ROOT = pathlib.Path(__file__).parent
URL = "https://billytoledo.com/"
MAIL = "dbtoledoa@gmail.com"
GITHUB = "https://github.com/w4xccino"
PROJECTS = [  # nombre, tecnología, enlace (None = sin enlace)
    ("The Jewelry Tray Factory", "Laravel 12, Filament", "https://thejewelrytrayfactory.com"),
    ("CLASSIC radio", "Vue 3", "https://classicforever.pe"),
    ("Fast Pig", "Laravel, PostgreSQL", None),
    ("agent-conciliator", "Laravel, Vue, Laravel AI", "https://github.com/w4xccino/agent-conciliator"),
    ("Docker infrastructure", "Docker, nginx-proxy, Komodo", None),
    ("Mini-PaaS", "Docker", None),
]
STACK = [  # grupo en, grupo es, lista
    ("Backend", "Backend", "PHP, Laravel, Node.js, Python"),
    ("Frontend", "Frontend", "JavaScript, Vue, HTML, CSS"),
    ("Data", "Datos", "MySQL, MariaDB, PostgreSQL"),
    ("DevOps", "DevOps", "Docker, Nginx, GitHub Actions, Bitbucket Pipelines, Komodo"),
    ("Cloud", "Cloud", "GCP, AWS, Azure, Hetzner, DigitalOcean"),
    ("AI", "IA", "Claude Code, Codex, MCP"),
]
T = {  # [[texto]] = sello rojo
    "en": dict(
        title="Billy Toledo | Developer", desc="Laravel and DevOps developer from Peru.",
        intro="Hi, I’m Billy, a [[backend]] developer from Peru. I work mostly in [[Laravel]] and I run my own [[deployments]].",
        projects="Projects", experience="Experience", contact="Contact", other=("es/", "Español", "es"),
        cols_p=("Project", "What it does", "Built with"), cols_e=("When", "Where", "Role", "What I did"),
        names={},
        notes=["Backend and admin panel of an online store.", "Website and live player for a radio station.",
               "Admin panel for a meat distributor.", "Reads payment vouchers with AI. In progress.",
               "Client apps in containers, PHP 7.4 to 8.5.", "Creates isolated WordPress and Ghost instances."],
        jobs=[
            ("Mar 2025 – Dec 2026", "The Jewelry Tray Factory (Miami, remote)", "Backend Developer", "Upgraded the backend from Laravel 8 to 12 and built the admin panel and APIs."),
            ("Jul 2024 – now", "Nexus (remote)", "DevOps / Cloud Engineer, consultant", "Servers, containers, continuous deployment and monitoring."),
            ("Jan 2023 – now", "APSELOM (Arequipa)", "Software Developer", "ERPs, CRMs and web apps in Laravel, with SAP and payment integrations."),
            ("Aug – Dec 2022", "YUPANNA (Arequipa)", "Software Developer", "Electronic delivery notes integrated with SUNAT, Peru’s tax agency."),
            ("Mar 2020 – Jul 2022", "Freelance (Cusco)", "NodeJS Developer", "Website and live streaming for a radio station."),
        ],
    ),
    "es": dict(
        title="Billy Toledo | Desarrollador", desc="Desarrollador Laravel y DevOps de Perú.",
        intro="Hola, soy Billy, desarrollador [[backend]] de Perú. Trabajo sobre todo con [[Laravel]] y me encargo de mis propios [[despliegues]].",
        projects="Proyectos", experience="Experiencia", contact="Contacto", other=("../", "English", "en"),
        cols_p=("Proyecto", "Qué hace", "Tecnología"), cols_e=("Periodo", "Empresa", "Rol", "Qué hice"),
        names={"CLASSIC radio": "Radio CLASSIC", "Docker infrastructure": "Infraestructura Docker"},
        notes=["Backend y panel de una tienda en línea.", "Web y player en vivo de una radio.",
               "Panel administrativo para una comercializadora de carnes.", "Lee vouchers de pago con IA. En construcción.",
               "Apps de clientes en contenedores, de PHP 7.4 a 8.5.", "Crea instancias aisladas de WordPress y Ghost."],
        jobs=[
            ("mar 2025 – dic 2026", "The Jewelry Tray Factory (Miami, remoto)", "Backend Developer", "Migré el backend de Laravel 8 a 12 y construí el panel y las APIs."),
            ("jul 2024 – hoy", "Nexus (remoto)", "DevOps / Cloud Engineer, consultor", "Servidores, contenedores, despliegue continuo y monitoreo."),
            ("ene 2023 – hoy", "APSELOM (Arequipa)", "Software Developer", "ERPs, CRMs y webs en Laravel, con integraciones SAP y de pagos."),
            ("ago – dic 2022", "YUPANNA (Arequipa)", "Software Developer", "Guías de remisión electrónicas integradas con SUNAT."),
            ("mar 2020 – jul 2022", "Freelance (Cusco)", "NodeJS Developer", "Web y streaming en vivo para una radio."),
        ],
    ),
}


def table(cls, head, rows):
    ths = "".join(f'<th scope="col">{h}</th>' for h in head)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table>'


def section(title, body):
    return f"<section><h2>{title}</h2><div>{body}</div></section>"


def page(lang):
    t = T[lang]
    a = "" if lang == "en" else "../"
    url = URL + ("" if lang == "en" else "es/")
    href, label, hl = t["other"]
    intro = t["intro"].replace("[[", "<mark>").replace("]]", "</mark>")
    projects = []
    for (name, tech, link), note in zip(PROJECTS, t["notes"]):
        name = t["names"].get(name, name)
        projects.append((f'<a href="{link}">{name}</a>' if link else name, note, tech))
    stack = "".join(f"<dt>{en if lang == 'en' else es}</dt><dd>{items}</dd>" for en, es, items in STACK)
    mail = f'<a class="mail" href="mailto:{MAIL}">{MAIL}</a>'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta name="theme-color" content="#0a0a0a">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{URL}">
<link rel="alternate" hreflang="es" href="{URL}es/">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{URL}assets/og.png">
<link rel="icon" href="{a}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=IBM+Plex+Mono:wght@400;500;700&display=swap">
<link rel="stylesheet" href="{a}style.css">
</head>
<body>
<svg width="0" height="0" aria-hidden="true"><filter id="ink" x="-5%" y="-20%" width="110%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".09 .16" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="3"/></filter></svg>
<nav><a href="{GITHUB}">GitHub</a><a href="{href}" hreflang="{hl}" lang="{hl}">{label}</a></nav>
<header>
<h1><span aria-hidden="true">&gt;_</span> Billy Toledo</h1>
<p>{intro}</p>
{mail}
</header>
<main>
{section(t['projects'], table('projects', t['cols_p'], projects))}
{section(t['experience'], table('jobs', t['cols_e'], t['jobs']))}
{section('Stack', f'<dl>{stack}</dl>')}
{section(t['contact'], f'<p>{mail}</p><p><a href="{GITHUB}">github.com/w4xccino</a></p>')}
</main>
</body>
</html>
"""


(ROOT / "es").mkdir(exist_ok=True)
(ROOT / "index.html").write_text(page("en"))
(ROOT / "es/index.html").write_text(page("es"))
