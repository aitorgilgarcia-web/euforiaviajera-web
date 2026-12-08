"""Genera las páginas HTML de euforiaviajera.es (rediseño dic. 2026).
Uso: python3 build_euforia.py /ruta/al/repo
"""
import sys, os
from PIL import Image

ROOT = sys.argv[1]
IMG = os.path.join(ROOT, "assets/img")

NAV = [("/", "Inicio"), ("/working-holiday-visa/", "Working Holiday Visa"),
       ("/destinos/", "Destinos"), ("/experiencias/", "Experiencias"),
       ("/sobre-mi/", "Sobre mí"), ("/contacto/", "Contacto")]


def dims(name):
    w, h = Image.open(os.path.join(IMG, name + ".jpg")).size
    return w, h


def img(name, alt, sizes="100vw", eager=False, pos=None, cls=""):
    w, h = dims(name)
    src = f"/assets/img/w/{name}"
    big = 1600 if w > 1206 else 1206
    style = f' style="object-position:{pos}"' if pos else ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{src}-1600.webp" srcset="{src}-800.webp 800w, {src}-1600.webp {big}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load}{style}>')


def page(path, title, desc, hero, body):
    nav = "\n".join(
        f'      <a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a>' for h, t in NAV)
    fnav = "\n".join(f'      <a href="{h}">{t}</a>' for h, t in NAV)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="preload" href="/assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/source-serif-4.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/caveat.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/style.css?v=20261208d">
  <script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="site-header" id="top">
  <div class="wrap nav">
    <a class="brand" href="/">Euforia Viajera</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu">Menú</button>
    <nav class="nav-links" id="menu" aria-label="Navegación principal">
{nav}
    </nav>
  </div>
</header>

<main id="contenido">
{hero}
{body}
</main>

<footer class="footer">
  <div class="wrap footer-inner">
    <a class="brand" href="/">Euforia Viajera</a>
    <nav aria-label="Pie de página">
{fnav}
    </nav>
    <div class="legal">
      <span>© <span id="year">2026</span> Euforia Viajera. Blog personal de viajes.</span>
      <a href="#top">Volver arriba</a>
    </div>
  </div>
</footer>
<script src="/assets/js/main.js?v=20261208d"></script>
</body>
</html>
"""


def hero_pagina(foto, alt, h1, p, kicker=None, pie=None, pos=None):
    k = f'<p class="kicker">{kicker}</p>\n        ' if kicker else ""
    pf = f'\n      <p class="pie-foto"><span class="mano">{pie[0]}</span><small>{pie[1]}</small></p>' if pie else ""
    return f"""  <section class="hero hero-pagina">
    <div class="hero-foto">{img(foto, alt, eager=True, pos=pos)}</div>
    <div class="wrap hero-inner">
      <div>
        {k}<h1>{h1}</h1>
        <p>{p}</p>
      </div>{pf}
    </div>
  </section>"""


def write(rel, html):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(html)


STORIES = [
    ("wanaka-roys-peak", "Vista panorámica desde Roys Peak, Wanaka", "Nueva Zelanda",
     "Roys Peak: una de las vistas más brutales de Nueva Zelanda",
     "Una ruta exigente, una panorámica difícil de olvidar y uno de esos momentos que justifican cualquier viaje.",
     "2022-05-12", "12 de mayo de 2022"),
    ("kepler-track", "Kepler Track", "Nueva Zelanda",
     "Kepler Track y la naturaleza que te deja en silencio",
     "Montañas, lagos y esa sensación de estar lejos de todo, pero justo donde querías estar.",
     "2022-03-24", "24 de marzo de 2022"),
    ("sydney-opera", "Ópera de Sídney junto al mar", "Australia",
     "Australia más allá de Sídney",
     "La entrada a una nueva etapa de viaje, entre ciudad, costa y aprendizajes personales.",
     "2021-02-03", "3 de febrero de 2021"),
    ("bali-puerta", "Templo balinés con puerta tradicional", "Indonesia",
     "Bali: templos, cultura y caos bonito",
     "Un viaje lleno de contrastes, rituales, paisajes y momentos inesperados.",
     "2020-11-18", "18 de noviembre de 2020"),
    ("vietnam-lago", "Paisaje de Vietnam con lago y montañas", "Vietnam",
     "Vietnam: paisajes que parecen irreales",
     "Agua, montañas, niebla y una calma que cuesta explicar con palabras.",
     "2019-08-07", "7 de agosto de 2019"),
    ("helicoptero", "Vuelo en helicóptero sobre aguas turquesas", "Aventura",
     "Vivir experiencias que te cambian",
     "Hay viajes que no solo se recuerdan por el destino, sino por cómo te hacen sentir.",
     "2019-06-10", "10 de junio de 2019"),
]

RUTA = [("2017", "Inicio de la aventura", "Preparativos, llegada y primeros pasos en Nueva Zelanda."),
        ("2018", "Vida, trabajo y viajes", "Rutas, aprendizajes y consolidación de la experiencia."),
        ("2019", "Australia y cierre de etapa", "Una segunda fase para mirar la experiencia con perspectiva.")]


def ruta_html(cls):
    items = "\n".join(
        f'          <li><span class="ruta-anio">{a}</span><span class="ruta-titulo">{t}</span>'
        f'{"<p>" if cls == "cronologia" else "<span class=\"ruta-texto\">"}{x}{"</p>" if cls == "cronologia" else "</span>"}</li>'
        for a, t, x in RUTA)
    return f'<ol class="{cls}">\n{items}\n        </ol>'


