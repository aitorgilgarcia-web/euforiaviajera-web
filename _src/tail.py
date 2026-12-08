
ICONOS = {
    "mochila": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 6V5a4 4 0 0 1 8 0v1"/><rect x="4" y="6" width="16" height="15" rx="4"/><path d="M8 13h8v4H8z"/></svg>',
    "brujula": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/></svg>',
    "camara": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>',
}


def tarjeta(foto, alt, href, titulo, extra="", chip=None, sizes="(max-width:640px) 80vw, 25vw", destino=False):
    c = f'<span class="chip">{chip}</span>' if chip else ""
    hcls = ' class="destino-nombre"' if destino else ""
    return (f'<a class="tarjeta" href="{href}">{img(foto, alt, sizes=sizes)}{c}'
            f'<div class="tarjeta-texto"><h3{hcls}>{titulo}</h3>{extra}</div></a>')


def hoja(inner):
    return ('  <div class="hoja">\n    <div class="wrap hoja-contenido">\n'
            + inner + '\n    </div>\n  </div>')


ARTICULOS = [
    {
        "slug": "me-voy-al-otro-lado-del-mundo",
        "cap": 1,
        "fecha": "2017-11-05", "fecha_txt": "5 de noviembre de 2017",
        "titulo": "Me voy al otro lado del mundo",
        "lead": "Hoy he cogido un avión rumbo a Nueva Zelanda. Voy solo, con una maleta envuelta en plástico, dos visados Working Holiday y la sensación de que algo muy grande está a punto de empezar.",
        "desc": "5 de noviembre de 2017: me despido de mi familia en Barajas y empiezo el viaje a Nueva Zelanda con una Working Holiday Visa. Capítulo 1 del diario.",
        "resumen": "Me despido de mi familia en Barajas y empiezo tres vuelos hasta la otra punta del mundo.",
        "desde": "Escrito a bordo, entre Londres y Kuala Lumpur",
        "hero": ("2017-11-05-barajas-puerta-h11", "Selfie en la puerta H11 de la T4 de Barajas antes de embarcar", "70% 40%"),
        "pie_hero": ("Puerta H11, Barajas", "Antes de embarcar"),
        "card": ("2017-11-05-barajas-maleta", "En la T4 de Barajas con la maleta envuelta en plástico"),
    },
    {
        "slug": "primera-semana-en-auckland",
        "cap": 2,
        "fecha": "2017-11-12", "fecha_txt": "12 de noviembre de 2017",
        "titulo": "Primera semana en Auckland",
        "lead": "Llevo casi una semana en Auckland. Sigo en un hostel, sigo buscando piso y sigo orientándome. Pero hoy es domingo y me he dado un respiro para conocer la ciudad.",
        "desc": "12 de noviembre de 2017: primera semana en Auckland buscando piso, escuela y trabajo, y un domingo en el Auckland Museum. Capítulo 2 del diario.",
        "resumen": "Hostel, búsqueda de piso, escuelas a la vista y un domingo en el Auckland Museum.",
        "desde": "Escrito en el YMCA, Auckland",
        "hero": ("2017-11-12-auckland-museum-cesped", "Sentado en el césped frente al Auckland War Memorial Museum", "55% 60%"),
        "pie_hero": ("Auckland Museum", "Domingo, 12 de noviembre"),
        "card": ("2017-11-12-auckland-museum-cesped", "Sentado en el césped frente al Auckland Museum"),
        "teaser": ("Buscando casa y escuela", "Pisos compartidos, visitas a escuelas con Iñigo y la búsqueda de trabajo."),
    },
    {
        "slug": "una-casa-cuatro-banderas",
        "cap": 3,
        "fecha": "2017-11-14", "fecha_txt": "14 de noviembre de 2017",
        "titulo": "Una casa, cuatro banderas",
        "lead": "Hace dos días escribía desde un hostel. Hoy escribo desde mi habitación en un piso del centro de Auckland, después de nuestra primera cena juntos: una mexicana, un neozelandés, un canadiense y yo.",
        "desc": "14 de noviembre de 2017: piso nuevo en el centro de Auckland, compañeros de cuatro países, escuela de inglés y los primeros amigos. Capítulo 3 del diario.",
        "resumen": "Piso en el centro, compañeros de cuatro países, escuela elegida y los primeros amigos.",
        "desde": "Escrito en el piso nuevo, Auckland",
        "hero": ("2017-11-14-cena-piso", "Selfie en la cena de bienvenida con mis compañeros de piso", "50% 55%"),
        "pie_hero": ("Cena de bienvenida", "Mi primera noche en el piso"),
        "card": ("2017-11-14-cena-piso", "Cena de bienvenida en el piso nuevo"),
        "teaser": ("A la caza del primer trabajo", "Ya tengo casa y escuela. Ahora toca lo más difícil: encontrar trabajo para ahorrar y poder viajar."),
    },
]


def tarjeta_diario(a, sizes="(max-width:640px) 80vw, 25vw"):
    foto, alt = a["card"]
    w, h = Image.open(os.path.join(ROOT, "assets/img/diario", foto + "-1600.webp")).size
    src = f"/assets/img/diario/{foto}"
    im = (f'<img src="{src}-800.webp" srcset="{src}-800.webp 800w, {src}-1600.webp {w}w" sizes="{sizes}" '
          f'width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">')
    return (f'<a class="tarjeta" href="/blog/{a["slug"]}/">{im}<span class="chip">Capítulo {a["cap"]}</span>'
            f'<div class="tarjeta-texto"><h3>{a["titulo"]}</h3><time datetime="{a["fecha"]}">{a["fecha_txt"]}</time></div></a>')


# ---------------- Inicio ----------------
home_hero = f"""  <section class="hero">
    <div class="hero-foto">{img("wanaka-roys-peak", "Vista panorámica desde Roys Peak, Wanaka", eager=True, pos="55% 40%")}</div>
    <div class="wrap hero-inner">
      <div>
        <h1>Euforia<br>Viajera</h1>
        <p>Viajes, experiencias y aprendizajes desde 2017. De la Working Holiday Visa en Nueva Zelanda y Australia a otros rincones del mundo.</p>
        <div class="acciones">
          <a class="btn btn-claro" href="/blog/">Leer historias</a>
          <a class="btn btn-linea" href="/working-holiday-visa/">Working Holiday Visa</a>
        </div>
      </div>
      <p class="pie-foto"><span class="mano">Roys Peak, Wanaka</span><small>44°42′ S, 169°03′ E</small></p>
    </div>
  </section>"""

carrusel = "\n".join("        " + tarjeta_diario(a) for a in reversed(ARTICULOS)) + "\n" + "\n".join(
    "        " + tarjeta(s[0], s[1], "/blog/", s[3], f'<time datetime="{s[5]}">{s[6]}</time>', chip=s[2])
    for s in STORIES[:max(0, 5 - len(ARTICULOS))])

home_body = f"""  <section class="wrap ideas aparece" aria-label="Qué encontrarás en el blog">
    <article class="idea"><div class="icono">{ICONOS["mochila"]}</div><div><h3>Experiencias reales</h3><p>Historias auténticas de viajes, trabajos y momentos inolvidables.</p></div></article>
    <article class="idea"><div class="icono">{ICONOS["brujula"]}</div><div><h3>Rutas y consejos</h3><p>Consejos prácticos para viajar mejor, con calma y con confianza.</p></div></article>
    <article class="idea"><div class="icono">{ICONOS["camara"]}</div><div><h3>Fotos que cuentan</h3><p>Cada fotografía guarda una historia que merece ser compartida.</p></div></article>
  </section>

  <section class="seccion">
    <div class="wrap whv">
      <figure class="collage aparece">
        {img("helicoptero", "Vuelo en helicóptero sobre aguas turquesas", sizes="(max-width:980px) 90vw, 40vw", pos="50% 35%", cls="principal")}
        <figure class="polaroid">{img("kepler-track", "Kepler Track, Nueva Zelanda", sizes="240px", pos="30% 50%")}<figcaption>Nueva Zelanda</figcaption></figure>
      </figure>
      <div class="whv-texto aparece">
        <h2>Working Holiday Visa: Nueva Zelanda y Australia</h2>
        <p>Mi experiencia completa viviendo y trabajando entre 2017 y 2019. Preparativos, primeros días, trabajos, rutas, aprendizajes y todo lo que me hubiera gustado saber antes de marcharme.</p>
        {ruta_html("ruta")}
        <a class="btn btn-lago" href="/working-holiday-visa/">Explorar la experiencia</a>
      </div>
    </div>
  </section>

  <section class="seccion seccion-niebla">
    <div class="wrap">
      <div class="cabecera-seccion">
        <h2>Últimas historias</h2>
        <a class="enlace" href="/blog/">Ver todas las historias</a>
      </div>
      <div class="carrusel aparece">
{carrusel}
      </div>
    </div>
  </section>

  <section class="seccion">
    <div class="wrap">
      <div class="cabecera-seccion">
        <div><h2>Destinos</h2><p class="lead">Un archivo sencillo para ordenar viajes, recuerdos y experiencias por países.</p></div>
      </div>
      <div class="mosaico aparece">
        {tarjeta("wanaka-roys-peak", "Nueva Zelanda", "/destinos/", "Nueva Zelanda", "<p>Rutas, naturaleza, trabajo y vida con la Working Holiday Visa.</p>", sizes="(max-width:980px) 100vw, 55vw", destino=True)}
        {tarjeta("sydney-opera", "Australia", "/destinos/", "Australia", "<p>Ciudades, costa, aventuras y segunda etapa de la WHV.</p>", sizes="(max-width:980px) 50vw, 42vw", destino=True)}
        {tarjeta("bali-templo-agua", "Asia", "/destinos/", "Asia", "<p>Bali, Singapur, Vietnam, Tailandia y mucho más.</p>", sizes="(max-width:980px) 50vw, 42vw", destino=True)}
      </div>
    </div>
  </section>

  <section class="proyecto">
    <div class="proyecto-fondo">{img("kepler-track", "", sizes="100vw", pos="70% 50%")}</div>
    <div class="wrap proyecto-grid">
      <div class="panel aparece">
        <h2>Un blog para guardar lo que no quiero olvidar</h2>
        <p>Euforia Viajera nace como un archivo personal de historias, fotografías y aprendizajes acumulados desde 2017. No pretende ser una guía perfecta ni una web comercial, sino un espacio tranquilo para recordar viajes y compartir experiencias reales.</p>
        <p>La idea es ir publicando poco a poco: primero la Working Holiday Visa en Nueva Zelanda y Australia, y después el resto de viajes que han ido dejando huella.</p>
        <a class="btn btn-lago" href="/sobre-mi/">Leer más</a>
      </div>
      <div class="cita-tarjeta aparece">
        {img("vietnam-lago", "", sizes="(max-width:980px) 100vw, 40vw")}
        <blockquote><p>“Viajar no es escapar de la vida, es hacer que la vida no se te escape.”</p></blockquote>
      </div>
    </div>
  </section>

  <section class="seccion contactar">
    <div class="wrap">
      <div class="contactar-banda aparece">
        {img("singapur-marina", "", sizes="100vw")}
        <div>
          <h2>¿Tienes una historia viajera?</h2>
          <p>Este proyecto irá creciendo sin prisa. Si quieres escribir, colaborar o simplemente saludar, puedes contactar conmigo.</p>
        </div>
        <a class="btn btn-claro" href="/contacto/">Contactar</a>
      </div>
    </div>
  </section>"""

write("index.html", page("/", "Euforia Viajera | Blog de viajes desde 2017",
      "Blog personal de viajes, experiencias y aprendizajes desde 2017, con una sección especial sobre Working Holiday Visa en Nueva Zelanda y Australia.",
      home_hero, home_body))

# ---------------- Working Holiday Visa ----------------
CAP_LINKS = "\n".join(f'          <li><a href="/blog/{a["slug"]}/">Capítulo {a["cap"]}: {a["titulo"]}</a></li>' for a in ARTICULOS)
whv_body = hoja(f"""      <div class="cuerpo">
      <div class="texto">
        <section class="aparece">
          <h2>La experiencia que cambió mi forma de viajar</h2>
          <p class="lead">La Working Holiday Visa fue mucho más que un permiso para vivir y trabajar en Nueva Zelanda y Australia. Fue una etapa de aprendizaje, adaptación y descubrimiento personal.</p>
          <p>En esta sección iré publicando los preparativos, la llegada, los primeros trabajos, los viajes por carretera, las rutas de naturaleza y las decisiones que marcaron esta experiencia.</p>
        </section>
        <section class="aparece">
          <h2>Qué encontrarás aquí</h2>
          <ul>
            <li>Preparativos antes de viajar: visado, dinero, documentación y expectativas.</li>
            <li>Primeros días en Nueva Zelanda: llegada, búsqueda de trabajo y adaptación.</li>
            <li>Rutas y naturaleza: Wanaka, Queenstown, Fiordland, Kepler Track y otros lugares.</li>
            <li>Australia: Sídney, vida urbana, costa y nuevas experiencias.</li>
            <li>Consejos reales para quien quiera vivir una experiencia similar.</li>
          </ul>
        </section>
        <section class="aparece">
          <h2>Timeline</h2>
          {ruta_html("cronologia")}
        </section>
      </div>
      <aside class="lateral">
        <h2>Índice futuro</h2>
        <ul>
{CAP_LINKS}
          <li><a href="/blog/">Preparativos WHV</a></li>
          <li><a href="/blog/">Nueva Zelanda</a></li>
          <li><a href="/blog/">Australia</a></li>
          <li><a href="/destinos/">Destinos relacionados</a></li>
        </ul>
      </aside>
      </div>""") + """

  <section class="cita">
    <div class="wrap">
      <blockquote><p>Una etapa para aprender a vivir con menos cosas y más historias.</p></blockquote>
    </div>
  </section>"""

write("working-holiday-visa/index.html", page("/working-holiday-visa/", "Working Holiday Visa | Euforia Viajera",
      "Experiencia personal de Working Holiday Visa en Nueva Zelanda y Australia entre 2017 y 2019.",
      hero_pagina("sydney-opera", "Ópera de Sídney junto al mar", "Working Holiday Visa",
                  "Nueva Zelanda y Australia entre 2017 y 2019: trabajos, rutas, aprendizajes y todo lo que me hubiera gustado saber antes de ir.",
                  kicker="Sección especial", pie=("Sídney", "Australia"), pos="60% 45%"),
      whv_body))

# ---------------- Destinos ----------------
DEST = [("wanaka-roys-peak", "Nueva Zelanda", "Working Holiday Visa, montaña, lagos y rutas inolvidables."),
        ("sydney-opera", "Australia", "Sídney, costa y una nueva forma de mirar el viaje."),
        ("bali-puerta", "Indonesia", "Bali, templos, cultura y caos bonito."),
        ("singapur-marina", "Singapur", "Arquitectura, modernidad y contraste asiático."),
        ("vietnam-lago", "Vietnam", "Paisajes verdes, agua, montañas y calma."),
        ("tailandia-ayutthaya", "Tailandia", "Templos, historia y rutas por el sudeste asiático.")]
dest_cards = "\n".join(
    "        " + tarjeta(f, n, "/blog/", n, f"<p>{t}</p>", sizes="(max-width:640px) 100vw, 50vw", destino=True)
    for f, n, t in DEST)
dest_body = hoja(f"""      <div class="cabecera-seccion">
        <div><h2>Países y experiencias</h2><p class="lead">Una forma sencilla de ordenar las historias por lugares, sin perder el tono personal del blog.</p></div>
      </div>
      <div class="mosaico mosaico-6 aparece">
{dest_cards}
      </div>""")
write("destinos/index.html", page("/destinos/", "Destinos | Euforia Viajera",
      "Destinos y experiencias viajeras desde 2017: Nueva Zelanda, Australia, Indonesia, Singapur, Vietnam, Tailandia y más.",
      hero_pagina("bali-templo-agua", "Templo sobre el agua en Bali", "Destinos",
                  "Un archivo visual para ordenar recuerdos, rutas y experiencias por países.",
                  kicker="Mapa emocional", pie=("Bali", "Indonesia")),
      dest_body))

# ---------------- Blog ----------------
def entrada(s):
    return ('        <article class="entrada aparece">\n'
            f'          <div class="entrada-foto">{img(s[0], s[1], sizes="(max-width:640px) 100vw, (max-width:980px) 50vw, 33vw")}<span class="chip">{s[2]}</span></div>\n'
            f'          <h3>{s[3]}</h3>\n'
            f'          <p>{s[4]}</p>\n'
            f'          <time class="meta" datetime="{s[5]}">{s[6]}</time>\n'
            '        </article>')


entradas = "\n".join(entrada(s) for s in STORIES)
blog_body = hoja(f"""      <section class="diario-destacado aparece">
        <div class="diario-texto">
          <span class="mano">Diario de la Working Holiday Visa</span>
          <h2>Empieza por el principio</h2>
          <p>Toda la historia contada en orden, como un diario: desde el día que me fui de Madrid hasta el final de la etapa en Nueva Zelanda y Australia.</p>
        </div>
        <div class="diario-capitulos">
{chr(10).join("          " + tarjeta_diario(a, sizes="(max-width:980px) 50vw, 25vw") for a in ARTICULOS)}
        </div>
      </section>
      <div class="cabecera-seccion">
        <div><h2>Todas las historias</h2><p class="lead">Aquí irán apareciendo poco a poco los artículos, relatos y aprendizajes de cada viaje.</p></div>
      </div>
      <div class="rejilla-blog">
{entradas}
      </div>""")
write("blog/index.html", page("/blog/", "Blog | Euforia Viajera",
      "Historias viajeras, experiencias y aprendizajes del blog Euforia Viajera.",
      hero_pagina("vietnam-lago", "Paisaje de Vietnam con lago y montañas", "Blog",
                  "Relatos, rutas y aprendizajes de viajes desde 2017, escritos sin prisa y con memoria.",
                  kicker="Historias viajeras", pie=("Vietnam", ""), pos="50% 60%"),
      blog_body))

# ---------------- Sobre mí ----------------
sobre_body = hoja("""      <div class="cuerpo">
      <div class="texto">
        <section class="aparece">
          <h2>Un proyecto personal, no una agencia de viajes</h2>
          <p class="lead">Euforia Viajera nace como un espacio para ordenar recuerdos, fotografías y aprendizajes de viajes que empezaron a tomar una dimensión especial desde 2017.</p>
          <p>La idea no es crear una web perfecta ni publicar cada semana. Es construir poco a poco un archivo personal, visual y honesto de experiencias que no quiero perder.</p>
        </section>
        <section class="aparece">
          <h2>Por qué Euforia Viajera</h2>
          <p>Porque viajar muchas veces produce esa mezcla de ilusión, nervios, libertad y descubrimiento que cuesta explicar. Esa euforia previa a moverte, a llegar a un lugar nuevo o a darte cuenta de que estás viviendo algo que recordarás durante años.</p>
        </section>
        <section class="aparece">
          <h2>Qué quiero contar</h2>
          <p>Principalmente historias reales: la Working Holiday Visa en Nueva Zelanda y Australia, rutas de naturaleza, viajes por Asia, ciudades que me impactaron y pequeñas reflexiones personales sobre lo que significa viajar.</p>
        </section>
      </div>
      <aside class="lateral">
        <h2>El blog en una frase</h2>
        <p>Un archivo personal de viajes, experiencias y aprendizajes desde 2017.</p>
        <ul>
          <li><a href="/working-holiday-visa/">Ver Working Holiday Visa</a></li>
          <li><a href="/destinos/">Ver destinos</a></li>
          <li><a href="/blog/">Leer historias</a></li>
        </ul>
      </aside>
      </div>""")
write("sobre-mi/index.html", page("/sobre-mi/", "Sobre mí | Euforia Viajera",
      "Sobre Euforia Viajera, un blog personal para guardar historias, fotografías y aprendizajes de viaje.",
      hero_pagina("kepler-track", "Kepler Track, Nueva Zelanda", "Sobre mí",
                  "Un blog personal para guardar lo que no quiero olvidar.",
                  kicker="Sobre el proyecto", pie=("Kepler Track", "Nueva Zelanda"), pos="30% 50%"),
      sobre_body))

# ---------------- Contacto ----------------
contacto_body = hoja("""      <div class="cuerpo">
      <div class="texto aparece">
        <h2>Escríbeme</h2>
        <form class="formulario" action="mailto:aitor@agilgrowth.com" method="post" enctype="text/plain">
          <div class="campo"><label for="f-nombre">Nombre</label><input id="f-nombre" type="text" name="nombre" autocomplete="name" required></div>
          <div class="campo"><label for="f-email">Email</label><input id="f-email" type="email" name="email" autocomplete="email" required></div>
          <div class="campo"><label for="f-motivo">Motivo del mensaje</label>
            <select id="f-motivo" name="motivo">
              <option>Consulta sobre viajes</option>
              <option>Working Holiday Visa</option>
              <option>Colaboración</option>
              <option>Otro</option>
            </select></div>
          <div class="campo"><label for="f-mensaje">Mensaje</label><textarea id="f-mensaje" name="mensaje" required></textarea></div>
          <button class="btn btn-lago" type="submit">Enviar mensaje</button>
        </form>
        <p class="nota">También puedes escribirme directamente a <a href="mailto:aitor@agilgrowth.com">aitor@agilgrowth.com</a>.</p>
      </div>
      <aside class="lateral">
        <h2>También puedes ir a</h2>
        <ul>
          <li><a href="/blog/">Blog</a></li>
          <li><a href="/working-holiday-visa/">Working Holiday Visa</a></li>
          <li><a href="/destinos/">Destinos</a></li>
        </ul>
      </aside>
      </div>""")
write("contacto/index.html", page("/contacto/", "Contacto | Euforia Viajera",
      "Contacto del blog personal de viajes Euforia Viajera.",
      hero_pagina("singapur-marina", "Marina Bay, Singapur", "Contacto",
                  "Para historias viajeras, dudas sobre la Working Holiday Visa o simplemente saludar.",
                  pie=("Marina Bay", "Singapur")),
      contacto_body))
print("ok")


# ================= Diario: artículos =================
DIARIO_DIR = os.path.join(ROOT, "assets/img/diario")


def dimg(name, alt, sizes="(max-width:760px) 100vw, 760px", eager=False, pos=None, cls=""):
    w, h = Image.open(os.path.join(DIARIO_DIR, name + "-1600.webp")).size
    src = f"/assets/img/diario/{name}"
    style = f' style="object-position:{pos}"' if pos else ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{src}-1600.webp" srcset="{src}-800.webp 800w, {src}-1600.webp {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load}{style}>')


def foto(name, alt, pie, ancha=False, pos=None, vertical=False):
    cls = "foto foto-ancha" if ancha else ("foto foto-vertical" if vertical else "foto")
    return (f'<figure class="{cls} aparece">{dimg(name, alt, sizes="(max-width:980px) 100vw, 900px" if ancha else "(max-width:760px) 100vw, 680px", pos=pos)}'
            f'<figcaption>{pie}</figcaption></figure>')


def pareja(a, b):
    return ('<div class="pareja aparece">'
            + "".join(f'<figure class="polaroid-suelta">{dimg(n, alt, sizes="(max-width:640px) 48vw, 300px")}<figcaption>{p}</figcaption></figure>' for n, alt, p in (a, b))
            + '</div>')


def trayecto(paradas, aqui):
    """paradas: lista de ciudades; aqui: índice del tramo en curso (entre parada i e i+1)."""
    items = []
    llegado = aqui >= len(paradas) - 1
    for i, p in enumerate(paradas):
        estado = "hecho" if i <= aqui else "pendiente"
        if llegado and i == len(paradas) - 1:
            items.append(f'<li class="hecho llegada"><span>{p}</span><span class="mano">aquí estoy</span></li>')
            continue
        items.append(f'<li class="{estado}"><span>{p}</span></li>')
        if i == aqui and not llegado:
            items.append('<li class="avion" aria-label="Aquí voy ahora"><span class="mano">aquí voy</span></li>')
    return '<ol class="trayecto aparece" aria-label="Ruta del viaje">' + "".join(items) + '</ol>'





def lista(titulo, items):
    lis = "".join(f'<li class="{"hecho" if ok else "pendiente"}">{t}</li>' for ok, t in items)
    return f'<aside class="lista-diario aparece"><span class="mano">{titulo}</span><ul>{lis}</ul></aside>'


def cuerpo_capitulo_1():
    return f"""
<p>Escribo esto con el cinturón abrochado, desde un asiento de un Airbus A380, en algún punto entre Londres y Kuala Lumpur. Si no lo apunto ahora, sé que con los días se me olvidará cómo me siento hoy. Y hoy quiero acordarme de todo.</p>

{trayecto(["Madrid", "Londres", "Kuala Lumpur", "Auckland"], 1)}

<h2>Barajas, terminal 4</h2>
<p>He llegado a Barajas con la maleta envuelta en plástico, la mochila a la espalda y una carpeta con todos los papeles bajo el brazo. En esa carpeta va, más o menos, el último año de mi vida: visados, reservas, copias de todo por si acaso.</p>
{foto("2017-11-05-barajas-maleta", "En la T4 de Barajas con la maleta envuelta en plástico y una carpeta bajo el brazo", "Todo lo que me llevo cabe aquí", vertical=True)}
<p>Antes de pasar el control nos hemos sentado a la mesa mi padre, mi madre y yo. Una última comida juntos, con el ruido del aeropuerto de fondo y esa sensación rara de estar alargando el momento todo lo posible.</p>
{foto("2017-11-05-comida-padres", "Comiendo con mis padres en un restaurante del aeropuerto antes de embarcar", "La última comida con mis padres antes de irme", ancha=True)}
{pareja(("2017-11-05-barajas-madre", "Con mi madre en la T4 de Barajas", "Con mi madre"), ("2017-11-05-barajas-padre", "Con mi padre en la T4 de Barajas", "Con mi padre"))}
<p>Despedirme de ellos ha sido lo más difícil del día. Y no solo por la distancia.</p>

<h2>Por qué me voy</h2>
<p>Los dos últimos años han sido duros. Mi padre está esperando un trasplante de pulmón, y eso lo cambia todo: las prioridades, los planes y la forma de mirar el futuro.</p>
<p>Dejé mi trabajo por lo que pasó con él. La empresa familiar se traspasó y, entre medias, me formé en desarrollo web. Pero llegó un momento en el que necesitaba un cambio de verdad. No un cambio de trabajo, sino de vida.</p>
<p>Irme ahora, con mi padre pendiente de esa llamada, no es una decisión fácil. Pero es la mía.</p>

<h2>Una conversación que no esperaba</h2>
<p>Todo empezó hace unos meses, con una conversación que no esperaba. Alguien me habló de los visados Working Holiday, un permiso para vivir y trabajar durante un año en países como Nueva Zelanda o Australia. Yo ni sabía que existían.</p>
<p>A partir de ahí empecé a buscar todo lo que encontraba en internet. No hay tanta información como me gustaría: algunos blogs, foros y unos cuantos vídeos en YouTube de gente que ya se había lanzado. Con eso fui montando el puzle, pieza a pieza.</p>
<p>La decisión la he tomado yo solo. Me he organizado, me he informado y he conseguido los dos visados, el de Nueva Zelanda y el de Australia. Hoy empiezo a usar el primero.</p>

<h2>La despedida de Madrid</h2>
<p>Ayer tocó despedirse de los amigos en Madrid. Fotos, abrazos y la frase que más he oído estos días: «ya nos contarás». Pues eso pienso hacer. Contarlo todo, aquí.</p>
{foto("2017-11-04-amigos-madrid", "Selfie con cuatro amigos en Madrid la noche antes del viaje", "Con mis amigos en Madrid, la víspera del viaje")}

<h2>Tres vuelos y ninguna vuelta atrás</h2>
<p>El primer vuelo, de Madrid a Londres, ya está hecho. Ahora voy en el A380 hacia Kuala Lumpur y desde allí cogeré el último, hasta Auckland. Más de un día entero metido en aviones para llegar a la otra punta del planeta.</p>
{foto("2017-11-05-a380", "Selfie sonriendo en mi asiento del Airbus A380", "A bordo del A380, rumbo a Kuala Lumpur")}
<p>La foto de arriba del todo me la hice en la puerta H11, justo antes de embarcar. La miro ahora y veo a alguien que no tiene muy claro lo que está haciendo. Es verdad, no lo tengo claro.</p>
<p>Pero si el destino me ha puesto este camino delante, por algo será. Mañana aterrizo en Auckland.</p>
<p class="remate">Y ya no hay vuelta atrás.</p>
"""



def cuerpo_capitulo_2():
    return f"""
<p>Hace justo una semana me despedía de mi familia en Barajas. Aterricé en Auckland el 6 de noviembre, después de más de 29 horas entre aviones y escalas. Llegué desorientado, sin tener muy claro qué estaba haciendo. Pero con una idea fija en la cabeza: si el destino me había traído hasta aquí, por algo sería.</p>

{trayecto(["Madrid", "Londres", "Kuala Lumpur", "Auckland"], 3)}

<h2>Mi casa, de momento</h2>
<p>Desde que llegué duermo en el YMCA, un hostel en pleno centro de Auckland. Es mi campamento base mientras intento poner todo en orden. Y «todo» es bastante: un sitio donde vivir, una escuela y, sobre todo, trabajo.</p>
<p>Esta semana he empezado a visitar pisos compartidos. Es lo primero de la lista. Necesito un sitio al que llamar casa, aunque sea por unos meses, para dejar de vivir con la maleta abierta.</p>

<h2>Iñigo y Growpro</h2>
<p>Una de las mejores cosas de estos días ha sido conocer a Iñigo, de Growpro, una empresa que trae a estudiantes de España y Latinoamérica para aprender inglés y vivir esta misma experiencia.</p>
<p>Cuando acabas de aterrizar en la otra punta del mundo, encontrarte con alguien que habla tu idioma y conoce el terreno se agradece más de lo que parece. La semana que viene vamos a ir juntos a ver posibles escuelas.</p>
{lista("Mi lista de esta semana", [
    (True, "Llegar a Auckland"),
    (True, "Una cama en el YMCA, de momento"),
    (False, "Encontrar piso compartido"),
    (False, "Ver escuelas con Iñigo"),
    (False, "Conseguir trabajo para ahorrar y viajar"),
])}

<h2>Domingo de museo</h2>
<p>Hoy tocaba darse un respiro y conocer un poco la ciudad, así que me he ido al Auckland Museum. Todo el mundo dice que es visita obligada. Y lo es.</p>
{foto("2017-11-12-auckland-museum-fachada", "Fachada del Auckland War Memorial Museum con su gran pradera delante", "El Auckland War Memorial Museum, en lo alto del Domain", ancha=True)}
<p>El edificio está en lo alto del Domain, un parque enorme junto al centro, y desde lejos ya impone: columnas, escalinata y una frase grabada en la fachada que dice que toda la tierra es el sepulcro de los hombres ilustres. No es solo un museo. También es el memorial de guerra de la ciudad, y eso se nota en cuanto entras.</p>

<h2>Waka, tiburones y Spitfires</h2>
<p>Lo primero que me ha atrapado ha sido la parte dedicada a la cultura maorí: tallas de madera pintadas de rojo, figuras con los ojos brillantes y una waka, una canoa de guerra maorí, larguísima y tallada hasta el último centímetro. Cuesta imaginar cuántos remeros hacían falta para moverla.</p>
{foto("2017-11-12-museo-waka", "Canoa de guerra maorí tallada y figuras de madera roja en el Auckland Museum", "Una waka, la canoa de guerra maorí", ancha=True)}
<p>Después, la historia natural. Osos polares, bueyes almizcleros y, colgado del techo, un tiburón blanco con la boca abierta y cicatrices en la piel. No he podido resistirme a hacerme una foto con él. Mi cara lo dice todo.</p>
{pareja(("2017-11-12-museo-tiburon", "Tiburón blanco colgado del techo del museo", "El vecino del techo"), ("2017-11-12-museo-tiburon-selfie", "Selfie con cara de susto junto al tiburón blanco", "Yo, muy tranquilo"))}
<p>Y luego, la guerra. Hay una parte entera dedicada a los conflictos en los que ha luchado Nueva Zelanda, con aviones de la Segunda Guerra Mundial expuestos como si estuvieran a punto de despegar.</p>
{foto("2017-11-12-museo-spitfire", "Avión Spitfire de la Segunda Guerra Mundial expuesto bajo luz azul", "Un Spitfire, listo para despegar")}

<h2>La sala del silencio</h2>
<p>Al final del recorrido hay una sala circular llena de banderas y de coronas de flores. Ayer fue 11 de noviembre, el día en que se recuerda el armisticio de la Primera Guerra Mundial, y supongo que las coronas son de los homenajes de ayer. Es de esos sitios en los que, sin que nadie te lo pida, bajas la voz.</p>
{foto("2017-11-12-museo-memorial", "Sala del memorial con banderas y coronas de flores alrededor de un altar de mármol", "Coronas de flores en el memorial del museo")}

<h2>Primavera en noviembre</h2>
<p>A la salida he paseado un rato por el parque. Árboles enormes, flores por todas partes y un sol que calienta de verdad. Aquí noviembre es primavera, y todavía se me hace raro: en las antípodas todo va al revés.</p>
{foto("2017-11-12-domain-selfie", "Selfie con gafas de sol en un parque verde con flores y un estanque", "Primavera en noviembre, cosas de las antípodas")}
<p>Mañana vuelvo a la lista: pisos, escuela y trabajo. Necesito encontrar trabajo para ahorrar y poder viajar, que al final es en lo que consiste esta aventura.</p>
<p>Pero hoy, por primera vez desde que aterricé, he sentido que empiezo a conocer esta ciudad.</p>
<p class="remate">Esto no ha hecho más que empezar.</p>
"""



def posdata(fecha_txt, contenido):
    return f'<section class="posdata aparece"><span class="mano">P. D. {fecha_txt}</span>{contenido}</section>'


def cuerpo_capitulo_3():
    return f"""
<p>Si el domingo me hubieran dicho que el martes por la noche estaría cenando en mi propia casa, no me lo habría creído. Pues aquí estoy: tengo piso, tengo escuela y esta noche hemos brindado por ello con vino tinto.</p>

<h2>Adiós, YMCA</h2>
<p>Después de una semana viendo pisos compartidos, por fin tengo casa: un piso en el centro de Auckland. Se acabó dormir con la maleta a medio abrir y vivir pendiente de la hora de salida del hostel.</p>
<p>Lo mejor del piso no son las paredes, sino la gente que hay dentro.</p>

<h2>Una casa, cuatro banderas</h2>
<p>Vivo con Anais, una chica mexicana, con un chico de Nueva Zelanda y con otro de Canadá. Cuatro países debajo del mismo techo.</p>
<p>Con un neozelandés y un canadiense en casa, el inglés va a ser obligatorio hasta para pedir la sal. Y con Anais, al menos, tendré con quién desahogarme en español cuando no me salga una palabra.</p>
{foto("2017-11-14-cena-piso", "Selfie en la mesa de la cena de bienvenida con mis compañeros de piso y las luces de la ciudad al fondo", "La cena de bienvenida en el piso nuevo", ancha=True)}
<p>Para estrenar la convivencia hemos hecho una cena de bienvenida: ensalada, una botella de tinto y las luces de la ciudad al otro lado de la ventana. Nada del otro mundo. Y, a la vez, todo un mundo para alguien que hace ocho días aterrizaba sin saber muy bien dónde se metía.</p>

<h2>De vuelta a clase</h2>
<p>La otra gran decisión de estos días: ya tengo escuela. Me he decidido por Worldwide, en el centro de Auckland. Inglés todos los días con gente de medio mundo, que es justo lo que venía buscando.</p>
<p>Y con Growpro la cosa no se queda en los papeles: organizan quedadas y barbacoas para que los recién llegados no se sientan solos. Funciona. Empiezo a tener amigos.</p>

{lista("La lista del domingo, actualizada", [
    (True, "Llegar a Auckland"),
    (True, "Una cama en el YMCA, de momento"),
    (True, "Encontrar piso compartido"),
    (True, "Elegir escuela: Worldwide"),
    (False, "Conseguir trabajo para ahorrar y viajar"),
])}

<p>Cuatro de cinco en ocho días. Nada mal para alguien que llegó desorientado.</p>

{posdata("22 de noviembre de 2017", f"""
<p>Han pasado ocho días desde que escribí todo esto y tenía que volver para añadir algo: la vida aquí empieza a coger ritmo.</p>
{foto("2017-11-clase-worldwide", "Foto de grupo de mi clase en la escuela Worldwide, con compañeros de muchos países", "Mi clase en Worldwide: medio mundo en una sola aula", ancha=True)}
<p>En clase ya tengo compañeros de medio mundo. Entre semana, inglés. Al terminar, planes. Esta noche, por ejemplo, cena y cervezas con amigos. Hace dos semanas no tenía ni casa ni escuela. Hoy tengo gente con la que brindar.</p>
{pareja(("2017-11-22-cena-cervezas", "Brindando con cerveza con dos amigos en una terraza", "Cervezas un miércoles cualquiera"), ("2017-11-barbacoa-growpro", "Foto de grupo en una barbacoa de Growpro en un parque", "Las barbacoas de Growpro"))}
""")}

<p class="remate">Ahora toca lo más difícil: encontrar trabajo.</p>
"""


CUERPOS = {1: cuerpo_capitulo_1, 2: cuerpo_capitulo_2, 3: cuerpo_capitulo_3}


def pagina_articulo(a, prev=None):
    url = f"/blog/{a['slug']}/"
    hf, halt, hpos = a["hero"]
    hero = f"""  <section class="hero hero-pagina hero-articulo">
    <div class="hero-foto">{dimg(hf, halt, sizes="100vw", eager=True, pos=hpos)}</div>
    <div class="wrap hero-inner">
      <div>
        <p class="kicker"><time datetime="{a['fecha']}">{a['fecha_txt']}</time></p>
        <h1>{a['titulo']}</h1>
        <p>{a['lead']}</p>
      </div>
      <p class="pie-foto"><span class="mano">{a['pie_hero'][0]}</span><small>{a['pie_hero'][1]}</small></p>
    </div>
  </section>"""
    i = ARTICULOS.index(a)
    prev = ARTICULOS[i - 1] if i > 0 else None
    nxt = ARTICULOS[i + 1] if i + 1 < len(ARTICULOS) else None
    sig_html = ""
    if nxt:
        sig_html = f"""
      <a class="siguiente aparece" href="/blog/{nxt['slug']}/">
        <span class="mano">Siguiente capítulo</span>
        <h2>{nxt['titulo']}</h2>
        <p>{nxt['resumen']}</p>
        <span class="meta">{nxt['fecha_txt']}. Leer el capítulo {nxt['cap']}</span>
      </a>"""
    elif a.get("teaser"):
        t = a["teaser"]
        sig_html = f"""
      <aside class="siguiente aparece" aria-label="Próximo capítulo">
        <span class="mano">Próximo capítulo</span>
        <h2>{t[0]}</h2>
        <p>{t[1]}</p>
        <span class="meta">Próximamente</span>
      </aside>"""
    prev_html = f'\n          <a class="enlace" href="/blog/{prev["slug"]}/">Capítulo anterior: {prev["titulo"]}</a>' if prev else ""
    body = f"""  <div class="hoja">
    <div class="wrap hoja-contenido">
      <article class="articulo">
        <div class="articulo-meta">
          <span class="chip chip-lago">Capítulo {a['cap']}</span>
          <span class="meta">{a['desde']}</span>
        </div>
        <div class="prosa">
{CUERPOS[a['cap']]()}
        </div>
        <footer class="articulo-pie">{prev_html}
          <a class="enlace" href="/blog/">Volver al blog</a>
          <a class="enlace" href="/working-holiday-visa/">Working Holiday Visa</a>
        </footer>
      </article>{sig_html}
    </div>
  </div>"""
    html = page(url, f"{a['titulo']} | Euforia Viajera", a["desc"], hero, body)
    og_img = f"https://euforiaviajera.es/assets/img/diario/{hf}-1600.webp"
    extra = f"""  <link rel="canonical" href="https://euforiaviajera.es{url}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{a['titulo']}">
  <meta property="og:description" content="{a['desc']}">
  <meta property="og:image" content="{og_img}">
  <meta property="og:url" content="https://euforiaviajera.es{url}">
  <meta property="article:published_time" content="{a['fecha']}">
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"BlogPosting","headline":"{a['titulo']}","datePublished":"{a['fecha']}","image":"{og_img}","inLanguage":"es","mainEntityOfPage":"https://euforiaviajera.es{url}","publisher":{{"@type":"Organization","name":"Euforia Viajera"}}}}</script>
"""
    html = html.replace('  <link rel="preload" href="/assets/fonts/archivo.woff2"', extra + '  <link rel="preload" href="/assets/fonts/archivo.woff2"', 1)
    # el enlace «Blog» del menú se marca como página actual
    html = html.replace('<a href="/blog/">Blog</a>', '<a href="/blog/" aria-current="page">Blog</a>', 1)
    write(f"blog/{a['slug']}/index.html", html)


for a in ARTICULOS:
    pagina_articulo(a)
print("articulos ok")
