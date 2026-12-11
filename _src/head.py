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


SOL_D = 'M 810.3 472.4 C 810.3 463.7 803.3 456.6 794.5 456.6 C 785.8 456.6 778.7 463.7 778.7 472.4 C 778.7 481.2 785.8 488.2 794.5 488.2 C 803.3 488.2 810.3 481.2 810.3 472.4 '
MONTE_D = 'M 802.2 476 L 798.6 477.5 L 796.6 479.1 L 795.6 479.1 L 794.5 480.1 L 793.5 480.1 L 792.5 480.6 L 795.1 480.1 L 797.1 478.6 L 798.1 478.6 L 801.7 476 Z M 804.2 475 L 804.7 475.5 L 804.7 477.5 L 803.2 479.1 L 803.2 479.6 L 805.8 478.6 L 806.8 479.6 L 806.8 480.6 L 807.8 480.1 L 811.9 483.7 L 812.4 483.7 L 811.4 481.6 L 810.3 480.6 L 810.9 480.1 L 811.9 480.1 L 814.4 482.1 L 814.9 482.1 L 815.4 481.1 L 816.5 481.1 L 819 482.6 L 820 482.6 L 823.6 484.7 L 824.6 484.7 L 828.2 486.7 L 829.2 486.7 L 831.2 487.7 L 831.8 487.7 L 831.2 487.2 L 832.8 486.2 L 834.3 486.2 L 834.8 486.7 L 836.8 486.7 L 839.9 488.2 L 841.4 488.2 L 842.5 489.3 L 843.5 489.3 L 845 490.3 L 846 489.8 L 847.6 490.8 L 848.6 490.8 L 850.6 491.8 L 852.1 493.3 L 853.2 493.3 L 853.7 493.8 L 854.7 493.8 L 855.2 494.4 L 856.2 494.4 L 856.7 494.9 L 858.3 494.9 L 859.3 495.4 L 858.3 494.9 L 857.2 494.9 L 856.7 494.4 L 855.7 494.4 L 855.2 493.8 L 854.2 493.8 L 852.1 492.8 L 851.1 491.8 L 844 488.2 L 843 488.2 L 840.4 486.7 L 839.4 486.7 L 836.8 485.2 L 834.3 485.2 L 833.8 485.7 L 831.8 485.7 L 831.2 486.2 L 828.7 486.2 L 827.2 485.2 L 826.1 485.2 L 824.6 484.2 L 823.6 484.2 L 822.6 483.1 L 821.6 482.6 L 820.5 482.6 L 817.5 481.1 L 816.5 480.1 L 815.4 479.6 L 814.4 479.6 L 804.7 474.5 Z M 830.2 494.4 L 829.2 493.8 L 827.7 493.8 L 827.2 493.3 L 824.1 493.3 L 823.6 492.8 L 821.6 492.8 L 821 492.3 L 819.5 492.3 L 819 491.8 L 817.5 491.8 L 817 491.3 L 815.4 491.3 L 814.9 490.8 L 811.4 490.3 L 810.9 489.8 L 809.8 489.8 L 809.3 489.3 L 808.3 489.3 L 807.8 488.7 L 806.8 488.7 L 806.3 488.2 L 804.7 488.2 L 803.2 487.2 L 802.2 487.2 L 801.2 486.2 L 797.1 484.7 L 796.1 483.7 L 792.5 482.1 L 791.5 481.1 L 790.5 481.1 L 789.4 480.6 L 787.9 479.1 L 786.9 479.1 L 785.9 478.6 L 783.3 476 L 781.8 475.5 L 780.3 474 L 779.3 474 L 776.7 471.9 L 775.2 471.4 L 773.6 469.9 L 771.6 468.9 L 769.1 466.3 L 765.5 466.3 L 764 464.8 L 762.4 464.3 L 761.4 463.3 L 759.4 462.2 L 757.3 463.8 L 756.8 463.8 L 753.3 466.8 L 751.7 467.3 L 748.7 469.9 L 743.6 472.4 L 742 474 L 739 475.5 L 738 476.5 L 736.4 477 L 734.4 479.1 L 733.9 479.1 L 732.9 480.1 L 729.8 481.6 L 727.8 481.6 L 727.3 481.1 L 724.2 481.1 L 713.5 486.7 L 712.5 486.7 L 711 487.7 L 709.9 487.7 L 708.4 488.7 L 707.4 488.7 L 706.9 489.3 L 705.9 489.3 L 703.8 490.3 L 702.3 490.3 L 701.8 490.8 L 695.7 490.8 L 695.2 491.3 L 693.6 491.3 L 693.1 491.8 L 692.1 491.8 L 691.6 492.3 L 689 492.8 L 686 494.4 L 684.4 494.4 L 683.9 494.9 L 682.4 494.9 L 681.9 495.4 L 680.4 495.4 L 679.9 495.9 L 677.8 495.9 L 679.9 495.9 L 680.4 495.4 L 681.9 495.4 L 682.4 494.9 L 684.4 494.9 L 685 494.4 L 686.5 494.4 L 687 493.8 L 688.5 493.8 L 689 493.3 L 691.1 493.3 L 691.6 492.8 L 692.6 492.8 L 693.1 492.3 L 694.6 492.3 L 695.2 491.8 L 696.2 491.8 L 696.7 492.3 L 696.2 492.8 L 697.2 492.8 L 697.7 492.3 L 699.2 492.3 L 701.3 491.3 L 703.3 491.3 L 703.8 490.8 L 705.3 490.8 L 707.4 489.8 L 708.9 489.8 L 711 488.7 L 712.5 488.7 L 713 488.2 L 714 488.2 L 719.6 485.2 L 721.1 485.2 L 721.7 485.7 L 717.6 488.2 L 716.6 488.2 L 715 489.3 L 714 489.3 L 709.9 491.3 L 708.9 491.3 L 708.4 491.8 L 706.9 491.8 L 708.9 491.8 L 709.4 491.3 L 713 491.3 L 713.5 490.8 L 714.5 490.8 L 715 490.3 L 717.1 490.3 L 717.6 489.8 L 721.1 489.8 L 721.7 489.3 L 723.2 489.3 L 723.7 488.7 L 725.2 488.7 L 725.7 488.2 L 728.3 487.7 L 734.4 484.7 L 736.9 482.6 L 733.4 484.7 L 732.4 484.7 L 731.8 485.2 L 730.3 485.2 L 729.8 485.7 L 728.3 485.7 L 726.2 486.7 L 724.2 486.7 L 723.7 487.2 L 722.2 487.2 L 721.7 486.7 L 722.2 486.2 L 723.2 486.2 L 724.2 485.2 L 725.7 485.2 L 726.8 484.2 L 731.3 482.1 L 732.9 480.6 L 735.4 479.6 L 742.6 474.5 L 744.1 474 L 748.2 470.9 L 749.7 470.4 L 750.2 471.4 L 749.2 471.9 L 746.6 474.5 L 746.6 475 L 744.1 477.5 L 744.1 478 L 746.1 476.5 L 747.7 476 L 750.7 472.9 L 752.2 469.9 L 751.2 470.9 L 750.2 470.4 L 751.7 468.9 L 753.3 468.4 L 758.4 464.3 L 758.9 465.3 L 756.3 470.4 L 754.8 471.9 L 754.3 472.9 L 754.3 474.5 L 752.7 476 L 752.7 476.5 L 756.8 474.5 L 757.3 474.5 L 758.4 475.5 L 758.4 476 L 757.3 477 L 756.8 477 L 756.8 477.5 L 755.3 479.1 L 754.3 479.6 L 753.3 479.6 L 750.7 481.6 L 750.2 481.1 L 748.7 481.1 L 747.7 481.6 L 746.6 482.6 L 746.1 482.6 L 746.6 483.7 L 745.6 484.7 L 742.6 486.2 L 742 486.2 L 741.5 485.2 L 743.1 484.2 L 744.1 484.2 L 744.1 483.7 L 738 486.7 L 735.4 488.7 L 734.4 488.7 L 731.8 490.3 L 729.3 490.8 L 726.2 492.3 L 727.3 492.3 L 727.8 491.8 L 729.3 491.8 L 729.8 491.3 L 731.3 491.3 L 731.8 490.8 L 733.4 490.8 L 733.9 490.3 L 735.4 490.3 L 737.5 489.3 L 739 489.3 L 739.5 488.7 L 741 488.7 L 741.5 488.2 L 742.6 488.2 L 743.6 487.7 L 744.1 488.7 L 742 490.3 L 744.6 488.7 L 745.6 488.7 L 752.7 485.2 L 754.8 483.7 L 755.8 483.7 L 756.8 483.1 L 759.9 480.6 L 760.4 480.6 L 760.9 481.1 L 760.9 482.1 L 761.4 483.1 L 759.4 485.7 L 758.9 487.2 L 759.9 486.7 L 760.9 486.7 L 761.4 487.2 L 761.4 488.7 L 762.4 488.2 L 763.5 490.3 L 764 490.3 L 763.5 489.8 L 764.5 487.7 L 765 487.2 L 766 487.7 L 766 487.2 L 767 486.2 L 766.5 485.7 L 766.5 484.7 L 767 484.2 L 767 482.1 L 767.5 481.6 L 770.1 484.2 L 770.1 484.7 L 771.6 486.2 L 772.1 486.2 L 773.6 487.7 L 774.2 487.7 L 774.7 488.7 L 775.7 489.8 L 776.2 489.8 L 777.2 491.3 L 778.2 491.3 L 780.3 492.3 L 781.8 492.3 L 782.3 492.8 L 784.3 492.8 L 784.9 492.3 L 787.9 492.3 L 788.4 492.8 L 790.5 492.8 L 789.4 492.3 L 788.4 492.3 L 786.9 490.8 L 784.3 489.8 L 782.8 488.2 L 780.8 487.2 L 780.3 486.7 L 780.8 485.7 L 781.8 486.2 L 782.8 486.2 L 783.3 486.7 L 784.9 486.7 L 786.9 487.7 L 788.9 487.7 L 789.4 488.2 L 791 488.2 L 791.5 488.7 L 794 488.7 L 794.5 489.3 L 796.6 489.3 L 797.1 489.8 L 798.1 489.8 L 798.6 490.3 L 800.7 490.3 L 801.2 490.8 L 801.7 490.3 L 802.2 490.8 L 802.7 490.3 L 804.7 490.3 L 805.2 490.8 L 808.3 490.8 L 808.8 491.3 L 810.3 491.3 L 810.9 491.8 L 813.9 491.8 L 814.4 492.3 L 818.5 492.3 L 819 492.8 L 822.1 492.8 L 822.6 493.3 L 825.6 493.3 L 826.1 493.8 L 828.7 493.8 L 829.2 494.4 Z M 746.1 483.1 L 746.6 482.6 L 747.1 483.1 L 746.6 483.7 Z M 770.6 478.6 L 771.1 478 L 771.6 478.6 L 771.1 479.1 Z M 770.1 478 L 770.6 477.5 L 771.1 478 L 770.6 478.6 Z M 769.6 477.5 L 770.1 477 L 770.6 477.5 L 770.1 478 Z M 769.1 477 L 769.6 476.5 L 770.1 477 L 769.6 477.5 Z M 763.5 469.4 L 764 468.9 L 769.1 474 L 770.1 474 L 771.1 475 L 771.6 475 L 772.1 476 L 772.6 476 L 772.1 475 L 770.1 474 L 769.1 472.4 L 769.6 471.9 L 770.6 471.9 L 776.7 478 L 776.7 478.6 L 777.2 479.1 L 778.2 479.1 L 779.3 480.1 L 779.8 481.6 L 780.3 481.6 L 782.8 484.2 L 783.3 484.2 L 784.3 485.2 L 784.3 485.7 L 783.8 486.2 L 777.7 483.1 L 776.7 483.1 L 774.7 481.6 L 775.2 481.1 L 776.2 481.1 L 775.2 481.1 L 774.2 480.1 L 772.6 480.1 L 771.1 479.1 L 771.6 478.6 L 772.6 478.6 L 772.1 477.5 L 770.6 476 L 769.6 476 L 763.5 469.9 Z M 762.9 468.9 L 763.5 468.4 L 764 468.9 L 763.5 469.4 Z M 762.4 467.8 L 762.9 467.3 L 763.5 468.4 L 762.9 468.9 Z M 762.4 467.8 '

ISOTIPO_DEF = ('<svg viewBox="676 454 186 44" aria-hidden="true" focusable="false">' '<path fill="#C36C49" d="' + SOL_D + '"/>' '<path id="ev-monte" fill="currentColor" d="' + MONTE_D + '"/></svg>')
ISOTIPO_USE = ('<svg viewBox="676 454 186 44" aria-hidden="true" focusable="false">' '<path fill="#C36C49" d="' + SOL_D + '"/><use href="#ev-monte" fill="currentColor"/></svg>')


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
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="/assets/fonts/noto-serif-display-italic.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/noto-serif-display.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/lato-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/style.css?v=20261212">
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

RUTA = [("2017", "Inicio de la aventura", "Preparativos, llegada y primeros pasos en Nueva Zelanda."),
        ("2018", "Vida, trabajo y viajes", "Rutas, aprendizajes y consolidación de la experiencia."),
        ("2019", "Australia y cierre de etapa", "Una segunda fase para mirar la experiencia con perspectiva.")]


def ruta_html(cls):
    items = "\n".join(
        f'          <li><span class="ruta-anio">{a}</span><span class="ruta-titulo">{t}</span>'
        f'{"<p>" if cls == "cronologia" else "<span class=\"ruta-texto\">"}{x}{"</p>" if cls == "cronologia" else "</span>"}</li>'
        for a, t, x in RUTA)
    return f'<ol class="{cls}">\n{items}\n        </ol>'


