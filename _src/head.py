"""Genera las páginas HTML de euforiaviajera.es (rediseño dic. 2026).
Uso: python3 build_euforia.py /ruta/al/repo
"""
import sys, os
from PIL import Image

ROOT = sys.argv[1]
IMG = os.path.join(ROOT, "assets/img")

NAV = [("/", "Inicio"), ("/destinos/", "Destinos"), ("/experiencias/", "Experiencias"),
       ("/working-holiday-visa/", "Working Holiday Visa"),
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


ROSA = '<path fill="currentColor" d="M 766 481.15 L 766 430.11 L 772.89 481.15 Z M 766 481.15 "/><path fill="none" stroke-width="1.76" stroke="currentColor" d="M 120 147 L 120 49 L 106.77 147 Z M 120 147 " transform="matrix(0.52, 0, 0, 0.52, 703.5, 404.59)"/><path fill="currentColor" d="M 766 481.15 L 787.66 459.49 L 769.79 484.94 Z M 766 481.15 "/><path fill="none" stroke-width="1.76" stroke="currentColor" d="M 120 147 L 161.58 105.42 L 112.72 139.73 Z M 120 147 " transform="matrix(0.52, 0, 0, 0.52, 703.5, 404.59)"/><path fill="currentColor" d="M 766 481.15 L 817.04 481.15 L 766 488.04 Z M 766 481.15 "/><path fill="none" stroke-width="1.76" stroke="currentColor" d="M 120 147 L 218 147 L 120 133.77 Z M 120 147 " transform="matrix(0.52, 0, 0, 0.52, 703.5, 404.59)"/><path fill="currentColor" d="M 766 481.15 L 787.66 502.8 L 762.21 484.94 Z M 766 481.15 "/><path fill="none" stroke-width="1.76" stroke="currentColor" d="M 120 147 L 161.58 188.58 L 127.28 139.73 Z M 120 147 " transform="matrix(0.52, 0, 0, 0.52, 703.5, 404.59)"/><path fill="currentColor" d="M 766 481.15 L 766 532.19 L 759.11 481.15 Z M 766 481.15 "/><path fill="none" stroke-width="1.76" stroke="currentColor" d="M 120 147 L 120 245 L 133.23 147 Z M 120 147 " transform="matrix(0.52, 0, 0, 0.52, 703.5, 404.59)"/><path fill="currentColor" d="M 766 481.15 L 744.34 502.8 L 762.21 477.36 Z M 766 481.15 "/><path fill="none" stroke-width="1.76" stroke="currentColor" d="M 120 147 L 78.42 188.58 L 127.28 154.28 Z M 120 147 " transform="matrix(0.52, 0, 0, 0.52, 703.5, 404.59)"/><path fill="currentColor" d="M 766 481.15 L 714.96 481.15 L 766 474.26 Z M 766 481.15 "/><path fill="none" stroke-width="1.76" stroke="currentColor" d="M 120 147 L 22 147 L 120 160.23 Z M 120 147 " transform="matrix(0.52, 0, 0, 0.52, 703.5, 404.59)"/><path fill="currentColor" d="M 766 481.15 L 744.34 459.49 L 769.79 477.36 Z M 766 481.15 "/><path fill="none" stroke-width="1.76" stroke="currentColor" d="M 120 147 L 78.42 105.42 L 112.72 154.28 Z M 120 147 " transform="matrix(0.52, 0, 0, 0.52, 703.5, 404.59)"/>'
NORTE = '<path fill="currentColor" d="M 758.6 424.34 L 758.6 424.13 L 759.21 424.13 C 760.38 424.13 760.96 423.62 760.96 422.6 L 760.96 410.84 C 760.96 409.88 760.38 409.39 759.21 409.39 L 758.6 409.39 L 758.6 409.18 L 762.74 409.18 L 770.83 421.31 L 770.83 410.92 C 770.83 409.9 770.25 409.39 769.09 409.39 L 768.5 409.39 L 768.5 409.18 L 773.4 409.18 L 773.4 409.39 L 772.79 409.39 C 771.62 409.39 771.04 409.9 771.04 410.92 L 771.04 424.34 L 770.41 424.34 L 761.17 410.5 L 761.17 422.6 C 761.17 423.62 761.75 424.13 762.91 424.13 L 763.5 424.13 L 763.5 424.34 Z M 758.6 424.34 "/>'

ISOTIPO_DEF = ('<svg viewBox="713 428 106 106" aria-hidden="true" focusable="false"><g id="ev-rosa">' + ROSA + '</g></svg>')
ISOTIPO_USE = ('<svg viewBox="713 405 106 129" aria-hidden="true" focusable="false"><use href="#ev-rosa"/>' + NORTE + '</svg>')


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
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="preload" href="/assets/fonts/noto-serif-display-italic.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/noto-serif-display.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/lato-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/style.css?v=20261220i">
  <script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="site-header" id="top">
  <div class="wrap nav">
    <a class="brand" href="/">{ISOTIPO_DEF}Euforia Viajera</a>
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
    <div class="footer-firma"><a class="brand" href="/">{ISOTIPO_USE}Euforia Viajera</a><span class="lema">Un mundo por recordar</span></div>
    <nav aria-label="Pie de página">
{fnav}
    </nav>
    <div class="legal">
      <span>© <span id="year">2026</span> Euforia Viajera. Blog personal de viajes.</span>
      <a href="#top">Volver arriba</a>
    </div>
  </div>
</footer>
<script src="/assets/js/main.js?v=20261211"></script>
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

RUTA = [("2017", "Nueva Zelanda", "La llegada a Auckland, las primeras cocinas y los primeros amigos."),
        ("2018", "Isla Sur y Australia", "La ruta por la isla Sur, Brisbane y casi seis meses en una isla."),
        ("2019", "Costa este, Asia y vuelta", "La furgoneta, el desierto, el sudeste asiático y el regreso a España.")]


def ruta_html(cls):
    items = "\n".join(
        f'          <li><span class="ruta-anio">{a}</span><span class="ruta-titulo">{t}</span>'
        f'{"<p>" if cls == "cronologia" else "<span class=\"ruta-texto\">"}{x}{"</p>" if cls == "cronologia" else "</span>"}</li>'
        for a, t, x in RUTA)
    return f'<ol class="{cls}">\n{items}\n        </ol>'


