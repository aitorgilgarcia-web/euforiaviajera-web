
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
        "teaser": ('Próximo capítulo', 'Por fin, una casa. Y cuatro banderas alrededor de la mesa.'),
    },
    {
        "slug": "una-casa-cuatro-banderas",
        "cap": 3,
        "fecha": "2017-11-13", "fecha_txt": "13 de noviembre de 2017",
        "titulo": "Una casa, cuatro banderas",
        "lead": "Ayer escribía desde un hostel. Hoy escribo desde mi habitación en un piso del centro de Auckland, después de nuestra primera cena juntos: una mexicana, un neozelandés, un canadiense y yo.",
        "desc": "13 de noviembre de 2017: piso nuevo en el centro de Auckland, compañeros de cuatro países, escuela de inglés y los primeros amigos. Capítulo 3 del diario.",
        "resumen": "Piso en el centro, compañeros de cuatro países, escuela elegida y los primeros amigos.",
        "desde": "Escrito en el piso nuevo, Auckland",
        "hero": ("2017-11-14-cena-piso", "Selfie en la cena de bienvenida con mis compañeros de piso", "50% 55%"),
        "pie_hero": ("Cena de bienvenida", "Mi primera noche en el piso"),
        "card": ("2017-11-14-cena-piso", "Cena de bienvenida en el piso nuevo"),
        "teaser": ('Próximo capítulo', 'Un tour por el norte que se nos escapó. Y lo que pasó después.'),
    },
    {
        "slug": "perdimos-el-tour-ganamos-paihia",
        "cap": 4,
        "fecha": "2017-11-14", "fecha_txt": "14 de noviembre de 2017",
        "titulo": "Perdimos el tour, ganamos Paihia",
        "lead": "Hoy teníamos que empezar un tour por el norte de Nueva Zelanda. No llegamos a tiempo. Lo que pasó después no estaba en ningún plan.",
        "desc": "14 de noviembre de 2017: viaje en autobús de Auckland a Paihia, un tour perdido, una tarde en la Bahía de las Islas y una noche improvisada. Capítulo 4 del diario.",
        "resumen": "Un bus al norte, un tour perdido, una tarde en Paihia y una noche improvisada en casa de desconocidos.",
        "desde": "Escrito en casa de unos amigos de Anais, Paihia",
        "hero": ("2017-11-14-paihia-banco", "Sentado en un banco frente a la bahía de Paihia", "65% 55%"),
        "pie_hero": ("Paihia", "Bahía de las Islas"),
        "card": ("2017-11-14-paihia-banco", "Sentado en un banco frente a la bahía de Paihia"),
        "teaser": ("Segundo intento", "Mañana, por fin, el tour por el norte que hoy se nos escapó."),
    },
    {
        "slug": "hasta-el-final-de-nueva-zelanda",
        "cap": 5,
        "fecha": "2017-11-15", "fecha_txt": "15 de noviembre de 2017",
        "titulo": "Hasta el final de Nueva Zelanda",
        "lead": "Segundo intento, y esta vez sí. Hoy he caminado entre kauris gigantes, he llegado al faro del cabo Reinga, he bajado una duna tumbado en una tabla y he pisado una playa que parecía no acabarse nunca.",
        "desc": "15 de noviembre de 2017: tour en autobús desde Paihia al cabo Reinga, con bosque de kauris, el letrero amarillo, sandboard en las dunas y una playa enorme. Capítulo 5 del diario.",
        "resumen": "Kauris gigantes, el faro del cabo Reinga, sandboard en las dunas y una playa sin final.",
        "desde": "Escrito en casa de los amigos de Anais, Paihia",
        "hero": ("2017-11-15-cabo-reinga-acantilado", "Sentado de espaldas en lo alto de un acantilado mirando una bahía con dunas e islas", "55% 60%"),
        "pie_hero": ("Cabo Reinga", "La punta norte"),
        "card": ("2017-11-15-cabo-reinga-acantilado", "De espaldas en lo alto del cabo Reinga mirando el mar"),
        "teaser": ('Próximo capítulo', 'Primera escapada de fin de semana: Rotorua y un volcán en el horizonte.'),
    },
    {
        "slug": "bienvenidos-a-rotovegas",
        "cap": 6,
        "fecha": "2017-11-18", "fecha_txt": "18 de noviembre de 2017",
        "titulo": "Bienvenidos a Rotovegas",
        "lead": "Primera escapada de fin de semana con amigos: góndola y carritos cuesta abajo en Rotorua, un montón de kilómetros de carretera y un atardecer en Waitara con un volcán al fondo. Ese volcán lo subimos mañana.",
        "desc": "18 de noviembre de 2017: escapada a Rotorua con Iñigo, Iñaki y Aitor, carreras cuesta abajo en Skyline y atardecer en Waitara antes de subir el monte Taranaki. Capítulo 6 del diario.",
        "resumen": "Góndola y carritos en Rotorua, carretera hacia la costa oeste y un atardecer en Waitara.",
        "desde": "Escrito en un hostal, en Taranaki",
        "hero": ("2017-11-18-waitara-atardecer", "Dos siluetas junto a un acantilado mirando una puesta de sol naranja sobre el mar", "60% 55%"),
        "pie_hero": ("Waitara", "El atardecer del sábado"),
        "card": ("2017-11-18-waitara-brindis", "Cuatro amigos a contraluz brindando con cervezas en las rocas, con el monte Taranaki al fondo"),
        "teaser": ("Monte Taranaki", "Mañana, a primera hora, subimos al volcán que hoy hemos visto desde la playa."),
    },
    {
        "slug": "hasta-donde-nos-dejo-el-hielo",
        "cap": 7,
        "fecha": "2017-11-19", "fecha_txt": "19 de noviembre de 2017",
        "titulo": "Hasta donde nos dejó el hielo",
        "lead": "Ayer vi el Taranaki desde la playa. Hoy he madrugado, he metido un bocadillo en la mochila y he subido hasta que el hielo nos ha dicho que ya estaba bien. No he llegado a la cima. Y no me importa nada.",
        "desc": "19 de noviembre de 2017: subida al monte Taranaki con amigos, desde el bosque hasta la nieve, por encima de un mar de nubes. Capítulo 7 del diario.",
        "resumen": "Madrugón, bocadillos y una subida al Taranaki hasta donde el hielo nos dejó.",
        "desde": "Escrito al bajar del Taranaki",
        "hero": ("2017-11-19-espalda-nubes", "De espaldas con la mochila mirando un mar de nubes desde la ladera del volcán", "30% 50%"),
        "pie_hero": ("Monte Taranaki", "Por encima de las nubes"),
        "card": ("2017-11-19-sentado-roca", "Sentado en una roca de la ladera del Taranaki mirando las nubes desde arriba"),
        "teaser": ('Próximo capítulo', 'Arena negra, pizzas y un torito blanco con ganas de hacer amigos.'),
    },
    {
        "slug": "arena-negra-y-un-torito-blanco",
        "cap": 8,
        "fecha": "2017-11-26", "fecha_txt": "26 de noviembre de 2017",
        "titulo": "Arena negra y un torito blanco",
        "lead": "Ayer, barbacoa. Hoy, domingo en Bethells con toda la gente de Growpro: acantilados verdes, arena negra y pizzas. Y de vuelta, un desvío que no estaba en ningún plan: una granja de verdad y un torito blanco con muchas ganas de hacer amigos.",
        "desc": "26 de noviembre de 2017: excursión de domingo a la playa de Bethells con el grupo de Growpro, pizzas y visita a una granja con un torito blanco. Capítulo 8 del diario.",
        "resumen": "Domingo en Bethells con Growpro, pizzas y una granja con un torito blanco.",
        "desde": "Escrito en el piso, de vuelta en Auckland",
        "hero": ("2017-11-26-costa-panoramica", "La costa de Bethells desde lo alto: playa de arena oscura, olas y rocas cubiertas de verde", "50% 60%"),
        "pie_hero": ("Bethells", "La costa oeste de Auckland"),
        "card": ("2017-11-26-torito-pradera", "Un torito blanco en una pradera verde con dos amigos mirándolo detrás"),
        "teaser": ('Próximo capítulo', 'Conducir por la izquierda por primera vez. Destino: el Tongariro.'),
    },
    {
        "slug": "por-la-izquierda-hasta-el-tongariro",
        "cap": 9,
        "fecha": "2017-12-09", "fecha_txt": "9 de diciembre de 2017",
        "titulo": "Por la izquierda hasta el Tongariro",
        "lead": "Coche de alquiler, Isa de copiloto y yo conduciendo por primera vez por la izquierda. Esta noche dormimos cerca del Tongariro. Mañana toca cruzarlo a pie: cráteres, niebla y unos lagos de un color que no parece de este planeta.",
        "desc": "9 y 10 de diciembre de 2017: escapada con Isa al Tongariro en coche de alquiler, primera vez conduciendo por la izquierda, noche en un hostel y trekking entre cráteres y lagos esmeralda. Capítulo 9 del diario.",
        "resumen": "Primera vez conduciendo por la izquierda y un trekking entre cráteres y lagos esmeralda.",
        "desde": "Empezado en un hostel, terminado en Auckland",
        "hero": ("2017-12-09-lagos-espalda", "De espaldas con gorra mirando un lago verde esmeralda entre la niebla", "55% 60%"),
        "pie_hero": ("Tongariro", "Los lagos esmeralda"),
        "card": ("2017-12-09-crater-rojo", "Con los brazos abiertos y la gorra en la mano delante del cráter rojo del Tongariro"),
        "teaser": ('Próximo capítulo', 'Dos pruebas, dos restaurantes y dos trabajos el mismo día.'),
    },
    {
        "slug": "dos-trabajos-y-ni-un-dia-libre",
        "cap": 10,
        "fecha": "2017-12-14", "fecha_txt": "14 de diciembre de 2017",
        "titulo": "Dos trabajos y ni un día libre",
        "lead": "El martes me puse a buscar trabajo. Hoy, jueves, he hecho dos pruebas de tres horas en dos restaurantes. Y salgo con dos trabajos. Empieza la parte de la aventura que nadie sube a Instagram.",
        "desc": "14 de diciembre de 2017: fin del mes intensivo de inglés, dos trials en dos días y dos trabajos a la vez en Britomart, Auckland: kitchenhand en Ostro y en el Country Club. Capítulo 10 del diario.",
        "resumen": "Dos trials, dos trabajos en Britomart y tres meses sin días libres para ahorrar y viajar.",
        "desde": "Escrito en el piso, Auckland",
        "hero": ("2017-12-14-ostro-sala", "Sala de un restaurante de noche con mesas de mármol preparadas y las luces del puerto al fondo", "50% 50%"),
        "pie_hero": ("Ostro, Britomart", "Mi primer trabajo en Nueva Zelanda"),
        "card": ("2017-12-14-ostro-sala", "Sala de Ostro de noche con las mesas preparadas y las luces del puerto"),
        "teaser": ('Próximo capítulo', 'Mi primera Navidad lejos de casa. En bañador.'),
    },
    {
        "slug": "navidad-en-banador",
        "cap": 11,
        "fecha": "2017-12-25", "fecha_txt": "25 de diciembre de 2017",
        "titulo": "Navidad en bañador",
        "lead": "Anoche, Nochebuena en la cocina. Hoy, día de Navidad, ferry a Waiheke con María, la comida en la mochila y el primer baño del verano. Mi primera Navidad lejos de casa ha sido en la playa.",
        "desc": "25 de diciembre de 2017: primera Navidad lejos de casa, después de trabajar en Nochebuena. Día en la isla de Waiheke con María: ferry, bahías llenas de veleros, viñedos y baño en el mar. Capítulo 11 del diario.",
        "resumen": "Nochebuena trabajando y el día de Navidad en Waiheke: ferry, veleros, viñedos y baño.",
        "desde": "Escrito en el piso, Auckland, la noche de Navidad",
        "hero": ("2017-12-25-agua-brazos", "Con los brazos en alto dentro del mar en calma, con un islote verde a la derecha", "30% 65%"),
        "pie_hero": ("Waiheke", "El 25 de diciembre"),
        "card": ("2017-12-25-agua-sentado", "Sentado en la orilla dentro del agua, con un islote cubierto de árboles al fondo"),
        "teaser": ('Próximo capítulo', 'Fin de año en Auckland, doce horas antes que mi familia.'),
    },
    {
        "slug": "feliz-ano-doce-horas-antes",
        "cap": 12,
        "fecha": "2017-12-31", "fecha_txt": "31 de diciembre de 2017",
        "titulo": "Feliz año, doce horas antes",
        "lead": "Cena japonesa con María, cuenta atrás en la Sky Tower y fuegos artificiales sobre el puerto. He entrado en 2018 doce horas antes que mi familia. Y mañana, a trabajar.",
        "desc": "31 de diciembre de 2017: Nochevieja en Auckland con María, cena y fuegos artificiales en la Sky Tower, entrando en el año doce horas antes que en España. Después, el cumpleaños y una regata. Capítulo 12 del diario.",
        "resumen": "Nochevieja en Auckland con María, fuegos en la Sky Tower y un año que empieza antes que en España.",
        "desde": "Escrito en el piso, Auckland, ya en 2018",
        "hero": ("2017-12-31-fuegos-sky-tower", "Fuegos artificiales rojos alrededor de la Sky Tower iluminada, con gente mirando desde el puerto", "50% 35%"),
        "pie_hero": ("Auckland", "Medianoche en el puerto"),
        "card": ("2017-12-31-fuegos-sky-tower", "Fuegos artificiales alrededor de la Sky Tower en Nochevieja"),
        "teaser": ('Próximo capítulo', 'Una tienda de campaña comprada por el camino y cuatro días de carretera.'),
    },
    {
        "slug": "cuatro-dias-una-tienda-y-la-carretera",
        "cap": 13,
        "fecha": "2018-02-05", "fecha_txt": "5 de febrero de 2018",
        "titulo": "Cuatro días, una tienda y la carretera",
        "lead": "Isa, Iñigo y yo, un coche y cuatro días por delante. Ni reservas ni plan cerrado: compramos la tienda de campaña por el camino. Destino, el lago Taupo y la costa este de la Isla Norte.",
        "desc": "5 de febrero de 2018: road trip de cuatro días con Isa e Iñigo por el lago Taupo y la costa este de la Isla Norte, durmiendo en una tienda comprada por el camino. Capítulo 13 del diario.",
        "resumen": "Road trip de cuatro días con Isa e Iñigo: tienda de campaña, lago Taupo y costa este.",
        "desde": "Empezado en la tienda, terminado en Auckland",
        "hero": ("2018-02-05-roadtrip-caballos-costa", "Dos caballos en un prado verde junto a una cala de agua turquesa", "50% 55%"),
        "pie_hero": ("Costa este", "Isla Norte"),
        "card": ("2018-02-05-roadtrip-salto-carretera", "Saltando con brazos y piernas abiertos en medio de una carretera entre pinos"),
        "teaser": ('Próximo capítulo', 'Un duatlón junto al mar. Y yo, de animador.'),
    },
    {
        "slug": "hoy-me-toca-animar",
        "cap": 14,
        "fecha": "2018-02-18", "fecha_txt": "18 de febrero de 2018",
        "titulo": "Hoy me toca animar",
        "lead": "Domingo de madrugón, pero esta vez no para trabajar. Iñigo e Isa corrían un duatlón junto al mar y yo me he apuntado al papel más cómodo: cámara en mano, gafas de sol y a gritar sus nombres.",
        "desc": "18 de febrero de 2018: domingo de duatlón en Auckland, acompañando a Iñigo e Isa en su carrera junto al mar, con boxes, bicis y triatletas. Capítulo 14 del diario.",
        "resumen": "Un domingo de duatlón junto al mar: Iñigo e Isa compiten y yo animo desde la valla.",
        "desde": "Escrito en el piso, Auckland",
        "hero": ("2018-02-18-transicion", "Zona de boxes llena de bicis junto al mar, con banderas y gente preparándose", "50% 60%"),
        "pie_hero": ("Auckland", "Domingo de carrera"),
        "card": ("2018-02-18-inigo-meta", "Iñigo corriendo hacia la meta por un pasillo de césped con vallas"),
        "teaser": ('Próximo capítulo', 'Cinco amigos y tres noches en la costa de Taranaki.'),
    },
    {
        "slug": "tres-noches-en-new-plymouth",
        "cap": 15,
        "fecha": "2018-02-24", "fecha_txt": "Febrero de 2018",
        "titulo": "Tres noches en New Plymouth",
        "lead": "Cinco amigos, tres noches y la costa de Taranaki por delante. Barbacoa, olas que rompen sobre piedras negras, tortitas para desayunar y un curry para despedirnos.",
        "desc": "Febrero de 2018: tres noches en New Plymouth con Iñigo, Chignas, Aroa y María, entre barbacoas, olas de surf, desayunos largos y cenas con amigos. Capítulo 15 del diario.",
        "resumen": "Tres noches en New Plymouth con amigos: barbacoa, olas, tortitas y curry.",
        "desde": "Empezado en New Plymouth, terminado en Auckland",
        "hero": ("2018-02-newplymouth-mirando-olas", "De espaldas en la hierba mirando las olas que rompen sobre una playa de piedras negras", "30% 55%"),
        "pie_hero": ("New Plymouth", "Costa de Taranaki"),
        "card": ("2018-02-newplymouth-grupo-troncos", "Tres amigos haciendo equilibrios sobre troncos junto al mar"),
        "teaser": ('Próximo capítulo', 'Se acabaron las cocinas. Empieza la isla Sur.'),
    },
    {
        "slug": "adios-auckland-hola-isla-sur",
        "cap": 16,
        "fecha": "2018-03-21", "fecha_txt": "21 de marzo de 2018",
        "titulo": "Adiós, Auckland. Hola, isla Sur",
        "lead": "Se acabaron las cocinas. Iñigo me ha llevado al aeropuerto después de desayunar, he volado a Christchurch y me espera un coche de alquiler. Empieza el viaje para el que llevo meses ahorrando.",
        "desc": "21 y 22 de marzo de 2018: despedida de Auckland, vuelo a Christchurch, reencuentro con Anais y dos días recorriendo la ciudad, entre jardines, una catedral herida y un museo lleno de sorpresas. Capítulo 16 del diario.",
        "resumen": "Último adiós a Auckland, vuelo a Christchurch y dos días recorriendo la ciudad.",
        "desde": "Escrito en Christchurch",
        "hero": ("2018-03-21-rio-avon", "El río Avon entre césped verde, un sauce llorón y un puente de piedra al fondo", "50% 60%"),
        "pie_hero": ("Christchurch", "El río Avon"),
        "card": ("2018-03-21-catedral", "La catedral de Christchurch con una parte derrumbada y estructuras metálicas que la sostienen"),
        "teaser": ("Oamaru", "Primera parada de la ruta por la isla Sur."),
    },
    {
        "slug": "oamaru-donde-empece-a-enamorarme",
        "cap": 17,
        "fecha": "2018-03-22", "fecha_txt": "22 de marzo de 2018",
        "titulo": "Oamaru, donde empecé a enamorarme",
        "lead": "Primera etapa por carretera en la isla Sur: un faro en Timaru y, al final del día, Oamaru. Un pueblo de piedra blanca junto a un mar gris y revuelto. No sé explicarlo, pero aquí he sentido paz.",
        "desc": "22 de marzo de 2018: carretera de Christchurch a Oamaru con parada en el faro de Timaru. Bahía con barcos, piedra blanca, steampunk y la sensación de empezar a enamorarse de Nueva Zelanda. Capítulo 17 del diario.",
        "resumen": "Faro en Timaru, piedra blanca y mar revuelto en Oamaru: aquí empecé a enamorarme de Nueva Zelanda.",
        "desde": "Escrito en un hostal de Oamaru",
        "hero": ("2018-03-22-rocas-sentado", "Sentado en una roca junto al mar revuelto, con algas rojas en la orilla y el cielo gris", "60% 55%"),
        "pie_hero": ("Oamaru", "Mar gris, paz"),
        "card": ("2018-03-22-bahia-espalda", "De espaldas mirando la bahía de Oamaru con barcos fondeados y una colina"),
        "teaser": ('Próximo capítulo', 'Una plaza libre en la Kepler Track. Y no me lo pienso.'),
    },
    {
        "slug": "kepler-track-primer-dia",
        "cap": 18,
        "fecha": "2018-03-24", "fecha_txt": "24 de marzo de 2018",
        "titulo": "Kepler Track: cambio de planes",
        "lead": "Quedaba una plaza en la Kepler Track y no me lo he pensado. Mochila nueva, comida para cuatro días y por delante tres noches en refugios de montaña, en pleno Fiordland. Hoy, la primera subida.",
        "desc": "24 de marzo de 2018: primer día de la Kepler Track en Fiordland. Salida junto al lago Te Anau, playa entre bosque, subida por encima del bosque y primera noche en un refugio con vistas a los fiordos. Capítulo 18 del diario.",
        "resumen": "Una plaza libre, una mochila nueva y el primer día de la Kepler Track en Fiordland.",
        "desde": "Escrito en el primer refugio de la Kepler Track",
        "hero": ("2018-03-24-kepler-mirador-te-anau", "De espaldas con mochila mirando desde lo alto el lago Te Anau, el pueblo y las montañas nevadas", "40% 55%"),
        "pie_hero": ("Kepler Track", "Fiordland"),
        "card": ("2018-03-24-kepler-refugio", "Refugio de montaña sobre una ladera dorada con montañas nevadas y un lago abajo"),
        "teaser": ("Kepler Track, segundo día", "Por las crestas, entre nubes, hacia el siguiente refugio."),
    },    {
        "slug": "kepler-track-de-la-cresta-al-bosque",
        "cap": 19,
        "fecha": "2018-03-25", "fecha_txt": "25 de marzo de 2018",
        "titulo": "De la cresta al bosque encantado",
        "lead": "Segundo día en la Kepler Track. Por la mañana, caminando por encima de las nubes. Por la tarde, bajando a un bosque de musgo, ríos transparentes y una cascada al final del camino. Esta noche, otro refugio.",
        "desc": "25 de marzo de 2018: segundo día de la Kepler Track. Cresta entre nubes, descenso a un valle de bosque de musgo, ríos cristalinos y una cascada antes del segundo refugio. Capítulo 19 del diario.",
        "resumen": "Cresta entre nubes, bajada al bosque de musgo y una cascada antes del segundo refugio.",
        "desde": "Escrito en el segundo refugio de la Kepler Track",
        "hero": ("2018-03-25-kepler-valle-nubes", "Valle en forma de V entre montañas con nubes bajas flotando sobre el bosque", "50% 60%"),
        "pie_hero": ("Kepler Track", "Segundo día"),
        "card": ("2018-03-25-kepler-cascada", "Con los puños en alto sobre rocas con musgo delante de una cascada"),
        "teaser": ("Kepler Track, tercer día", "Más bosque, más río y un paso más cerca del final."),
    },    {
        "slug": "kepler-track-la-orilla-del-lago",
        "cap": 20,
        "fecha": "2018-03-26", "fecha_txt": "26 de marzo de 2018",
        "titulo": "La orilla del lago",
        "lead": "Tercer día en la Kepler Track. Un bosque con el suelo forrado de musgo, setas de colores imposibles y, al final, una playa de lago para mí solo. Última noche en un refugio antes del tramo final.",
        "desc": "26 de marzo de 2018: tercer día de la Kepler Track. Bosque de musgo, setas de colores y la orilla del lago Manapouri bajo un cielo de tormenta, antes de la última noche en refugio. Capítulo 20 del diario.",
        "resumen": "Bosque de musgo, setas de colores y una tarde entera a la orilla del lago antes de la última noche.",
        "desde": "Escrito en el último refugio de la Kepler Track",
        "hero": ("2018-03-26-kepler-rayos-espalda", "De espaldas sentado en un tronco a la orilla del lago, con rayos de sol entre nubes sobre las montañas", "35% 55%"),
        "pie_hero": ("Kepler Track", "Tercer día"),
        "card": ("2018-03-26-kepler-tronco-perfil", "Sentado en un tronco a la orilla del lago con montañas y nubes detrás"),
        "teaser": ('Próximo capítulo', 'Kepler terminada. Otra vez al volante, rumbo al sur.'),
    },    {
        "slug": "rumbo-al-sur-hasta-riverton",
        "cap": 21,
        "fecha": "2018-03-28", "fecha_txt": "28 de marzo de 2018",
        "titulo": "Rumbo al sur, hasta Riverton",
        "lead": "Kepler Track terminada. Hoy, de nuevo al volante: carreteras vacías, un poste amarillo frente a un mar revuelto, una isla a la que se llega andando y un pueblo de pescadores en el que he cenado de maravilla.",
        "desc": "28 de marzo de 2018: carretera de Te Anau a Riverton por la costa sur, con parada en Te Waewae Bay y Monkey Island, muelles de madera y una buena cena en Riverton. Capítulo 21 del diario.",
        "resumen": "De Te Anau a Riverton por la costa sur: Te Waewae Bay, Monkey Island y un pueblo de pescadores.",
        "desde": "Escrito en Riverton",
        "hero": ("2018-03-28-riverton-pantalan-yo", "Sentado al final de un pantalán de madera mirando la bahía de Riverton con barcos y casas", "60% 55%"),
        "pie_hero": ("Riverton", "La costa sur"),
        "card": ("2018-03-28-monkey-island-yo", "En la playa de arena con Monkey Island detrás bajo un cielo gris"),
        "teaser": ('Próximo capítulo', 'Pingüinos al atardecer y mi primera noche dentro del coche.'),
    },    {
        "slug": "del-faro-al-maletero",
        "cap": 22,
        "fecha": "2018-03-29", "fecha_txt": "29 de marzo de 2018",
        "titulo": "Del faro al maletero",
        "lead": "Una torre de ladrillo, el poste amarillo del fin de la carretera, un faro blanco y pingüinos al atardecer. Y para terminar, mi primera noche durmiendo dentro del coche. No será la última.",
        "desc": "29 de marzo de 2018: Invercargill, el poste de Bluff, el faro de Waipapa Point y pingüinos en Curio Bay, con la primera noche durmiendo en el coche. Capítulo 22 del diario.",
        "resumen": "Invercargill, Bluff, el faro de Waipapa Point, pingüinos en Curio Bay y la primera noche en el coche.",
        "desde": "Escrito dentro del coche, en Curio Bay",
        "hero": ("2018-03-29-bluff-letrero-yo", "Junto al poste amarillo de Bluff con flechas a medio mundo y la costa verde detrás", "60% 50%"),
        "pie_hero": ("Bluff", "El final de la carretera"),
        "card": ("2018-03-29-waipapa-faro-yo", "Delante del faro blanco de Waipapa Point con la puerta roja"),
        "teaser": ("Próxima parada", "La costa de los Catlins, con el coche como casa."),
    },    {
        "slug": "los-catlins-camino-de-dunedin",
        "cap": 23,
        "fecha": "2018-03-30", "fecha_txt": "30 de marzo de 2018",
        "titulo": "Los Catlins, camino de Dunedin",
        "lead": "Una bahía en forma de media luna, una caravana llena de inventos imposibles, un león marino paseando por la playa y un faro sobre rocas que parecen pepitas de oro. Así se cruzan los Catlins.",
        "desc": "30 de marzo de 2018: ruta por los Catlins hacia Dunedin, con el mirador de Florence Hill, The Lost Gypsy Gallery, leones marinos en Kaka Point, el faro de Nugget Point y el lago Waihola. Capítulo 23 del diario.",
        "resumen": "Florence Hill, la caravana de los inventos, leones marinos, el faro de Nugget Point y el lago Waihola.",
        "desde": "Escrito camino de Dunedin",
        "hero": ("2018-03-30-nugget-faro", "El faro blanco de Nugget Point en lo alto de un cabo con islotes de roca en el mar azul", "40% 50%"),
        "pie_hero": ("Nugget Point", "Los Catlins"),
        "card": ("2018-03-30-kaka-leon", "Un león marino caminando por una playa de arena con algas y el mar detrás"),
        "teaser": ("Dunedin", "La ciudad escocesa del sur."),
    },    {
        "slug": "dunedin-la-edimburgo-del-sur",
        "cap": 24,
        "fecha": "2018-03-31", "fecha_txt": "31 de marzo de 2018",
        "titulo": "Dunedin, la Edimburgo del sur",
        "lead": "Desayuno de verdad, una estación de tren que parece un palacio, la calle más empinada que he pisado nunca y, por la tarde, acantilados de arenisca, un arco sobre el mar y focas tomando el sol. Un día completo en Dunedin.",
        "desc": "31 de marzo de 2018: día completo en Dunedin, con la estación de tren, la catedral, Baldwin Street, los acantilados de Tunnel Beach y focas en la península de Otago. Capítulo 24 del diario.",
        "resumen": "La estación de tren, Baldwin Street, los acantilados de Tunnel Beach y focas en la península.",
        "desde": "Escrito en Dunedin",
        "hero": ("2018-03-31-tunnel-arco", "Un cabo de arenisca con un arco sobre el mar turquesa revuelto, visto desde lo alto", "35% 55%"),
        "pie_hero": ("Dunedin", "Acantilados del sur"),
        "card": ("2018-03-31-estacion-yo", "Delante de la estación de tren de Dunedin, un edificio de piedra oscura y blanca con torres"),
        "teaser": ('Próximo capítulo', 'Queenstown, sin una cama libre en toda la ciudad.'),
    },    {
        "slug": "queenstown-sin-sitio-para-dormir",
        "cap": 25,
        "fecha": "2018-04-01", "fecha_txt": "1 de abril de 2018",
        "titulo": "Queenstown, sin sitio para dormir",
        "lead": "Llegué a Queenstown un día antes de lo previsto y la ciudad estaba llena. Ni una cama libre. Acabé pagando una parcela de caravana para dormir en el coche. Hoy, a cambio, el lago, las montañas y un vapor centenario.",
        "desc": "31 de marzo y 1 de abril de 2018: llegada a Queenstown con la ciudad completa, noche en el coche en una parcela de camping y un día recorriendo el lago Wakatipu y sus miradores. Capítulo 25 del diario.",
        "resumen": "Ciudad llena, una noche cara en el coche y un día entre el lago Wakatipu y las montañas.",
        "desde": "Escrito en Queenstown",
        "hero": ("2018-04-01-queenstown-mirador", "Vista desde lo alto del lago Wakatipu con una península verde y la cordillera de los Remarkables", "50% 60%"),
        "pie_hero": ("Queenstown", "Lago Wakatipu"),
        "card": ("2018-04-01-queenstown-arbol-lago", "Apoyado en un árbol a la orilla del lago Wakatipu con el pueblo detrás"),
        "teaser": ('Próximo capítulo', 'Un puente, una cuerda y 43 metros de caída.'),
    },    {
        "slug": "43-metros-sobre-el-kawarau",
        "cap": 26,
        "fecha": "2018-04-02", "fecha_txt": "2 de abril de 2018",
        "titulo": "43 metros sobre el Kawarau",
        "lead": "Un puente de hierro sobre un río turquesa, una cuerda atada a los tobillos y tres segundos en los que no piensas en nada. Hoy he saltado desde el Kawarau Bridge, el primer puenting comercial del mundo.",
        "desc": "2 de abril de 2018: salto de puenting desde el Kawarau Bridge, cerca de Queenstown, 43 metros sobre el río Kawarau. Con el vídeo del salto. Capítulo 26 del diario.",
        "resumen": "Salto de puenting desde el Kawarau Bridge: 43 metros sobre un río turquesa. Con vídeo.",
        "desde": "Escrito en Queenstown, todavía con las piernas temblando",
        "hero": ("2018-04-02-bungy-plataforma", "En la plataforma del puente con los brazos abiertos y el río turquesa abajo", "55% 55%"),
        "pie_hero": ("Kawarau Bridge", "43 metros"),
        "card": ("2018-04-02-bungy-caida", "Cayendo cabeza abajo atado a la cuerda sobre el río turquesa"),
        "teaser": ('Próximo capítulo', 'La subida más dura y la vista más famosa de Nueva Zelanda.'),
    },    {
        "slug": "roys-peak-la-montana-del-lago",
        "cap": 27,
        "fecha": "2018-04-03", "fecha_txt": "3 de abril de 2018",
        "titulo": "Roys Peak, la montaña del lago",
        "lead": "Horas de subida en zigzag entre ovejas, el sol de frente y el lago Wanaka haciéndose cada vez más grande. Arriba, la vista más famosa de Nueva Zelanda. Y me la he ganado paso a paso.",
        "desc": "3 de abril de 2018: subida al Roys Peak, en Wanaka, entre praderas y ovejas, hasta el mirador de la cresta y la cumbre con vistas al lago Wanaka y a los Alpes del Sur. Capítulo 27 del diario.",
        "resumen": "Subida al Roys Peak: zigzag entre ovejas, el mirador de la cresta y el lago Wanaka a los pies.",
        "desde": "Escrito en Wanaka, con las piernas destrozadas",
        "hero": ("2018-04-03-roys-cumbre-cresta", "La cresta del Roys Peak bajando hacia el lago Wanaka, con islas y montañas al fondo", "50% 65%"),
        "pie_hero": ("Roys Peak", "Lago Wanaka"),
        "card": ("2018-04-03-roys-cumbre-yo", "Agachado en la cumbre con camiseta de New Zealand y el lago Wanaka detrás"),
        "teaser": ('Próximo capítulo', 'Un glaciar azul en mitad de la selva.'),
    },    {
        "slug": "franz-josef-un-glaciar-entre-la-selva",
        "cap": 28,
        "fecha": "2018-04-04", "fecha_txt": "4 de abril de 2018",
        "titulo": "Franz Josef, un glaciar entre la selva",
        "lead": "Cruzar los Alpes del Sur hasta la costa oeste, caminar por un valle de piedra hasta un río de hielo azul que baja de las montañas y terminar el día metido en agua caliente, rodeado de helechos.",
        "desc": "4 de abril de 2018: de Wanaka a la costa oeste, por el lago Hawea, hasta el glaciar Franz Josef. Valle de piedra, ríos glaciares, cascadas y piscinas termales entre helechos. Capítulo 28 del diario.",
        "resumen": "Lago Hawea, el valle del glaciar Franz Josef, ríos de agua gris y termas entre helechos.",
        "desde": "Escrito en Franz Josef",
        "hero": ("2018-04-04-fj-glaciar-amplio", "El glaciar Franz Josef bajando entre paredes de roca oscura con cascadas, hasta un valle de piedras y un río", "50% 40%"),
        "pie_hero": ("Franz Josef", "Costa oeste"),
        "card": ("2018-04-04-fj-glaciar-yo", "Sonriendo delante del glaciar Franz Josef en el valle de piedras"),
        "teaser": ('Próximo capítulo', 'Una vieja mina que se está tragando el bosque.'),
    },    {
        "slug": "greymouth-y-la-mina-de-brunner",
        "cap": 29,
        "fecha": "2018-04-05", "fecha_txt": "5 de abril de 2018",
        "titulo": "Greymouth y la mina de Brunner",
        "lead": "Un día tranquilo en la costa oeste. Hornos de ladrillo comidos por el bosque, raíles oxidados y un vagón de carbón en mitad del verde. Y por la noche, un salón de hostal lleno de banderas y mapas.",
        "desc": "5 de abril de 2018: Greymouth y las ruinas de la antigua mina de carbón de Brunner, con hornos de coque, vías oxidadas y maquinaria entre el bosque, y noche en un hostal lleno de banderas. Capítulo 29 del diario.",
        "resumen": "Las ruinas de la mina de Brunner, raíles oxidados y un hostal con el mundo en las paredes.",
        "desde": "Escrito en un hostal de Greymouth",
        "hero": ("2018-04-05-greymouth-hornos", "Hornos de ladrillo en ruinas bajo una gran cubierta de madera y metal, con bosque al fondo", "50% 60%"),
        "pie_hero": ("Brunner", "Cerca de Greymouth"),
        "card": ("2018-04-05-greymouth-vagon", "Sentado en un vagón antiguo de carbón sobre raíles oxidados, con el bosque detrás"),
        "teaser": ('Próximo capítulo', 'Un día entero de carretera hasta una playa dorada.'),
    },    {
        "slug": "camino-de-marahau",
        "cap": 30,
        "fecha": "2018-04-06", "fecha_txt": "6 de abril de 2018",
        "titulo": "Camino de Marahau",
        "lead": "Un día entero de carretera hacia el norte: un río ancho entre montañas de bosque, praderas con ovejas bajo un cielo sin una nube y, al final, una playa de arena dorada con barcos fondeados.",
        "desc": "6 de abril de 2018: de la costa oeste hacia el norte de la isla Sur, siguiendo un río entre montañas de bosque y praderas, hasta Marahau y sus playas de arena dorada. Capítulo 30 del diario.",
        "resumen": "Carretera hacia el norte: un río entre montañas, praderas y una playa dorada al final del día.",
        "desde": "Escrito en Marahau",
        "hero": ("2018-04-06-marahau-playa", "Playa de arena dorada con agua azul en calma, barcos fondeados e islotes cubiertos de árboles", "50% 55%"),
        "pie_hero": ("Marahau", "El norte de la isla Sur"),
        "card": ("2018-04-06-marahau-rio-yo", "Agachado en la hierba junto a un río ancho entre montañas cubiertas de bosque"),
        "teaser": ('Próximo capítulo', 'Un día sin hacer absolutamente nada.'),
    },    {
        "slug": "nelson-un-dia-sin-hacer-nada",
        "cap": 31,
        "fecha": "2018-04-07", "fecha_txt": "7 de abril de 2018",
        "titulo": "Nelson, un día sin hacer nada",
        "lead": "Después de semanas encadenando carreteras, montañas y glaciares, el cuerpo me ha pedido parar. Una noche en Nelson y una mañana entera en la playa, sin alarma, sin ruta y sin ninguna prisa.",
        "desc": "7 y 8 de abril de 2018: noche en Nelson y una mañana de descanso en la playa, con arena clara, montañas al otro lado de la bahía y nada que hacer. Capítulo 31 del diario.",
        "resumen": "Una noche en Nelson y una mañana de playa para descansar después de semanas de ruta.",
        "desde": "Escrito en Nelson",
        "hero": ("2018-04-07-nelson-playa-nubes", "Playa de arena clara con gente a lo lejos en la orilla, mar verde y montañas bajo grandes nubes blancas", "50% 60%"),
        "pie_hero": ("Nelson", "Día de descanso"),
        "card": ("2018-04-07-nelson-playa-casas", "Playa larga de arena clara con casas blancas en la colina y el mar a la izquierda"),
        "teaser": ('Próximo capítulo', 'Viñedos, otoño y una copa de vino.'),
    },    {
        "slug": "blenheim-entre-vinedos",
        "cap": 32,
        "fecha": "2018-04-08", "fecha_txt": "8 de abril de 2018",
        "titulo": "Blenheim, entre viñedos",
        "lead": "Marlborough, la tierra del vino de Nueva Zelanda. Filas de viñas hasta donde alcanza la vista, una bodega cubierta de hojas rojas de otoño y una copa en la mano. Un plan muy distinto a escalar montañas.",
        "desc": "8 de abril de 2018: tarde en Blenheim, en la región vinícola de Marlborough, entre bodegas, catas y viñedos en pleno otoño. Capítulo 32 del diario.",
        "resumen": "Marlborough en otoño: bodegas, catas y viñedos alrededor de Blenheim.",
        "desde": "Escrito en Blenheim",
        "hero": ("2018-04-08-blenheim-wither-hills", "Junto a una barrica con una copa de vino delante del cartel de Wither Hills cubierto de hojas de otoño", "55% 50%"),
        "pie_hero": ("Blenheim", "Marlborough"),
        "card": ("2018-04-08-blenheim-vinedo-yo", "Caminando junto a una fila de viñas en un césped verde"),
        "teaser": ('Próximo capítulo', 'Un ferry, un temporal y cuatro días atrapado.'),
    },    {
        "slug": "atrapado-en-picton",
        "cap": 33,
        "fecha": "2018-04-09", "fecha_txt": "9 de abril de 2018",
        "titulo": "Atrapado en Picton",
        "lead": "Devolví el coche, conseguí otro gratis para llevarlo hasta Picton y tenía billete de ferry para el día siguiente. Pero llegó el temporal y el mar dijo que no. Cuatro días esperando, y un cruce que acabó en mareo.",
        "desc": "Del 9 al 13 de abril de 2018: devolución del coche en Christchurch, un coche de traslado gratis hasta Picton, varios días atrapado por el temporal y el ferry por los Marlborough Sounds hasta Wellington. Capítulo 33 del diario.",
        "resumen": "Un coche de traslado gratis, cuatro días atrapado por el temporal y el ferry a Wellington.",
        "desde": "Empezado en Picton, terminado en Wellington",
        "hero": ("2018-04-13-ferry-cubierta-yo", "En la cubierta del ferry con gorra, apoyado en la barandilla junto a un salvavidas naranja, con colinas verdes y el mar azul detrás", "45% 50%"),
        "pie_hero": ("Estrecho de Cook", "Rumbo a la isla Norte"),
        "card": ("2018-04-13-ferry-sounds-barca", "Una barca cruzando un brazo de mar azul entre colinas de bosque"),
        "teaser": ('Próximo capítulo', 'Cinco meses aquí y todavía no había visto un kiwi.'),
    },    {
        "slug": "por-fin-un-kiwi",
        "cap": 34,
        "fecha": "2018-04-13", "fecha_txt": "13 de abril de 2018",
        "titulo": "Por fin, un kiwi",
        "lead": "Cinco meses en Nueva Zelanda y todavía no había visto su animal más famoso. Esta tarde, recién bajado del ferry y aún mareado, he ido al zoo de Wellington. Y allí estaba, en la penumbra: un kiwi.",
        "desc": "13 de abril de 2018: tarde en el zoo de Wellington, con el primer kiwi del viaje, un kea, nutrias, un panda rojo, jirafas, un león y animales de medio mundo. Capítulo 34 del diario.",
        "resumen": "Tarde en el zoo de Wellington: el primer kiwi del viaje, un kea y animales de medio mundo.",
        "desde": "Escrito en Wellington",
        "hero": ("2018-04-13-zoo-panda-rojo", "Un panda rojo caminando sobre la hierba entre piedras", "50% 55%"),
        "pie_hero": ("Wellington", "El zoo"),
        "card": ("2018-04-13-zoo-nutrias", "Un grupo de nutrias jugando junto a un tronco y un estanque"),
        "teaser": ('Próximo capítulo', 'Wellington a pie, una alarma a medianoche y vuelta a Auckland.'),
    },    {
        "slug": "wellington-y-vuelta-a-empezar",
        "cap": 35,
        "fecha": "2018-04-14", "fecha_txt": "14 de abril de 2018",
        "titulo": "Wellington, y vuelta a empezar",
        "lead": "Un día entero en la capital: el Parlamento por dentro, un museo que me dejó tocado y una alarma de incendios a medianoche. Después, carretera hasta Rotorua y, por fin, Auckland. Donde empezó todo.",
        "desc": "14 a 16 de abril de 2018: Wellington, el Parlamento y la exposición de Gallipoli en el museo Te Papa, una alarma de incendios en el hostel, noche en Rotorua y regreso a Auckland, al YMCA. Capítulo 35 del diario.",
        "resumen": "Wellington y Te Papa, una alarma a medianoche y la vuelta a Auckland para empezar de nuevo.",
        "desde": "Empezado en Wellington, terminado en el YMCA de Auckland",
        "hero": ("2018-04-14-wellington-puerto", "El puerto de Wellington visto desde lo alto, con muelles, una grúa antigua y edificios junto a una colina verde", "50% 60%"),
        "pie_hero": ("Wellington", "La capital"),
        "card": ("2018-04-14-wellington-beehive", "Apoyado en el pedestal de una estatua delante del Beehive, el edificio circular del Parlamento"),
        "teaser": ('Próximo capítulo', 'Auckland, segunda parte. Y mi primera ola.'),
    },    {
        "slug": "mi-primera-ola-en-piha",
        "cap": 36,
        "fecha": "2018-05-06", "fecha_txt": "6 de mayo de 2018",
        "titulo": "Mi primera ola en Piha",
        "lead": "Tres semanas de vuelta en Auckland: una casa impecable con un casero muy raro, un trabajo en un concesionario y una hora de atasco cada mañana. Pero los domingos son míos. Y hoy, por primera vez en mi vida, me he subido a una tabla de surf.",
        "desc": "6 de mayo de 2018: de vuelta en Auckland, una habitación en una casa compartida, trabajo de yard hand en un concesionario Mazda y un domingo de surf en Piha, la primera vez sobre una tabla. Capítulo 36 del diario.",
        "resumen": "Casa nueva, trabajo nuevo y un domingo en Piha: mi primera vez sobre una tabla de surf.",
        "desde": "Escrito en Auckland, con sal todavía en el pelo",
        "hero": ("2018-05-06-piha-mirando-el-mar", "Dos surfistas de espaldas con traje de neopreno mirando las olas en Piha", "50% 35%"),
        "pie_hero": ("Piha", "Antes de entrar"),
        "card": ("2018-05-06-piha-sonrisa", "Sonriendo con traje de neopreno negro y una tabla blanca bajo el brazo en la orilla de Piha"),
        "teaser": ("Próximo capítulo", "Taupo, desde el cielo."),
    },
    {
        "slug": "saltar-sobre-el-lago-taupo",
        "cap": 37,
        "fecha": "2018-05-26", "fecha_txt": "26 de mayo de 2018",
        "titulo": "Saltar sobre el lago Taupo",
        "lead": "Después del puenting en Queenstown me quedaba una cuenta pendiente: tirarme de un avión. Hoy, sábado, en Taupo, con el lago más grande de Nueva Zelanda debajo, se ha abierto la puerta. Y he saltado.",
        "desc": "26 de mayo de 2018: salto en paracaídas en tándem en Taupo, con el lago Taupo a los pies. La avioneta, la puerta, la caída libre, el paracaídas y el aterrizaje, con el vídeo completo. Capítulo 37 del diario.",
        "resumen": "Salto en paracaídas en tándem sobre el lago Taupo, con el vídeo completo.",
        "desde": "Escrito en Taupo, con los pies otra vez en el suelo",
        "hero": ("2018-05-26-taupo-bajo-la-vela", "Sonriendo bajo el paracaídas en tándem, con el lago Taupo y el cielo azul detrás", "50% 40%"),
        "pie_hero": ("Taupo", "Bajo la vela"),
        "card": ("2018-05-26-taupo-pulgar-arriba", "Selfie en la avioneta con el instructor, casco y traje rojo, levantando el pulgar antes de saltar"),
        "teaser": ("Próximo capítulo", "Una noche de rugby en Eden Park."),
    },
    {
        "slug": "una-noche-con-los-all-blacks",
        "cap": 38,
        "fecha": "2018-06-09", "fecha_txt": "9 de junio de 2018",
        "titulo": "Una noche con los All Blacks",
        "lead": "Si vives en Nueva Zelanda, hay una misa a la que tienes que ir al menos una vez: un partido de los All Blacks en Eden Park. Hoy tocaba Francia. Helechos pintados en la cara, frío de junio y 45.000 personas en silencio delante de la haka.",
        "desc": "9 de junio de 2018: All Blacks contra Francia en Eden Park, Auckland. La haka, una primera parte con Francia por delante y una segunda en la que los All Blacks ganaron 52-11. Capítulo 38 del diario.",
        "resumen": "All Blacks contra Francia en Eden Park: la haka, el frío y un 52-11.",
        "desde": "Escrito en Auckland, todavía con el helecho pintado en la cara",
        "hero": ("2018-06-09-allblacks-estadio", "Con gorra negra y la cara pintada en la grada de Eden Park iluminado de noche, con los jugadores calentando en el césped", "50% 55%"),
        "pie_hero": ("Eden Park", "All Blacks contra Francia"),
        "card": ("2018-06-09-allblacks-estatua", "Imitando el salto de la estatua de bronce de Michael Jones junto al cartel de Eden Park"),
        "teaser": ("Próximo capítulo", "El último viaje empieza bajo tierra."),
    },
    {
        "slug": "el-ultimo-viaje-empieza-en-waitomo",
        "cap": 39,
        "fecha": "2018-07-07", "fecha_txt": "7 de julio de 2018",
        "titulo": "El último viaje empieza en Waitomo",
        "lead": "He dejado el concesionario, he dejado la casa y he dejado una carta encima de la mesa. Antes de irme a Australia me queda un último viaje por Nueva Zelanda. Y la primera parada es bajo tierra, en una cueva donde el techo brilla como un cielo de estrellas.",
        "desc": "7 de julio de 2018: salida de madrugada de Auckland con una carta de despedida, último viaje por Nueva Zelanda antes de Australia y primera parada en las Waitomo Glowworm Caves. Capítulo 39 del diario.",
        "resumen": "Una carta de despedida, el último viaje por Nueva Zelanda y un cielo de luciérnagas bajo tierra.",
        "desde": "Escrito en Waitomo, primera noche del último viaje",
        "hero": ("2018-07-07-waitomo-luciernagas", "Mirando hacia arriba en una cueva con el techo lleno de puntos de luz azul de las luciérnagas", "50% 35%"),
        "pie_hero": ("Waitomo", "Un cielo bajo tierra"),
        "card": ("2018-07-07-waitomo-pasarela", "En una pasarela iluminada dentro de una cueva de piedra caliza dorada"),
        "teaser": ("Próxima parada", "Rotorua y la tierra que hierve."),
    },
    {
        "slug": "la-tierra-que-hierve-en-wai-o-tapu",
        "cap": 40,
        "fecha": "2018-07-08", "fecha_txt": "8 de julio de 2018",
        "titulo": "La tierra que hierve en Wai-O-Tapu",
        "lead": "Un géiser que sale a la hora en punto, una piscina de champán con el borde naranja y un lago de un verde que parece de mentira. Hoy he caminado por el suelo más vivo de Nueva Zelanda. Y por la noche, a remojo en aguas termales en Rotorua.",
        "desc": "8 de julio de 2018: Wai-O-Tapu, al sur de Rotorua. El géiser Lady Knox, los cráteres humeantes, la Champagne Pool, la paleta del artista y el Devil's Bath. Por la noche, aguas termales en Rotorua. Capítulo 40 del diario.",
        "resumen": "Géiser, cráteres, la Champagne Pool y el verde imposible del Devil's Bath, y por la noche, aguas termales.",
        "desde": "Escrito en Rotorua, oliendo todavía a azufre",
        "hero": ("2018-07-08-waiotapu-champagne-yo", "Agachado en la pasarela de madera junto a la Champagne Pool humeante, con colinas verdes al fondo", "40% 50%"),
        "pie_hero": ("Wai-O-Tapu", "Champagne Pool"),
        "card": ("2018-07-08-waiotapu-geiser", "Selfie con gorra hacia atrás delante del géiser Lady Knox en erupción"),
        "teaser": ("Próxima parada", "La península de Coromandel."),
    },
    {
        "slug": "coromandel-y-la-catedral-de-roca",
        "cap": 41,
        "fecha": "2018-07-09", "fecha_txt": "9 de julio de 2018",
        "titulo": "Coromandel y la catedral de roca",
        "lead": "Playas enormes y vacías, troncos que ha traído el mar, miradores sobre islotes y, al final del día, un arco de piedra gigante en Cathedral Cove. Hoy he tenido la península de Coromandel casi para mí solo.",
        "desc": "9 de julio de 2018: la península de Coromandel en invierno. Playas vacías, el mirador sobre los islotes y el atardecer bajo el arco de Cathedral Cove. Capítulo 41 del diario.",
        "resumen": "Playas vacías, islotes y el atardecer bajo el arco de Cathedral Cove.",
        "desde": "Escrito en Coromandel, con arena en las zapatillas",
        "hero": ("2018-07-09-coromandel-yo-arco", "Silueta de pie bajo el gran arco de roca de Cathedral Cove, con la roca Te Hoho en el mar al fondo", "50% 60%"),
        "pie_hero": ("Coromandel", "Cathedral Cove"),
        "card": ("2018-07-09-coromandel-banco", "Sentado en un banco de madera mirando al mar y los islotes al atardecer"),
        "teaser": ("Próxima parada", "Una playa con agua caliente."),
    },
    {
        "slug": "un-jacuzzi-en-la-arena",
        "cap": 42,
        "fecha": "2018-07-10", "fecha_txt": "10 de julio de 2018",
        "titulo": "Un jacuzzi en la arena",
        "lead": "Hay una playa en Nueva Zelanda donde cavas un agujero en la arena y sale agua caliente. No es una leyenda. Hoy me he hecho mi propia piscina en Hot Water Beach, en pleno invierno y con el mar rompiendo a unos metros.",
        "desc": "10 de julio de 2018: Hot Water Beach, en la península de Coromandel. Cavar en la arena con la marea baja y bañarse en agua caliente que sale del suelo. Capítulo 42 del diario.",
        "resumen": "Cavar un agujero en la arena y bañarse en agua caliente en Hot Water Beach.",
        "desde": "Escrito en Coromandel, todavía calentito",
        "hero": ("2018-07-10-hotwater-poza", "Sentado dentro de una poza cavada en la arena llena de agua caliente, con el mar detrás", "50% 50%"),
        "pie_hero": ("Hot Water Beach", "Mi piscina"),
        "card": ("2018-07-10-hotwater-sentado", "De espaldas, sentado en la arena con camiseta blanca, mirando el mar y las nubes"),
        "teaser": ("Próximo capítulo", "El último trekking."),
    },
    {
        "slug": "pinnacles-el-ultimo-trekking",
        "cap": 43,
        "fecha": "2018-07-11", "fecha_txt": "11 de julio de 2018",
        "titulo": "Pinnacles, el último trekking",
        "lead": "Un camino de leñadores, escalones de piedra, escaleras clavadas en la roca y, arriba, toda la península a mis pies. El último trekking en Nueva Zelanda. Mañana, Australia.",
        "desc": "11 de julio de 2018: el Pinnacles Track en el valle de Kauaeranga, Coromandel, último trekking en Nueva Zelanda. Noche en Auckland en casa de MA y Esther y, al día siguiente, rumbo a Sídney. Capítulo 43 del diario.",
        "resumen": "Último trekking en Nueva Zelanda, una noche en Auckland y mañana, Australia.",
        "desde": "Escrito en Auckland, la última noche",
        "hero": ("2018-07-11-pinnacles-yo", "Subiendo entre rocas con las agujas de piedra de los Pinnacles detrás y valles verdes al fondo", "50% 40%"),
        "pie_hero": ("Pinnacles", "Coromandel"),
        "card": ("2018-07-11-pinnacles-aguja", "Agujas de roca cubiertas de vegetación sobre un valle verde"),
        "teaser": ("Próximo capítulo", "Australia. Empezando por Sídney."),
    },    {
        "slug": "sidney-y-ahora-que",
        "cap": 44,
        "fecha": "2018-07-12", "fecha_txt": "12 de julio de 2018",
        "titulo": "Sídney, ¿y ahora qué?",
        "lead": "País nuevo, ciudad nueva, cama nueva en un hostel. La Ópera, el puente, cielo azul de invierno y una pregunta que no me quito de la cabeza: qué voy a hacer con los próximos meses.",
        "desc": "12 de julio de 2018: llegada a Sídney y primera semana en Australia. Hostel, la Ópera, el Harbour Bridge, Hyde Park y la catedral de St Mary, mientras decido qué hacer los próximos meses. Capítulo 44 del diario.",
        "resumen": "Llegada a Australia: primera semana en Sídney, en un hostel, pensando qué hacer ahora.",
        "desde": "Escrito en un hostel de Sídney",
        "hero": ("2018-07-15-sidney-colina-puente", "Sentado en el césped de una colina con gafas de sol, mirando el Harbour Bridge y la bahía de Sídney", "60% 50%"),
        "pie_hero": ("Sídney", "Australia"),
        "card": ("2018-07-15-sidney-opera-saltando", "Con los brazos abiertos y una pierna en el aire delante de la Ópera de Sídney"),
        "teaser": ("Próximo capítulo", "Brisbane, y amaneceres en Lennox."),
    },
    {
        "slug": "amanecer-en-lennox-head",
        "cap": 45,
        "fecha": "2018-07-22", "fecha_txt": "22 de julio de 2018",
        "titulo": "Amanecer en Lennox Head",
        "lead": "Nueva ciudad, Brisbane. Otro hostel, otra vez buscar casa y trabajo. Pero esta vez no estoy solo mucho tiempo: un grupo nuevo, un fin de semana de surf, coches aparcados frente al mar y el sol saliendo del agua a la hora de despertarnos.",
        "desc": "22 de julio de 2018: de Sídney a Brisbane, un hostel mientras busco casa y trabajo, y un primer fin de semana en Lennox Head con un grupo nuevo de Growpro, surfeando y durmiendo en coches frente al mar. Capítulo 45 del diario.",
        "resumen": "Llegada a Brisbane, grupo nuevo con Growpro y un fin de semana de surf y amaneceres en Lennox Head.",
        "desde": "Escrito en Lennox Head, con la arena todavía en el coche",
        "hero": ("2018-07-22-lennox-amanecer", "El sol saliendo sobre el mar entre nubes, con las olas y su reflejo naranja en la arena mojada", "50% 50%"),
        "pie_hero": ("Lennox Head", "Al amanecer"),
        "card": ("2018-07-22-lennox-grupo", "Un grupo de amigos posando en el césped con tablas de surf, una guitarra y una pancarta de Growpro"),
        "teaser": ("Próximo capítulo", "Un domingo en Gold Coast."),
    },
    {
        "slug": "un-domingo-en-gold-coast",
        "cap": 46,
        "fecha": "2018-08-19", "fecha_txt": "19 de agosto de 2018",
        "titulo": "Un domingo en Gold Coast",
        "lead": "Un mes en Brisbane: noches junto al río, el puente iluminado de rojo y un grupo de amigos que ya es casi familia. Hoy, domingo, nos hemos escapado a Gold Coast. Rascacielos sobre la arena, agua azul y saltos para la foto.",
        "desc": "19 de agosto de 2018: un mes de vida en Brisbane, con el Story Bridge y el río de noche, y un domingo de playa con amigos en Surfers Paradise, en Gold Coast. Capítulo 46 del diario.",
        "resumen": "Un mes en Brisbane y un domingo de playa con amigos en Surfers Paradise.",
        "desde": "Escrito en Brisbane, con la piel todavía caliente del sol",
        "hero": ("2018-08-19-goldcoast-rascacielos", "Rascacielos altísimos junto a la arena de la playa de Surfers Paradise bajo un cielo azul", "50% 40%"),
        "pie_hero": ("Gold Coast", "Surfers Paradise"),
        "card": ("2018-08-19-goldcoast-grupo-torre", "Un grupo de amigos en bañador posando en la arena con un rascacielos detrás"),
        "teaser": ("Próximo capítulo", "Una tarde colgados de una pared."),
    },
    {
        "slug": "una-tarde-en-el-rocodromo",
        "cap": 47,
        "fecha": "2018-08-26", "fecha_txt": "26 de agosto de 2018",
        "titulo": "Una tarde en el rocódromo",
        "lead": "Domingo con plan nuevo: trepar. Arneses rojos, pies de gato prestados, cuerdas colgando del techo y un grupo de amigos turnándose para subir y para sujetar. Una tarde de Brisbane a unos metros del suelo.",
        "desc": "26 de agosto de 2018: tarde de escalada con amigos en un rocódromo de Brisbane. Arneses, cuerdas, asegurar y confiar en el de abajo. Capítulo 47 del diario.",
        "resumen": "Tarde de escalada con amigos en un rocódromo de Brisbane.",
        "desde": "Escrito en Brisbane, con los antebrazos ardiendo",
        "hero": ("2018-08-26-rocodromo-sala", "Interior de un rocódromo con paredes moradas y azules llenas de presas de colores y gente con arneses", "50% 60%"),
        "pie_hero": ("Brisbane", "Rocódromo"),
        "card": ("2018-08-26-rocodromo-colgado", "Un amigo con camiseta amarilla colgado de la cuerda, riéndose, junto a la pared de escalada"),
        "teaser": ("Próximo capítulo", "Trabajo nuevo. Y en una isla."),
    },
    {
        "slug": "camarero-en-tangalooma",
        "cap": 48,
        "fecha": "2018-09-11", "fecha_txt": "11 de septiembre de 2018",
        "titulo": "Camarero en Tangalooma",
        "lead": "Semanas buscando trabajo en Brisbane, un currículum con más imaginación que experiencia y una llamada que no esperaba. Ahora vivo en una isla, trabajo en la barra de un resort y nunca antes había sido camarero.",
        "desc": "11 de septiembre de 2018: después de semanas buscando trabajo en Brisbane, consigo un puesto de camarero en el Tangalooma Island Resort, en Moreton Island, y me mudo a la isla. Capítulo 48 del diario.",
        "resumen": "Un currículum inventado, una entrevista por teléfono y una nueva vida detrás de la barra en Moreton Island.",
        "desde": "Escrito en Moreton Island, después de mi primer turno",
        "hero": ("2018-10-01-tangalooma-tiradores", "Sonriendo detrás de los tiradores de cerveza de la barra, con camisa blanca y la placa con mi nombre", "50% 30%"),
        "pie_hero": ("Tangalooma", "Moreton Island"),
        "card": ("2018-10-01-tangalooma-coco", "Detrás de la barra con camisa blanca, sujetando un coco con pajita y una sombrilla rosa"),
        "teaser": ("Próximo capítulo", "La duna más alta del mundo."),
    },
    {
        "slug": "solo-en-mount-tempest",
        "cap": 49,
        "fecha": "2018-09-13", "fecha_txt": "13 de septiembre de 2018",
        "titulo": "Solo en Mount Tempest",
        "lead": "Dos días en la isla y ya tenía claro algo: antes de que la barra se me comiera, quería subir a lo más alto. Mount Tempest, la duna con vegetación más alta del mundo. Solo, con agua y con ganas de ver dónde me había metido.",
        "desc": "13 de septiembre de 2018: trekking en solitario a Mount Tempest (Moogar Bippo), la duna costera más alta del mundo, en el centro de Moreton Island, con vistas a toda la isla y al océano. Capítulo 49 del diario.",
        "resumen": "Trekking en solitario a Mount Tempest, la duna costera más alta del mundo, con toda la isla a mis pies.",
        "desde": "Escrito en Moreton Island, con arena hasta en los calcetines",
        "hero": ("2018-09-13-tempest-costa", "Vista desde la cima de Mount Tempest del bosque de la isla y la costa este curvándose hacia el horizonte", "50% 55%"),
        "pie_hero": ("Mount Tempest", "Moreton Island"),
        "card": ("2018-09-13-tempest-yo", "Sonriendo con gafas de sol y camiseta blanca en la cima, con el bosque y el océano detrás"),
        "teaser": ("Próximo capítulo", "Bajar una duna en tabla."),
    },
    {
        "slug": "sandboarding-en-el-desierto-de-tangalooma",
        "cap": 50,
        "fecha": "2018-11-05", "fecha_txt": "5 de noviembre de 2018",
        "titulo": "Sandboarding en el desierto de Tangalooma",
        "lead": "Una de las ventajas de trabajar en el resort: excursiones gratis para los empleados. Hoy, con Jess, al desierto de la isla. Dunas blancas enormes, una tabla de madera y una bajada en plancha a toda velocidad.",
        "desc": "5 de noviembre de 2018: excursión de sandboarding en las dunas del desierto de Tangalooma, en Moreton Island, con Jess, compañera del resort. Con vídeo de la bajada. Capítulo 50 del diario.",
        "resumen": "Excursión con Jess a las dunas de la isla para tirarnos en tabla, con vídeo de la bajada.",
        "desde": "Escrito en Moreton Island, con arena hasta en las orejas",
        "hero": ("2018-11-05-desierto-subida", "De espaldas subiendo descalzo una duna blanca enorme con la tabla, detrás de una fila de gente", "50% 50%"),
        "pie_hero": ("Tangalooma", "Desierto"),
        "card": ("2018-11-05-desierto-jess", "Con Jess en la duna, los dos sujetando tablas de madera con caras sonrientes dibujadas"),
        "teaser": ("Próximo capítulo", "Safari al sur de la isla."),
    },
    {
        "slug": "safari-al-sur-de-moreton",
        "cap": 51,
        "fecha": "2018-11-30", "fecha_txt": "30 de noviembre de 2018",
        "titulo": "Safari al sur de Moreton",
        "lead": "Otra excursión gratis para empleados, otra vez con Jess. Esta vez, al sur de la isla en un autobús todoterreno: dunas que caen sobre una bahía turquesa, playas llenas de troncos blancos, nubes de pájaros y una cerveza en un bar perdido.",
        "desc": "30 de noviembre de 2018: excursión en autobús todoterreno al sur de Moreton Island con Jess y otros compañeros de viaje. Dunas sobre la bahía, bancos de arena, playas de troncos y pájaros. Capítulo 51 del diario.",
        "resumen": "Autobús todoterreno al sur de la isla: dunas sobre la bahía, troncos blancos, pájaros y una cerveza.",
        "desde": "Escrito en Moreton Island, todavía con el moreno del día",
        "hero": ("2018-11-30-safari-trio", "Tres amigos posando en lo alto de una duna blanca sobre una bahía turquesa con veleros", "50% 55%"),
        "pie_hero": ("Moreton Island", "El sur"),
        "card": ("2018-11-30-safari-bus", "Autobús todoterreno del Tangalooma Island Resort aparcado en la arena de la playa"),
        "teaser": ("Próximo capítulo", "Navidad en la isla."),
    },
    {
        "slug": "navidad-detras-de-la-barra",
        "cap": 52,
        "fecha": "2018-12-25", "fecha_txt": "25 de diciembre de 2018",
        "titulo": "Navidad detrás de la barra",
        "lead": "Hace un año pasaba la Navidad en bañador en Waiheke. Este año la paso con camisa blanca, sirviendo copas en una isla y rodeado de un equipo que, sin darme cuenta, se ha convertido en mi familia.",
        "desc": "25 de diciembre de 2018: Navidad trabajando en el Tangalooma Island Resort, en Moreton Island, con el equipo del bar, un buffet de marisco y un muñeco de nieve hecho de melón. Capítulo 52 del diario.",
        "resumen": "Segunda Navidad lejos de casa: trabajando en la isla con un equipo que ya es familia.",
        "desde": "Escrito en Moreton Island, al acabar el turno",
        "hero": ("2018-12-25-tangalooma-buffet", "Junto a una barca llena de marisco y fruta con un muñeco de nieve de melón con cuernos de reno, con el mar detrás", "50% 45%"),
        "pie_hero": ("Tangalooma", "Navidad"),
        "card": ("2018-12-25-tangalooma-selfie", "Selfie sonriente con tres compañeros del bar, todos con camisa de trabajo"),
        "teaser": ("Próximo capítulo", "Fin de año detrás de la barra."),
    },
    {
        "slug": "nochevieja-en-tangalooma",
        "cap": 53,
        "fecha": "2018-12-31", "fecha_txt": "31 de diciembre de 2018",
        "titulo": "Nochevieja en Tangalooma",
        "lead": "Última noche de 2018 y me toca turno. Sombrero dorado de Happy New Year, cajas de Moët hasta el techo, la barra a reventar y, cuando dan las doce, abrazos con todo el que pasa. Así se despide un año en una isla.",
        "desc": "31 de diciembre de 2018: Nochevieja trabajando en la barra del Tangalooma Island Resort, en Moreton Island, con Erica, Mikki y Leah, y la fiesta de Año Nuevo con compañeros y huéspedes. Capítulo 53 del diario.",
        "resumen": "Nochevieja trabajando en la barra del resort y fiesta de Año Nuevo con los compañeros.",
        "desde": "Escrito en Moreton Island, ya en 2019",
        "hero": ("2018-12-31-nochevieja-mikki", "Con sombrero dorado de Happy New Year detrás de la barra, con dos compañeras y cajas de Moët al fondo", "50% 40%"),
        "pie_hero": ("Tangalooma", "Nochevieja"),
        "card": ("2018-12-31-nochevieja-barra-equipo", "Con sombrero dorado y camisa blanca detrás de la barra, con Erica, Mikki y un compañero"),
        "teaser": ("Próximo capítulo", "Un día libre a todo motor."),
    },
    {
        "slug": "un-dia-libre-con-nina",
        "cap": 54,
        "fecha": "2019-01-22", "fecha_txt": "22 de enero de 2019",
        "titulo": "Un día libre con Nina",
        "lead": "Día libre y por delante todo lo que el resort ofrece a los turistas. Con Nina: quads por las dunas con el mar turquesa debajo, snorkel entre los barcos hundidos y, para terminar, segways por la orilla. Hoy los turistas éramos nosotros.",
        "desc": "22 de enero de 2019: día libre en Tangalooma, Moreton Island, con Nina. Quads por las dunas, snorkel junto a los naufragios y segways por la playa. Capítulo 54 del diario.",
        "resumen": "Quads por las dunas, snorkel en los naufragios y segways por la playa en un día libre con Nina.",
        "desde": "Escrito en Moreton Island, con arena hasta en el casco",
        "hero": ("2019-01-22-dialibre-quads-mirador", "Con Nina en dos quads rojos en lo alto de una duna, con el mar turquesa y un velero detrás", "50% 55%"),
        "pie_hero": ("Tangalooma", "Día libre"),
        "card": ("2019-01-22-dialibre-segway-nina", "Con Nina en dos segways en la playa, con cascos negros y troncos detrás"),
        "teaser": ("Próximo capítulo", "32 años y una escapada a Brisbane."),
    },
    {
        "slug": "treinta-y-dos-en-brisbane",
        "cap": 55,
        "fecha": "2019-01-23", "fecha_txt": "23 de enero de 2019",
        "titulo": "Treinta y dos, en Brisbane",
        "lead": "Mi segundo cumpleaños lejos de casa empezó con una tarta en el resort y siguió con una sorpresa: mis amigos de la isla alquilaron un apartamento en un piso alto de Brisbane para celebrarlo. Jacuzzi, vistas al río, pajarita de lentejuelas y una noche que acabó bajo las lámparas de una discoteca.",
        "desc": "23 y 24 de enero de 2019: cumpleaños en el Tangalooma Island Resort y celebración con los amigos del resort en un apartamento de Brisbane, con jacuzzi, cena y discoteca. Con vídeos. Capítulo 55 del diario.",
        "resumen": "Tarta en el resort y, al día siguiente, apartamento, jacuzzi y fiesta en Brisbane con los amigos de la isla.",
        "desde": "Escrito en Brisbane, con la pajarita todavía puesta",
        "hero": ("2019-01-23-cumple-balcon", "De pie en un balcón alto con el río Brisbane, veleros y la ciudad detrás", "50% 45%"),
        "pie_hero": ("Brisbane", "32 años"),
        "card": ("2019-01-23-cumple-tarta", "Plato con Happy Birthday Aitor escrito con sirope y una porción de tarta"),
        "teaser": ('Próximo capítulo', 'Un día cualquiera en la isla. Que no es poco.'),
    },
    {
        "slug": "un-dia-cualquiera-en-tangalooma",
        "cap": 56,
        "fecha": "2019-02-01", "fecha_txt": "Febrero de 2019",
        "titulo": "Un día cualquiera en Tangalooma",
        "lead": "Cinco meses en la isla y ya tengo rutina: turnos en la barra, comidas en el comedor del personal, camisas hawaianas, compañeros que ya son amigos y atardeceres sobre el mar al acabar. Así es un día cualquiera aquí.",
        "desc": "Febrero de 2019: la rutina de trabajar y vivir en el Tangalooma Island Resort, en Moreton Island. Turnos en la barra, el comedor del personal, los compañeros y los atardeceres. Capítulo 56 del diario.",
        "resumen": "La rutina en la isla: turnos, compañeros, camisas hawaianas y atardeceres sobre el mar.",
        "desde": "Escrito en Moreton Island, entre turno y turno",
        "hero": ("2019-02-01-tangalooma-hawaianas", "Sirviendo una copa detrás de la barra con camisa hawaiana, entre dos compañeros también con camisas de flores y sandías", "50% 45%"),
        "pie_hero": ("Tangalooma", "Un día cualquiera"),
        "card": ("2019-02-01-tangalooma-atardecer", "Selfie con camisa blanca en una terraza sobre la playa al atardecer, con barcas en el mar"),
        "teaser": ("Próximo capítulo", "La isla, desde el aire."),
    },
    {
        "slug": "tangalooma-desde-el-aire",
        "cap": 57,
        "fecha": "2019-02-13", "fecha_txt": "13 de febrero de 2019",
        "titulo": "Tangalooma desde el aire",
        "lead": "Llevaba meses viendo despegar los helicópteros del resort desde la barra. Hoy me he subido a uno. Cascos con micrófono, la puerta al lado del mar y, desde arriba, los barcos hundidos dibujados sobre un agua de todos los azules.",
        "desc": "13 de febrero de 2019: vuelo en helicóptero sobre Tangalooma y Moreton Island, con los naufragios, las dunas y la bahía vistos desde el aire. Con vídeo del despegue, el vuelo y el aterrizaje. Capítulo 57 del diario.",
        "resumen": "Vuelo en helicóptero sobre la isla: los naufragios, las dunas y la bahía desde arriba.",
        "desde": "Escrito en Moreton Island, todavía con el ruido de las aspas en los oídos",
        "hero": ("2019-02-13-helicoptero-pecios-cenital", "Vista cenital de la hilera de barcos hundidos de Tangalooma en el agua turquesa, junto a la playa blanca", "50% 45%"),
        "pie_hero": ("Tangalooma", "Desde el aire"),
        "card": ("2019-02-13-helicoptero-mano", "Selfie con gorra granate sosteniendo en la palma de la mano, en perspectiva, un helicóptero aparcado en el césped junto al mar"),
        "teaser": ('Próximo capítulo', 'Lo que pasa en Tangalooma cuando se acaba el turno.'),
    },
    {
        "slug": "fuera-de-la-barra",
        "cap": 58,
        "fecha": "2019-02-20", "fecha_txt": "Febrero de 2019",
        "titulo": "Fuera de la barra",
        "lead": "En una isla donde trabajas y vives con la misma gente, los compañeros acaban siendo mucho más. Comidas en el comedor, poses absurdas en la carpa de eventos, jarras de cerveza al acabar el turno y noches que se alargan. Esto también es Tangalooma.",
        "desc": "Febrero de 2019: la vida con los compañeros del Tangalooma Island Resort, dentro y fuera del trabajo. Charlie, Nina, Jackson, Dominic, jarras de cerveza y noches en la isla. Capítulo 58 del diario.",
        "resumen": "Compañeros que se vuelven amigos: comidas, poses, cervezas y noches en la isla.",
        "desde": "Escrito en Moreton Island, en mi día libre",
        "hero": ("2019-03-01-tangalooma-cervezas", "Selfie con cinco amigos alrededor de una mesa llena de jarras de cerveza", "50% 50%"),
        "pie_hero": ("Tangalooma", "Fuera de turno"),
        "card": ("2019-03-01-tangalooma-pose", "Cuatro compañeros posando como agentes secretos con las manos en forma de pistola en una carpa de eventos"),
        "teaser": ('Próximo capítulo', 'Mis días libres: un puf, una cerveza y el mar.'),
    },
    {
        "slug": "dias-libres-en-la-isla",
        "cap": 59,
        "fecha": "2019-02-25", "fecha_txt": "Febrero de 2019",
        "titulo": "Días libres en la isla",
        "lead": "Cuando no estoy detrás de la barra, estoy delante del mar. Un puf en la arena, una cerveza fría, comidas con vistas, cenas con amigos y atardeceres que se vuelven rosas. Así son mis días libres en Tangalooma.",
        "desc": "Febrero de 2019: los días libres trabajando en el Tangalooma Island Resort, en Moreton Island. Playa, puf en la arena, comidas frente al mar, cenas con amigos, el ferry y los atardeceres. Capítulo 59 del diario.",
        "resumen": "Playa, puf, cervezas, comidas con vistas y atardeceres: mis días libres en la isla.",
        "desde": "Escrito en la playa de Tangalooma, tumbado en un puf",
        "hero": ("2019-03-15-tangalooma-puf", "Recostado en un puf negro en la arena blanca junto a una palmera, con una red de voleibol y el mar turquesa detrás", "50% 55%"),
        "pie_hero": ("Tangalooma", "Día libre"),
        "card": ("2019-03-15-tangalooma-comida-mar", "Comiendo con una amiga en una terraza con palmeras y el mar turquesa de fondo"),
        "teaser": ("Próximo capítulo", "En kayak por la bahía."),
    },
    {
        "slug": "en-kayak-por-tangalooma",
        "cap": 60,
        "fecha": "2019-03-02", "fecha_txt": "Marzo de 2019",
        "titulo": "En kayak por Tangalooma",
        "lead": "Un chaleco salvavidas, un kayak morado y el agua más transparente que he visto en mucho tiempo. Mis últimas semanas en la isla las estoy exprimiendo: remar por la bahía, cafés con el portátil, cervezas y paseos por la orilla entre gaviotas.",
        "desc": "Marzo de 2019: últimas semanas en Tangalooma, Moreton Island. Kayak por la bahía, paseos por la playa, cafés y cervezas con amigos antes de dejar la isla. Capítulo 60 del diario.",
        "resumen": "Kayak por la bahía, paseos entre gaviotas y cafés con amigos en las últimas semanas en la isla.",
        "desde": "Escrito en Tangalooma, con los brazos cansados de remar",
        "hero": ("2019-03-30-tangalooma-kayak-orilla", "Sentado en un kayak morado con el remo en alto, junto a la orilla con cabañas y bosque detrás", "50% 55%"),
        "pie_hero": ("Tangalooma", "En kayak"),
        "card": ("2019-03-30-tangalooma-kayak-pie", "De pie en la arena con chaleco salvavidas y remo, junto a un kayak morado y el mar turquesa"),
        "teaser": ("Próximo capítulo", "El paraíso donde vivía."),
    },
    {
        "slug": "el-paraiso-de-moreton",
        "cap": 61,
        "fecha": "2019-03-05", "fecha_txt": "Marzo de 2019",
        "titulo": "El paraíso de Moreton",
        "lead": "Antes de irme, quiero dejar aquí el sitio donde he vivido casi seis meses. Una playa de arena blanca, pelícanos paseando por la orilla, estrellas de mar varadas y unos atardeceres que cada noche parecían el último. Así era mi casa.",
        "desc": "Marzo de 2019: Moreton Island vista por quien vivió allí casi seis meses. La playa de Tangalooma, los pelícanos y cormoranes, las estrellas de mar y los atardeceres sobre la bahía. Capítulo 61 del diario.",
        "resumen": "La playa, los pelícanos, las estrellas de mar y los atardeceres de la isla donde viví casi seis meses.",
        "desde": "Escrito en Moreton Island, los últimos días",
        "hero": ("2019-04-05-moreton-cielo-rosa", "Atardecer con nubes rosas y naranjas sobre la bahía, con siluetas de gente sentada en la orilla", "50% 50%"),
        "pie_hero": ("Moreton Island", "Mi casa"),
        "card": ("2019-04-05-moreton-pelicanos-sol", "Decenas de pelícanos y cormoranes en la arena blanca junto al agua turquesa"),
        "teaser": ("Próximo capítulo", "La despedida."),
    },
    {
        "slug": "adios-tangalooma",
        "cap": 62,
        "fecha": "2019-03-07", "fecha_txt": "7 de marzo de 2019",
        "titulo": "Adiós, Tangalooma",
        "lead": "Casi seis meses después de llegar pensando que no aguantaría, hoy me voy de la isla. En el muelle, Isi, Kristy y Nina. Desde el otro lado del cristal del ferry, yo. Y entre medias, una de las mejores etapas de mi vida.",
        "desc": "7 de marzo de 2019: despedida de Tangalooma y de Moreton Island después de casi seis meses trabajando en el resort. Isi, Kristy y Nina en el muelle. Capítulo 62 del diario.",
        "resumen": "Último atardecer y despedida en el muelle después de casi seis meses en la isla.",
        "desde": "Escrito en el ferry, mirando cómo se aleja la isla",
        "hero": ("2019-04-07-tangalooma-despedida", "Isi, Kristy y Nina riéndose en el muelle, vistas a través del cristal mojado del ferry", "50% 50%"),
        "pie_hero": ("Tangalooma", "La despedida"),
        "card": ("2019-04-07-tangalooma-silueta", "Silueta de pie en la orilla mirando el mar con el sol brillando entre las nubes"),
        "teaser": ("Próximo capítulo", "Empieza la costa este."),
    },
    {
        "slug": "brisbane-empieza-la-costa-este",
        "cap": 63,
        "fecha": "2019-03-07", "fecha_txt": "7 de marzo de 2019",
        "titulo": "Brisbane, empieza la costa este",
        "lead": "Contrato terminado, mochila a la espalda y la isla quedándose atrás. Empieza mi viaje por la costa este de Australia, y la primera parada es Brisbane: cervezas con Lochie y Mikki, del resort, y una noche de bar con Fran y Javi, mis amigos chilenos de Growpro.",
        "desc": "7 de marzo de 2019: fin del contrato en Tangalooma y comienzo del viaje por la costa este australiana en Brisbane, con Lochie y Mikki, compañeros del resort, y Fran y Javi, amigos chilenos de Growpro. Capítulo 63 del diario.",
        "resumen": "Fin del contrato en la isla y primera parada del viaje por la costa este: Brisbane con amigos.",
        "desde": "Escrito en Brisbane, con la mochila otra vez a cuestas",
        "hero": ("2019-03-07-brisbane-letras", "Las letras gigantes de colores de BRISBANE junto al río, con los rascacielos del centro al atardecer", "50% 55%"),
        "pie_hero": ("Brisbane", "Costa este"),
        "card": ("2019-03-07-brisbane-azotea", "Con Lochie en una azotea de noche, con los rascacielos iluminados y el Story Bridge en morado"),
        "teaser": ('Próximo capítulo', 'Un vuelo al trópico y tres días sin turnos.'),
    },
    {
        "slug": "cairns-bajo-las-nubes",
        "cap": 64,
        "fecha": "2019-03-09", "fecha_txt": "9 de marzo de 2019",
        "titulo": "Cairns, bajo las nubes",
        "lead": "Un vuelo hacia el norte y aterrizo en el trópico. Tres días en Cairns, en un resort con piscina entre palmeras, sin barra que atender ni turnos que cubrir. Por primera vez en meses, el que se sienta a desayunar soy yo.",
        "desc": "9 al 11 de marzo de 2019: vuelo de Brisbane a Cairns, en el norte tropical de Queensland. Tres días en un resort, desayunos junto a la piscina, la Esplanade y la bahía con marea baja bajo las nubes. Capítulo 64 del diario.",
        "resumen": "Vuelo al norte tropical: tres días en un resort de Cairns, ahora como huésped.",
        "desde": "Escrito en Cairns, Queensland tropical",
        "hero": ("2019-03-09-cairns-marea", "De espaldas en la bahía de Cairns con marea baja, frente a montañas verdes y nubes cargadas", "50% 60%"),
        "pie_hero": ("Cairns", "Queensland tropical"),
        "card": ("2019-03-09-cairns-escultura", "Sentado junto a una escultura metálica de una raya y una ola azul en la Esplanade de Cairns"),
        "teaser": ('Próximo capítulo', 'Llega Héctor. Y con él, una furgoneta.'),
    },
    {
        "slug": "hector-y-la-furgoneta",
        "cap": 65,
        "fecha": "2019-03-11", "fecha_txt": "11 de marzo de 2019",
        "titulo": "Héctor y la furgoneta",
        "lead": "Cinco días tarde, pero ha llegado. Mi amigo Héctor aterriza desde España en Cairns, recogemos una furgoneta Mercedes y, sin perder un minuto, ponemos rumbo al norte. Por delante, semanas de costa este. Primera parada: Port Douglas.",
        "desc": "11 de marzo de 2019: Héctor llega desde España a Cairns con cinco días de retraso, recogemos una furgoneta Mercedes para recorrer la costa este de Australia y conducimos hasta Port Douglas. Capítulo 65 del diario.",
        "resumen": "Llega Héctor desde España, recogemos la furgoneta y arranca la ruta por la costa este en Port Douglas.",
        "desde": "Escrito en la furgoneta, cerca de Daintree",
        "hero": ("2019-03-11-portdouglas-muelle", "Un viejo muelle de madera con una casita blanca sobre el agua tranquila de Port Douglas, con palmeras y montañas al fondo", "50% 50%"),
        "pie_hero": ("Port Douglas", "Queensland tropical"),
        "card": ("2019-03-11-portdouglas-yo", "De espaldas mirando el muelle de madera con la casita blanca y las palmeras de Port Douglas"),
        "teaser": ("Próximo capítulo", "Mañana, la selva."),
    },
    {
        "slug": "cocodrilos-en-daintree",
        "cap": 66,
        "fecha": "2019-03-12", "fecha_txt": "12 de marzo de 2019",
        "titulo": "Cocodrilos en Daintree",
        "lead": "Pasarelas de madera entre helechos gigantes, un barco por el río entre manglares y, tumbado en la orilla con la boca abierta, el primer cocodrilo salvaje de mi vida. Un día en la selva de Daintree.",
        "desc": "12 de marzo de 2019: un día en el Daintree Rainforest, al norte de Cairns. Pasarelas por la selva tropical, paseo en barco por el río entre manglares, cocodrilos salvajes y una rana verde escondida. Capítulo 66 del diario.",
        "resumen": "Selva tropical, manglares y cocodrilos salvajes en el Daintree, antes de volver a Cairns.",
        "desde": "Escrito en Cairns, de vuelta de la selva",
        "hero": ("2019-03-12-daintree-manglar", "Un canal de agua tranquila entre manglares que forman un túnel verde sobre el río", "50% 50%"),
        "pie_hero": ("Daintree", "Selva tropical"),
        "card": ("2019-03-12-daintree-cocodrilo", "Un cocodrilo con la boca abierta tumbado en la arena entre ramas en la orilla del río"),
        "teaser": ("Próximo capítulo", "La Gran Barrera de Coral."),
    },
    {
        "slug": "la-gran-barrera-a-mi-manera",
        "cap": 67,
        "fecha": "2019-03-13", "fecha_txt": "13 de marzo de 2019",
        "titulo": "La Gran Barrera, a mi manera",
        "lead": "Venía a bucear en el arrecife más grande del mundo. Lo intenté, de verdad. Pero sin experiencia, bajo el agua, aquello no era fácil, y me acabaron sacando. Así que me quedé con lo que sí sé hacer: gafas, tubo y la Gran Barrera de Coral a mis pies.",
        "desc": "13 de marzo de 2019: excursión en barco desde Cairns a la Gran Barrera de Coral. Un intento de submarinismo sin experiencia que no salió bien y un día de snorkel sobre el arrecife. Capítulo 67 del diario.",
        "resumen": "Intenté bucear en la Gran Barrera de Coral, no pude, y me quedé con el snorkel.",
        "desde": "Escrito en Cairns, con sal todavía en la piel",
        "hero": ("2019-03-13-barrera-mar", "Decenas de personas haciendo snorkel en el mar abierto azul de la Gran Barrera de Coral, con una boya amarilla en primer plano", "50% 55%"),
        "pie_hero": ("Gran Barrera de Coral", "Queensland"),
        "card": ("2019-03-13-barrera-gafas", "Selfie con traje de licra azul, gafas de buceo amarillas y tubo, con el pulgar arriba dentro del barco"),
        "teaser": ('Próximo capítulo', 'La furgoneta que va a ser nuestra casa.'),
    },
    {
        "slug": "mission-beach-y-nuestra-casa-con-ruedas",
        "cap": 68,
        "fecha": "2019-03-14", "fecha_txt": "14 de marzo de 2019",
        "titulo": "Mission Beach y nuestra casa con ruedas",
        "lead": "Primer día de verdad en ruta con Héctor. Por la mañana, visita guiada a la furgoneta que va a ser nuestra casa. Por la tarde, una playa infinita bordeada de cocoteros y prácticamente para nosotros solos. Y para cerrar, una cerveza bien fría.",
        "desc": "14 de marzo de 2019: Mission Beach, en la costa de Queensland, con Héctor. Tour por la furgoneta Mercedes que alquilamos para la costa este, playa desierta entre cocoteros y cervezas al final del día. Capítulo 68 del diario.",
        "resumen": "Tour por la furgoneta, una playa infinita entre cocoteros y cervezas con Héctor en Mission Beach.",
        "desde": "Escrito en la furgoneta, en Mission Beach",
        "hero": ("2019-03-14-mission-hector", "Con Héctor caminando descalzos por la arena de Mission Beach, con cocoteros y el mar detrás", "50% 40%"),
        "pie_hero": ("Mission Beach", "Queensland"),
        "card": ("2019-03-14-mission-furgoneta", "Subido al estribo de la furgoneta Mercedes blanca con los brazos abiertos, entre palmeras"),
        "teaser": ('Próximo capítulo', 'Townsville, desde lo alto de una roca rosa.'),
    },
    {
        "slug": "townsville-desde-castle-hill",
        "cap": 69,
        "fecha": "2019-03-15", "fecha_txt": "15 de marzo de 2019",
        "titulo": "Townsville, desde Castle Hill",
        "lead": "Seguimos bajando por la costa y paramos en Townsville. La mejor forma de entender una ciudad es verla desde arriba, así que subimos a la roca rosa que la vigila. Abajo, las casas, la bahía turquesa y, enfrente, una isla entera.",
        "desc": "15 de marzo de 2019: Townsville, en la costa de Queensland, con Héctor. Vistas desde Castle Hill sobre la ciudad, la bahía y Magnetic Island. Capítulo 69 del diario.",
        "resumen": "Townsville desde lo alto de Castle Hill, con la bahía y Magnetic Island enfrente.",
        "desde": "Escrito en la furgoneta, en Townsville",
        "hero": ("2019-03-15-townsville-mirador", "Con Héctor con los brazos en alto en el mirador de Castle Hill, con la ciudad, el mar y Magnetic Island detrás", "50% 45%"),
        "pie_hero": ("Townsville", "Queensland"),
        "card": ("2019-03-15-townsville-roca", "Sentado descalzo en la roca rosa de Castle Hill mirando la bahía y Magnetic Island"),
        "teaser": ('Próximo capítulo', 'Las Whitsundays y un reencuentro.'),
    },
    {
        "slug": "whitsundays-arena-blanca-y-reencuentros",
        "cap": 70,
        "fecha": "2019-03-16", "fecha_txt": "16 de marzo de 2019",
        "titulo": "Whitsundays: arena blanca y reencuentros",
        "lead": "Llegamos a Airlie Beach, la puerta de las Whitsundays, y allí nos espera Erica, mi amiga canadiense del resort. Un barco, unas islas verdes en mitad de un mar turquesa y una playa de arena tan blanca que parece nieve. Y saltos. Muchos saltos.",
        "desc": "16 de marzo de 2019: Airlie Beach y las islas Whitsundays con Héctor y Erica, amiga canadiense del resort de Tangalooma. Barco, snorkel, islas verdes y una playa de arena blanca. Capítulo 70 del diario.",
        "resumen": "Reencuentro con Erica en Airlie Beach y un día en barco por las islas Whitsundays.",
        "desde": "Escrito en Airlie Beach",
        "hero": ("2019-03-16-whitsundays-salto-erica", "Con Héctor y Erica saltando en una playa de arena blanca, con el mar turquesa, islas y nubes enormes detrás", "50% 45%"),
        "pie_hero": ("Whitsundays", "Queensland"),
        "card": ("2019-03-16-whitsundays-salto", "Saltando con los brazos abiertos en una playa de arena blanca bajo nubes enormes"),
        "teaser": ('Próximo capítulo', 'Un día sin plan con Erica y Kristy.'),
    },
    {
        "slug": "airlie-beach-con-erica-y-kristy",
        "cap": 71,
        "fecha": "2019-03-17", "fecha_txt": "17 de marzo de 2019",
        "titulo": "Airlie Beach, con Erica y Kristy",
        "lead": "Kristy, la misma que me despidió en el muelle de Tangalooma, ahora vive en Airlie Beach. Así que hoy toca juntarnos: Erica, Kristy, Héctor y yo. Un día sin plan, de los que no necesitan nada más que buena compañía.",
        "desc": "17 de marzo de 2019: Airlie Beach con Erica y Kristy, amigas del resort de Tangalooma, y Héctor. Una furgoneta pintada de colores, piscina y un día tranquilo de reencuentro. Capítulo 71 del diario.",
        "resumen": "Reencuentro con Kristy y Erica, amigas del resort, en Airlie Beach.",
        "desde": "Escrito en Airlie Beach",
        "hero": ("2019-03-17-airlie-furgo-pintada", "Con Héctor y Erica posando en una furgoneta pintada con un arrecife de coral y una tortuga", "50% 50%"),
        "pie_hero": ("Airlie Beach", "Queensland"),
        "card": ("2019-03-17-airlie-kristy-erica", "Selfie sonriendo con Kristy y Erica delante de una furgoneta"),
        "teaser": ('Próximo capítulo', 'Una botella de ron más alta que una casa.'),
    },
    {
        "slug": "bundaberg-la-botella-gigante",
        "cap": 72,
        "fecha": "2019-03-18", "fecha_txt": "18 de marzo de 2019",
        "titulo": "Bundaberg, la botella gigante",
        "lead": "Durante meses serví ron Bundaberg en la barra de Tangalooma, copa tras copa. Así que, si la ruta pasaba por Bundaberg, había que parar en la destilería. Y allí, en la puerta, nos esperaba una botella más alta que una casa.",
        "desc": "18 de marzo de 2019: parada con Héctor en la destilería de ron Bundaberg, en Queensland, el ron que tanto serví en el bar de Tangalooma. Fotos con la botella gigante de la entrada. Capítulo 72 del diario.",
        "resumen": "Parada en la destilería de Bundaberg, el ron que tanto serví en Tangalooma, y su botella gigante.",
        "desde": "Escrito en la furgoneta, en Bundaberg",
        "hero": ("2019-03-18-bundaberg-empujando", "Con Héctor haciendo como que empujamos una botella gigante de ron Bundaberg delante de la destilería", "50% 45%"),
        "pie_hero": ("Bundaberg", "Queensland"),
        "card": ("2019-03-18-bundaberg-posando", "Con Héctor apoyados en la botella gigante de ron Bundaberg delante de la destilería"),
        "teaser": ('Próximo capítulo', 'Noosa, Gold Coast y una amiga de Nueva Zelanda.'),
    },
    {
        "slug": "de-noosa-a-gold-coast",
        "cap": 73,
        "fecha": "2019-03-20", "fecha_txt": "20 de marzo de 2019",
        "titulo": "De Noosa a Gold Coast",
        "lead": "Un día de playa en Noosa, en la Sunshine Coast, y después Gold Coast: rascacielos sobre la arena, rocas, olas y un reencuentro que viene de muy lejos. Aroa, mi amiga de Nueva Zelanda, ahora vive aquí.",
        "desc": "18 a 20 de marzo de 2019: día de playa en Noosa, en la Sunshine Coast, y llegada a Gold Coast, donde nos reencontramos con Aroa, amiga de Nueva Zelanda que se había mudado allí. Capítulo 73 del diario.",
        "resumen": "Playa en Noosa y reencuentro con Aroa, amiga de Nueva Zelanda, en Gold Coast.",
        "desde": "Escrito en la furgoneta, en Gold Coast",
        "hero": ("2019-03-20-goldcoast-rocas", "De espaldas con los brazos abiertos sobre unas rocas frente al mar turquesa de Gold Coast", "50% 40%"),
        "pie_hero": ("Gold Coast", "Queensland"),
        "card": ("2019-03-20-goldcoast-salto", "Saltando en la playa de Gold Coast con los rascacielos detrás"),
        "teaser": ('Próximo capítulo', 'Byron Bay, de día y de noche.'),
    },
    {
        "slug": "byron-bay-faro-de-dia-pintura-de-noche",
        "cap": 74,
        "fecha": "2019-03-22", "fecha_txt": "22 de marzo de 2019",
        "titulo": "Byron Bay: faro de día, pintura de noche",
        "lead": "Byron Bay tiene dos caras y hoy hemos visto las dos. De día, surfistas, rocas y un faro blanco sobre el acantilado. De noche, una fiesta en la que acabas pintado de colores fosforito de la cabeza a los pies. Y para vivirla, Adam y Rachel, compañeros del resort.",
        "desc": "22 de marzo de 2019: Byron Bay, en Nueva Gales del Sur. El faro de Cape Byron, surfistas y la bahía de día, y fiesta de pintura fluorescente de noche con Adam y Rachel, compañeros del resort de Tangalooma, y Héctor. Capítulo 74 del diario.",
        "resumen": "El faro y los surfistas de Byron Bay de día, y una fiesta de pintura fluorescente con Adam y Rachel de noche.",
        "desde": "Escrito en Byron Bay, todavía con pintura en las zapatillas",
        "hero": ("2019-03-22-byron-trio-pintura", "Con Rachel y Adam en un bar, los tres cubiertos de manchas de pintura fluorescente", "50% 40%"),
        "pie_hero": ("Byron Bay", "Nueva Gales del Sur"),
        "card": ("2019-03-22-byron-faro", "De pie delante del faro blanco de Cape Byron, con el cielo azul detrás"),
        "teaser": ('Próximo capítulo', 'Pozas cristalinas y una colina llena de canguros.'),
    },
    {
        "slug": "blue-pools-y-los-canguros-de-emerald-beach",
        "cap": 75,
        "fecha": "2019-03-23", "fecha_txt": "23 de marzo de 2019",
        "titulo": "Blue Pools y los canguros de Emerald Beach",
        "lead": "Por la mañana, pozas de agua cristalina entre rocas, junto al mar, y gente lanzándose desde el acantilado. Por la tarde, en Emerald Beach, una colina llena de canguros salvajes pastando con el océano de fondo. Uno de esos días que resumen Australia.",
        "desc": "23 de marzo de 2019: las Blue Pools, pozas naturales entre rocas junto al mar en la costa de Nueva Gales del Sur, y Emerald Beach al atardecer, con decenas de canguros salvajes pastando frente al océano. Capítulo 75 del diario.",
        "resumen": "Pozas cristalinas en las Blue Pools y una colina llena de canguros salvajes en Emerald Beach.",
        "desde": "Escrito en la furgoneta, en Emerald Beach",
        "hero": ("2019-03-23-emerald-canguro-yo", "Agachado en la hierba junto a un canguro que mira a cámara, al atardecer", "50% 45%"),
        "pie_hero": ("Emerald Beach", "Nueva Gales del Sur"),
        "card": ("2019-03-23-bluepools-brazos", "De espaldas con los brazos abiertos sobre una roca en una poza de agua cristalina junto al mar"),
        "teaser": ('Próximo capítulo', 'Un hospital de koalas.'),
    },
    {
        "slug": "port-macquarie-koalas-y-diamond-head",
        "cap": 76,
        "fecha": "2019-03-24", "fecha_txt": "24 de marzo de 2019",
        "titulo": "Port Macquarie: koalas y Diamond Head",
        "lead": "Piedras pintadas junto al río, un hospital donde curan a koalas heridos y, al caer la tarde, los acantilados de Diamond Head. Un día de ruta en el que, por fin, los koalas dejaron de ser una foto de postal.",
        "desc": "24 de marzo de 2019: Port Macquarie, en Nueva Gales del Sur. Las piedras pintadas del paseo junto al río, el hospital de koalas y los acantilados de roca de Diamond Head al atardecer. Capítulo 76 del diario.",
        "resumen": "Piedras pintadas, el hospital de koalas de Port Macquarie y los acantilados de Diamond Head.",
        "desde": "Escrito en la furgoneta, cerca de Diamond Head",
        "hero": ("2019-03-24-macquarie-koala-mira", "Un koala agarrado a un tronco mirando a cámara, entre hojas de eucalipto", "50% 35%"),
        "pie_hero": ("Port Macquarie", "Nueva Gales del Sur"),
        "card": ("2019-03-24-macquarie-koala-salvaje", "Un koala dormido en la horquilla de un eucalipto alto, visto desde abajo"),
        "teaser": ('Próximo capítulo', 'Una piscina excavada en la roca, a la orilla del océano.'),
    },
    {
        "slug": "newcastle-una-piscina-en-el-oceano",
        "cap": 77,
        "fecha": "2019-03-26", "fecha_txt": "26 de marzo de 2019",
        "titulo": "Newcastle, una piscina en el océano",
        "lead": "Última gran parada antes de Sídney. En Newcastle, una piscina excavada en la roca a la orilla del mar: agua quieta y transparente a un lado, olas rompiendo al otro, y solo una cadena entre los dos.",
        "desc": "26 de marzo de 2019: Newcastle, en Nueva Gales del Sur. Una piscina de agua salada excavada en la roca junto al océano, con las olas rompiendo al otro lado. Capítulo 77 del diario.",
        "resumen": "Una piscina natural excavada en la roca frente al océano en Newcastle.",
        "desde": "Escrito en la furgoneta, en Newcastle",
        "hero": ("2019-03-26-newcastle-poza", "De pie en el borde de una piscina excavada en la roca, con el agua transparente y las olas rompiendo en el mar al fondo", "50% 50%"),
        "pie_hero": ("Newcastle", "Nueva Gales del Sur"),
        "card": ("2019-03-26-newcastle-poza", "De pie en el borde de una piscina de roca junto al océano"),
        "teaser": ('Próximo capítulo', 'Sídney otra vez. Y una cuenta pendiente con el surf.'),
    },
    {
        "slug": "surf-en-bondi-beach",
        "cap": 78,
        "fecha": "2019-03-27", "fecha_txt": "27 de marzo de 2019",
        "titulo": "Surf en Bondi Beach",
        "lead": "La costa este termina donde empezó mi Australia: en Sídney. Un par de días en la ciudad y una cuenta pendiente desde que llegué la primera vez. Neopreno, tabla y al agua en Bondi Beach, la playa más famosa del país.",
        "desc": "27 de marzo de 2019: un par de días en Sídney al final de la ruta por la costa este de Australia. Surf en Bondi Beach con neopreno y tabla bajo un cielo gris. Capítulo 78 del diario.",
        "resumen": "Final de la costa este en Sídney: una mañana de surf en Bondi Beach.",
        "desde": "Escrito en Sídney, con arena todavía en los pies",
        "hero": ("2019-03-27-bondi-tabla", "Con neopreno y una tabla de surf en la arena de Bondi Beach, con el pulgar arriba y las olas detrás", "50% 40%"),
        "pie_hero": ("Bondi Beach", "Sídney"),
        "card": ("2019-03-27-bondi-mural", "Con neopreno y tabla delante de un mural pintado de Bondi Beach"),
        "teaser": ("Próximo capítulo", "Un día más en Sídney."),
    },
    {
        "slug": "sidney-con-otros-ojos",
        "cap": 79,
        "fecha": "2019-03-28", "fecha_txt": "28 de marzo de 2019",
        "titulo": "Sídney, con otros ojos",
        "lead": "Segundo día en Sídney, esta vez de turista sin prisa con Héctor. El Harbour Bridge desde las escaleras de la Ópera, una fuente con catedral de fondo, un masaje para las espaldas de tantos días de furgoneta y una Volkswagen de las de antes.",
        "desc": "28 de marzo de 2019: un día por Sídney con Héctor. El Harbour Bridge desde la Ópera, la fuente de Hyde Park frente a la catedral de St Mary, un masaje en un mercado y una furgoneta Volkswagen clásica. Capítulo 79 del diario.",
        "resumen": "El Harbour Bridge, Hyde Park, un masaje y una Volkswagen clásica: Sídney con Héctor.",
        "desde": "Escrito en Sídney",
        "hero": ("2019-03-28-sidney-puente", "Sentado en la barandilla junto a la Ópera, con el Harbour Bridge, ferris y la bahía de Sídney detrás", "50% 45%"),
        "pie_hero": ("Sídney", "Nueva Gales del Sur"),
        "card": ("2019-03-28-sidney-fuente", "Con Héctor sentados en una fuente de Hyde Park con la catedral de St Mary detrás"),
        "teaser": ("Próximo capítulo", "Las Blue Mountains."),
    },
    {
        "slug": "blue-mountains-y-las-tres-hermanas",
        "cap": 80,
        "fecha": "2019-03-29", "fecha_txt": "29 de marzo de 2019",
        "titulo": "Blue Mountains y las Tres Hermanas",
        "lead": "A un par de horas de Sídney, el asfalto da paso a un mar de eucaliptos que se pierde en el horizonte. Cañones de roca naranja, cascadas escondidas entre helechos y, al final del día, las Tres Hermanas. Un último gran paisaje con Héctor.",
        "desc": "29 de marzo de 2019: excursión a las Blue Mountains, cerca de Sídney, con Héctor. Miradores sobre valles de eucaliptos, cascadas entre helechos y las Tres Hermanas al atardecer. Capítulo 80 del diario.",
        "resumen": "Valles infinitos, cascadas entre helechos y las Tres Hermanas en las Blue Mountains.",
        "desde": "Escrito en Sídney, de vuelta de las montañas",
        "hero": ("2019-03-29-bluemountains-hermanas", "Las Tres Hermanas, tres agujas de roca naranja sobre un valle inmenso de bosque, con nubes y cielo azul", "50% 55%"),
        "pie_hero": ("Blue Mountains", "Nueva Gales del Sur"),
        "card": ("2019-03-29-bluemountains-hermanas-hector", "Con Héctor en el mirador, con las Tres Hermanas y el valle detrás"),
        "teaser": ("Próximo capítulo", "Canberra, la capital."),
    },
    {
        "slug": "canberra-la-capital-que-nadie-espera",
        "cap": 81,
        "fecha": "2019-03-30", "fecha_txt": "30 de marzo de 2019",
        "titulo": "Canberra, la capital que nadie espera",
        "lead": "Casi todo el mundo cree que la capital de Australia es Sídney. No lo es. Hoy, con Héctor, visitamos Canberra: el Parlamento por dentro, un memorial de guerra que te deja en silencio y la ciudad entera desde lo alto de una colina.",
        "desc": "30 de marzo de 2019: un día en Canberra, la capital de Australia, con Héctor. El Parlamento por dentro, el Australian War Memorial y las vistas de la ciudad desde Mount Ainslie. Capítulo 81 del diario.",
        "resumen": "El Parlamento, el memorial de guerra y Canberra desde lo alto, con Héctor.",
        "desde": "Escrito en Canberra",
        "hero": ("2019-03-30-canberra-vista", "Canberra vista desde lo alto: una avenida roja recta que cruza el lago hasta el Parlamento, con montañas y nubes al fondo", "50% 60%"),
        "pie_hero": ("Canberra", "Territorio de la Capital Australiana"),
        "card": ("2019-03-30-canberra-fachada-hector", "Con Héctor espalda con espalda delante de la fachada del Parlamento de Australia"),
        "teaser": ("Próximo capítulo", "Vuelta a la costa."),
    },
    {
        "slug": "eden-de-vuelta-al-mar",
        "cap": 82,
        "fecha": "2019-03-31", "fecha_txt": "31 de marzo de 2019",
        "titulo": "Eden, de vuelta al mar",
        "lead": "Después de un día entre parlamentos y museos, necesitábamos mar. Bajamos de Canberra hasta Eden, casi en la esquina sureste de Nueva Gales del Sur: bahías enormes, agua que brilla con el sol y acantilados de roca rojiza.",
        "desc": "31 de marzo de 2019: Eden, en la costa sur de Nueva Gales del Sur, con Héctor. Una bahía enorme de arena dorada y una costa de acantilados de roca rojiza. Capítulo 82 del diario.",
        "resumen": "Vuelta a la costa en Eden: una bahía enorme y acantilados de roca rojiza.",
        "desde": "Escrito en la furgoneta, en Eden",
        "hero": ("2019-03-31-eden-bahia", "Una bahía enorme con una playa larga de arena dorada y el mar brillando con el sol, vista desde lo alto entre árboles", "50% 55%"),
        "pie_hero": ("Eden", "Costa sur de Nueva Gales del Sur"),
        "card": ("2019-03-31-eden-costa", "Una costa de acantilados de roca rojiza con vegetación y el mar azul hasta el horizonte"),
        "teaser": ("Próximo capítulo", "Melbourne, el final de la ruta."),
    },
    {
        "slug": "melbourne-el-final-de-la-ruta",
        "cap": 83,
        "fecha": "2019-04-01", "fecha_txt": "1 de abril de 2019",
        "titulo": "Melbourne, el final de la ruta",
        "lead": "Casetas de colores en la playa, un pingüino diminuto bajo un muelle y el sol cayendo sobre la bahía. Melbourne pone el punto final a la costa este. Héctor vuelve a España. Yo me quedo. Y por delante, solo, el sur y el desierto.",
        "desc": "1 de abril de 2019: un par de noches en Melbourne, final de la ruta por la costa este de Australia con Héctor. Las casetas de colores de Brighton, St Kilda al atardecer y la despedida antes de seguir viajando solo hacia la Great Ocean Road y Darwin. Capítulo 83 del diario.",
        "resumen": "Fin de la costa este en Melbourne: Héctor vuelve a España y yo sigo solo hacia el sur y el desierto.",
        "desde": "Escrito en Melbourne, antes de seguir solo",
        "hero": ("2019-04-01-melbourne-puesta", "El sol poniéndose sobre la bahía de Melbourne, con el cielo naranja y un reflejo dorado en el agua", "50% 50%"),
        "pie_hero": ("Melbourne", "Victoria"),
        "card": ("2019-04-01-melbourne-casetas-sentado", "Sentado en la escalera de una caseta de playa pintada con la bandera australiana, junto a otras de colores"),
        "teaser": ("Próximo capítulo", "La Great Ocean Road."),
    },
    {
        "slug": "great-ocean-road-solo-hacia-darwin",
        "cap": 84,
        "fecha": "2019-04-06", "fecha_txt": "6 de abril de 2019",
        "titulo": "Great Ocean Road, solo hacia Darwin",
        "lead": "Una furgoneta que tengo que llevar desde Melbourne hasta Darwin, al otro lado del país. Gasolina de mi bolsillo, días pagados. Y para empezar, una de las carreteras más bonitas del mundo: la Great Ocean Road y sus Doce Apóstoles.",
        "desc": "6 al 8 de abril de 2019: empiezo a viajar solo por Australia con una furgoneta de transfer car de Melbourne a Darwin. La Great Ocean Road, un koala salvaje, los Doce Apóstoles y Loch Ard Gorge. Capítulo 84 del diario.",
        "resumen": "Furgoneta de transfer car hasta Darwin y primeros días solo por la Great Ocean Road y los Doce Apóstoles.",
        "desde": "Escrito en la furgoneta, en la Great Ocean Road",
        "hero": ("2019-04-06-oceanroad-apostoles-sol", "Los Doce Apóstoles, columnas de roca en el mar junto a acantilados, a contraluz con el sol entre nubes", "50% 55%"),
        "pie_hero": ("Great Ocean Road", "Victoria"),
        "card": ("2019-04-06-oceanroad-arco-yo", "Con gafas de sol delante del arco de troncos con el cartel de Great Ocean Road"),
        "teaser": ('Próximo capítulo', 'Empieza el desierto. Y un pueblo que vive bajo tierra.'),
    },
    {
        "slug": "coober-pedy-un-pueblo-bajo-tierra",
        "cap": 85,
        "fecha": "2019-04-09", "fecha_txt": "9 de abril de 2019",
        "titulo": "Coober Pedy, un pueblo bajo tierra",
        "lead": "Dejo atrás el mar y empieza el desierto. Primera parada: Coober Pedy, un pueblo minero de ópalo en mitad de la nada, donde el calor es tan bestia que la gente vive bajo tierra. Salones con lámpara de araña excavados en la roca, minas, montañas de escombros hasta el horizonte y una nave espacial abandonada.",
        "desc": "9 de abril de 2019: Coober Pedy, en el desierto de Australia Meridional. Casas excavadas bajo tierra, la mina de ópalo, el paisaje lunar de montículos y el comienzo de la ruta por el desierto hacia Darwin. Capítulo 85 del diario.",
        "resumen": "Empieza el desierto en Coober Pedy: casas bajo tierra, minas de ópalo y un paisaje de otro planeta.",
        "desde": "Escrito en Coober Pedy, en mitad del desierto",
        "hero": ("2019-04-09-cooberpedy-carretera", "Una carretera recta en el desierto rojo con montículos claros de escombros de mina hasta el horizonte, bajo un cielo azul con nubes finas", "50% 60%"),
        "pie_hero": ("Coober Pedy", "Australia Meridional"),
        "card": ("2019-04-09-cooberpedy-salon", "Un salón excavado en la roca bajo tierra, con sofá de cuero, lámpara de araña y paredes de piedra rosada"),
        "teaser": ('Próximo capítulo', 'Alice Springs, en el centro de Australia.'),
    },
    {
        "slug": "alice-springs-en-el-corazon-rojo",
        "cap": 86,
        "fecha": "2019-04-10", "fecha_txt": "10 de abril de 2019",
        "titulo": "Alice Springs, en el corazón rojo",
        "lead": "Cientos de kilómetros de desierto después, aparece Alice Springs, justo en el centro de Australia. Una vieja estación de telégrafo de piedra, la ciudad rodeada de montañas rojas y una tarde cara a cara con los reptiles del desierto: dragones, varanos, pitones y un cocodrilo enorme.",
        "desc": "10 de abril de 2019: Alice Springs, en el centro de Australia, durante la ruta por el desierto hacia Darwin. La antigua estación de telégrafo, la ciudad desde lo alto y un centro de reptiles con lagartos, pitones y un cocodrilo. Capítulo 86 del diario.",
        "resumen": "Alice Springs, en pleno centro de Australia: telégrafo de piedra, montañas rojas y reptiles del desierto.",
        "desde": "Escrito en Alice Springs, en el centro de Australia",
        "hero": ("2019-04-10-alice-vista", "Vista de Alice Springs desde lo alto, con la ciudad entre árboles y una cordillera rojiza al fondo bajo un cielo azul", "50% 60%"),
        "pie_hero": ("Alice Springs", "Territorio del Norte"),
        "card": ("2019-04-10-alice-clamidosaurio", "Un lagarto de gorguera mirando de frente, con la gorguera de escamas colgando bajo la cabeza"),
        "teaser": ('Próximo capítulo', 'Piedras gigantes en equilibrio en mitad de la nada.'),
    },
    {
        "slug": "tennant-creek-y-las-canicas-del-diablo",
        "cap": 87,
        "fecha": "2019-04-11", "fecha_txt": "11 de abril de 2019",
        "titulo": "Tennant Creek y las canicas del diablo",
        "lead": "Otro día entero de carretera hacia el norte, y al caer la tarde, en mitad de la llanura, un montón de piedras gigantes redondas, apiladas unas sobre otras como si alguien las hubiera dejado ahí en equilibrio. Con el sol bajo, se encienden de naranja.",
        "desc": "11 de abril de 2019: de Alice Springs hacia Tennant Creek, en el Territorio del Norte. Atardecer entre las rocas redondas de Karlu Karlu, las Devils Marbles, con la furgoneta. Capítulo 87 del diario.",
        "resumen": "Atardecer entre las rocas gigantes y redondas de Karlu Karlu, camino de Tennant Creek.",
        "desde": "Escrito en la furgoneta, cerca de Tennant Creek",
        "hero": ("2019-04-11-tennant-rocas", "Rocas gigantes redondas y anaranjadas apiladas unas sobre otras al atardecer, bajo un cielo azul intenso", "50% 70%"),
        "pie_hero": ("Tennant Creek", "Territorio del Norte"),
        "card": ("2019-04-11-tennant-yo", "Con gorra y gafas de sol apoyado en la furgoneta, con el puño en alto delante de las rocas redondas"),
        "teaser": ("Próximo capítulo", "Katherine, el desierto se vuelve verde."),
    },
    {
        "slug": "katherine-el-desierto-se-vuelve-verde",
        "cap": 88,
        "fecha": "2019-04-12", "fecha_txt": "12 de abril de 2019",
        "titulo": "Katherine, el desierto se vuelve verde",
        "lead": "Después de días de tierra roja, el paisaje cambia de golpe: árboles, hierba verde y un río que se abre paso entre paredes de roca. En Katherine, a un paso de Darwin, subo a lo alto de la garganta a mirar el agua desde arriba.",
        "desc": "12 de abril de 2019: Katherine, en el Territorio del Norte, en el último tramo de la ruta por el desierto hacia Darwin. Caminata hasta los miradores sobre la garganta del río Katherine. Capítulo 88 del diario.",
        "resumen": "El desierto se vuelve verde en Katherine: la garganta del río desde lo alto, a un paso de Darwin.",
        "desde": "Escrito en Katherine, ya cerca de Darwin",
        "hero": ("2019-04-12-katherine-garganta", "Un río marrón serpenteando entre paredes de roca cubiertas de vegetación verde, visto desde lo alto bajo un cielo azul", "50% 60%"),
        "pie_hero": ("Katherine", "Territorio del Norte"),
        "card": ("2019-04-12-katherine-mirador", "De espaldas con un pie sobre una roca mirando la garganta del río Katherine desde arriba"),
        "teaser": ("Próximo capítulo", "Darwin, fin de la carretera."),
    },
    {
        "slug": "darwin-fin-de-la-carretera",
        "cap": 89,
        "fecha": "2019-04-13", "fecha_txt": "13 de abril de 2019",
        "titulo": "Darwin, fin de la carretera",
        "lead": "Miles de kilómetros desde Melbourne y, por fin, el mar otra vez. Llego a Darwin, en la punta norte de Australia, entrego la furgoneta y me quedo en un hostel esperando una respuesta. Un trabajo en Uluru, unos meses más en Australia... o un mensaje desde España que lo puede cambiar todo.",
        "desc": "Del 13 al 29 de abril de 2019: llegada a Darwin, fin de la ruta en furgoneta desde Melbourne. La entrega de la furgoneta, dos semanas en un hostel, la luna sobre el puerto, una entrevista para trabajar en un resort de Uluru y un mensaje de Hortensia, desde una startup de Valencia, que cambiaría el rumbo. Capítulo 89 del diario.",
        "resumen": "Fin de la carretera en Darwin: una entrevista para Uluru que no salió y un mensaje desde Valencia que lo cambió todo.",
        "desde": "Escrito en un hostel de Darwin",
        "hero": ("2019-04-13-darwin-luna-noche", "Un remolcador iluminado en el puerto de Darwin de noche, con una luna naranja enorme sobre el horizonte", "50% 55%"),
        "pie_hero": ("Darwin", "Territorio del Norte"),
        "card": ("2019-04-13-darwin-puerto", "El puerto deportivo de Darwin con veleros y yates amarrados en agua turquesa"),
        "teaser": ("Próximo capítulo", "Vuelta a Brisbane."),
    },
    {
        "slug": "brisbane-quince-dias-para-decidir",
        "cap": 90,
        "fecha": "2019-04-30", "fecha_txt": "Finales de abril de 2019",
        "titulo": "Brisbane, quince días para decidir",
        "lead": "Vuelo de Darwin a Brisbane, a casa de Fran y Javi, mis amigos chilenos. Quince días para buscar trabajo, hacer entrevistas con Valencia por videollamada y despedirme de la gente que me ha hecho sentir en casa. Y al final, la decisión más difícil de todo el viaje.",
        "desc": "Finales de abril y mayo de 2019: quince días en Brisbane en casa de Fran y Javi, amigos chilenos, buscando trabajo en Australia mientras hacía entrevistas con Streamloots. Despedidas con Nina, Lochie y Mikki, y la decisión de volver a España pasando antes por el sudeste asiático. Capítulo 90 del diario.",
        "resumen": "Quince días en Brisbane entre entrevistas, despedidas y la decisión de volver a España.",
        "desde": "Escrito en Brisbane, en casa de amigos",
        "hero": ("2019-04-30-brisbane-batidos", "Selfie sonriendo con Nina, brindando con un batido de mango y un café helado con nata en una cafetería", "50% 40%"),
        "pie_hero": ("Brisbane", "Queensland"),
        "card": ("2019-04-30-brisbane-noche-casa", "Selfie de noche con cinco amigos alrededor de una mesa de madera en un patio"),
        "teaser": ("Próximo capítulo", "Bali."),
    },
    {
        "slug": "bali-uluwatu-y-sus-monos",
        "cap": 91,
        "fecha": "2019-05-13", "fecha_txt": "Mayo de 2019",
        "titulo": "Bali: Uluwatu y sus monos",
        "lead": "Adiós, Australia. Hola, Bali. Primera parada en el sudeste asiático, donde me espera Héctor. Y primera excursión: un templo colgado de un acantilado sobre el Índico, un sarong morado obligatorio y unos monos que no respetan nada, ni siquiera tu botella de agua.",
        "desc": "Mayo de 2019: llegada a Bali, primera parada del viaje por el sudeste asiático antes de volver a España, y reencuentro con Héctor. Visita al templo de Uluwatu, sobre los acantilados del Índico, con sarong y monos. Capítulo 91 del diario.",
        "resumen": "Llegada a Bali y templo de Uluwatu: acantilados sobre el Índico, sarong morado y monos ladrones.",
        "desde": "Escrito en Bali",
        "hero": ("2019-05-13-uluwatu-templo", "Un templo balinés en lo alto de un acantilado verde sobre el océano azul, con olas rompiendo abajo", "50% 45%"),
        "pie_hero": ("Uluwatu", "Bali, Indonesia"),
        "card": ("2019-05-13-uluwatu-sarong", "Con un sarong morado y gafas de sol apoyado en un muro de piedra sobre el acantilado y el océano"),
        "teaser": ('Próximo capítulo', 'Un templo sobre el mar y una bendición inesperada.'),
    },
    {
        "slug": "bali-tanah-lot-el-templo-del-mar",
        "cap": 92,
        "fecha": "2019-05-14", "fecha_txt": "Mayo de 2019",
        "titulo": "Bali: Tanah Lot, el templo del mar",
        "lead": "Un mercado de recuerdos, un dragón de colores guardando unas escaleras, olas rompiendo contra la roca y un templo sobre un islote al que solo se llega con la marea baja. Y allí, en una cueva, una bendición que no esperaba.",
        "desc": "Mayo de 2019: Tanah Lot, en Bali. El mercado de recuerdos, las escaleras del dragón, las olas sobre las rocas, el templo en el islote con marea baja y una bendición con agua en una cueva. Capítulo 92 del diario.",
        "resumen": "Tanah Lot: mercado, dragones, olas, un templo en el mar y una bendición en una cueva.",
        "desde": "Escrito en Bali",
        "hero": ("2019-05-14-tanahlot-templo", "El templo de Tanah Lot sobre un islote de roca con árboles, con la marea baja y el sol reflejado en el mar", "50% 55%"),
        "pie_hero": ("Tanah Lot", "Bali, Indonesia"),
        "card": ("2019-05-14-tanahlot-brazos", "De espaldas con los brazos en alto frente al templo de roca de Tanah Lot, con una ola rompiendo detrás"),
        "teaser": ('Próximo capítulo', 'Un templo que flota en un lago de montaña.'),
    },
    {
        "slug": "bali-un-templo-que-flota-en-el-lago",
        "cap": 93,
        "fecha": "2019-05-15", "fecha_txt": "Mayo de 2019",
        "titulo": "Bali: un templo que flota en el lago",
        "lead": "Subimos a las montañas del centro de Bali, donde hace fresco y las nubes se enganchan en los volcanes. Allí, a orillas de un lago, hay un templo que parece flotar sobre el agua: Ulun Danu Bratan.",
        "desc": "Mayo de 2019: el templo de Ulun Danu Bratan, a orillas del lago Bratan, en las montañas de Bali. Pagodas sobre el agua, jardines, barcas de colores y un arco de roca junto al lago. Capítulo 93 del diario.",
        "resumen": "Ulun Danu Bratan: pagodas sobre un lago de montaña, entre nubes, jardines y barcas de colores.",
        "desde": "Escrito en Bali, en las montañas",
        "hero": ("2019-05-15-bratan-pagoda", "La pagoda de once tejados de Ulun Danu Bratan sobre el agua del lago, con jardines y estatuas en primer plano", "50% 50%"),
        "pie_hero": ("Ulun Danu Bratan", "Bali, Indonesia"),
        "card": ("2019-05-15-bratan-lago", "De pie junto al lago con las pagodas del templo y la montaña cubierta de bosque detrás"),
        "teaser": ('Próximo capítulo', 'Besakih, el templo madre.'),
    },
    {
        "slug": "bali-besakih-el-templo-madre",
        "cap": 94,
        "fecha": "2019-05-16", "fecha_txt": "Mayo de 2019",
        "titulo": "Bali: Besakih, el templo madre",
        "lead": "En la ladera del volcán más alto de Bali hay un templo que en realidad son decenas: escalinatas, puertas partidas, pagodas negras que se cuentan por docenas y fieles subiendo con ofrendas en la cabeza. Sarong verde puesto, Héctor y yo subimos a Besakih.",
        "desc": "Mayo de 2019: Besakih, el templo madre de Bali, en la ladera del monte Agung, con Héctor. Escalinatas, puertas partidas, pagodas, sarongs verdes y procesiones de fieles con ofrendas. Capítulo 94 del diario.",
        "resumen": "Besakih, el templo madre de Bali: escalinatas, pagodas negras y procesiones de ofrendas.",
        "desde": "Escrito en Bali",
        "hero": ("2019-05-16-besakih-templo", "El complejo de Besakih con escalinatas, pagodas negras, sombrillas blancas y estatuas envueltas en tela amarilla", "50% 50%"),
        "pie_hero": ("Besakih", "Bali, Indonesia"),
        "card": ("2019-05-16-besakih-hector", "Con Héctor abrazados en el césped, los dos con sarongs verdes y gafas de sol, con el templo detrás"),
        "teaser": ('Próximo capítulo', 'Madrugón para ver las terrazas de arroz.'),
    },
    {
        "slug": "bali-las-terrazas-de-arroz-de-tegallalang",
        "cap": 95,
        "fecha": "2019-05-17", "fecha_txt": "Mayo de 2019",
        "titulo": "Bali: las terrazas de arroz de Tegallalang",
        "lead": "Madrugón para llegar antes que nadie. Con la niebla todavía pegada a las palmeras, las terrazas de arroz de Tegallalang bajan por la ladera como escalones gigantes. Y a mediodía, el mismo valle a pleno sol, con un campesino descansando junto a sus cestas.",
        "desc": "Mayo de 2019: las terrazas de arroz de Tegallalang, cerca de Ubud, en Bali. Amanecer con niebla entre palmeras, columpios sobre el valle, arrozales recién cosechados y un campesino con sus cestas. Capítulo 95 del diario.",
        "resumen": "Las terrazas de arroz de Tegallalang, del amanecer con niebla al mediodía a pleno sol.",
        "desde": "Escrito en Ubud",
        "hero": ("2019-05-17-tegallalang-sentado", "De espaldas sentado en lo alto de las terrazas de arroz, con palmeras y niebla al fondo", "50% 50%"),
        "pie_hero": ("Tegallalang", "Bali, Indonesia"),
        "card": ("2019-05-17-tegallalang-sol", "Las terrazas de arroz de Tegallalang a pleno sol, verdes y escalonadas entre palmeras"),
        "teaser": ('Próximo capítulo', 'Bali en moto. Y una llamada que lo cambia todo.'),
    },
    {
        "slug": "bali-sobre-dos-ruedas",
        "cap": 96,
        "fecha": "2019-05-18", "fecha_txt": "Mayo de 2019",
        "titulo": "Bali sobre dos ruedas",
        "lead": "En Bali, el que no va en moto no va a ningún sitio. Así que casco, gafas de sol y a meterse en el tráfico. Arrozales al atardecer, un coco, una tabla de surf con Héctor y, entre medias, la llamada que lo cambia todo: me quieren en Valencia.",
        "desc": "Mayo de 2019: recorriendo Bali en moto con Héctor. El tráfico, los arrozales al atardecer, un coco junto al agua, una tarde de surf y la última entrevista con Streamloots, que me ofrece incorporarme en Valencia. Capítulo 96 del diario.",
        "resumen": "Bali en moto, una tabla de surf y la llamada de Streamloots: me quieren en Valencia.",
        "desde": "Escrito en Bali, con casco",
        "hero": ("2019-05-18-moto-arrozal", "Subido a una moto con los brazos abiertos delante de un arrozal verde al atardecer", "50% 55%"),
        "pie_hero": ("Bali", "Indonesia"),
        "card": ("2019-05-18-moto-surf", "Con Héctor a los lados de una tabla de surf larga, con palmeras detrás"),
        "teaser": ('Próximo capítulo', 'Un mes más de viaje. Primera parada: Singapur.'),
    },
    {
        "slug": "singapur-tres-religiones-en-una-manana",
        "cap": 97,
        "fecha": "2019-05-22", "fecha_txt": "Mayo de 2019",
        "titulo": "Singapur: tres religiones en una mañana",
        "lead": "Me despido de Bali y de Héctor y vuelo solo a Singapur. Primera mañana en la ciudad: una mezquita con cúpula dorada en pleno Ramadán, un templo hindú con cientos de dioses de colores en el tejado y un templo budista rojo y dorado donde se reza en silencio. Todo a unas calles de distancia.",
        "desc": "Mayo de 2019: llegada a Singapur, viajando solo desde Bali. La mezquita del Sultán durante el Ramadán, el templo hindú de Sri Mariamman, el templo budista del Diente de Buda y las calles de Chinatown. Capítulo 97 del diario.",
        "resumen": "Primer día en Singapur: mezquita, templo hindú, templo budista y Chinatown, a unas calles de distancia.",
        "desde": "Escrito en Singapur",
        "hero": ("2019-05-22-singapur-buda-fuera", "El templo budista del Diente de Buda, un edificio rojo de varios pisos con tejados curvos, entre rascacielos de Singapur", "50% 45%"),
        "pie_hero": ("Singapur", "Sudeste asiático"),
        "card": ("2019-05-22-singapur-mezquita-dentro", "De pie dentro de la mezquita del Sultán, con un sarong largo y la sala de oración verde y dorada detrás"),
        "teaser": ('Próximo capítulo', 'Un león que escupe agua y un barco en lo alto de tres torres.'),
    },
    {
        "slug": "singapur-el-leon-que-escupe-agua",
        "cap": 98,
        "fecha": "2019-05-23", "fecha_txt": "Mayo de 2019",
        "titulo": "Singapur: el león que escupe agua",
        "lead": "Un paseo por el río hasta la bahía: niños de bronce lanzándose al agua, un teatro colonial blanco, un edificio con forma de fruta llena de pinchos, un león con cola de pez escupiendo agua y, al otro lado, tres torres con un barco encima.",
        "desc": "Mayo de 2019: paseo por el río de Singapur y Marina Bay. La escultura de los niños que se lanzan al río, el Victoria Theatre, la Esplanade, el Merlion y el Marina Bay Sands. Capítulo 98 del diario.",
        "resumen": "El río y Marina Bay: el Merlion, la Esplanade y el Marina Bay Sands.",
        "desde": "Escrito en Singapur",
        "hero": ("2019-05-23-singapur-mbs", "El Marina Bay Sands, tres torres de cristal unidas por una plataforma con forma de barco, junto al museo con forma de flor de loto, sobre la bahía", "50% 45%"),
        "pie_hero": ("Marina Bay", "Singapur"),
        "card": ("2019-05-23-singapur-merlion-brazos", "De espaldas con los brazos abiertos frente al Merlion escupiendo agua, con rascacielos detrás"),
        "teaser": ('Próximo capítulo', 'Jardines bajo cristal y Singapur iluminada.'),
    },
    {
        "slug": "singapur-jardines-bajo-cristal-y-noches-de-luz",
        "cap": 99,
        "fecha": "2019-05-24", "fecha_txt": "Mayo de 2019",
        "titulo": "Singapur: jardines bajo cristal y noches de luz",
        "lead": "Plantas carnívoras gigantes, un molino holandés y vacas entre tulipanes, todo dentro de una cúpula de cristal en pleno trópico. Después, murales de colores en el barrio árabe. Y cuando cae el sol, Singapur se enciende.",
        "desc": "Mayo de 2019: Gardens by the Bay en Singapur, con sus cúpulas de cristal, plantas carnívoras y un jardín holandés de tulipanes. El barrio de Kampong Glam, sus murales y la mezquita del Sultán de noche, y Marina Bay iluminada. Capítulo 99 del diario.",
        "resumen": "Jardines bajo cúpulas de cristal, murales en Kampong Glam y Marina Bay iluminada de noche.",
        "desde": "Escrito en Singapur, en mi última noche",
        "hero": ("2019-05-24-singapur-noche-loto", "El museo con forma de flor de loto iluminado en violeta al anochecer, con los rascacielos encendidos reflejados en la bahía", "50% 55%"),
        "pie_hero": ("Singapur", "Sudeste asiático"),
        "card": ("2019-05-24-singapur-molino", "Un molino holandés de piedra rodeado de rosas bajo una cúpula de cristal"),
        "teaser": ('Próximo capítulo', 'Vietnam. Y un hotel de cinco estrellas por error.'),
    },
    {
        "slug": "hanoi-cinco-estrellas-por-error",
        "cap": 100,
        "fecha": "2019-05-25", "fecha_txt": "Mayo de 2019",
        "titulo": "Hanói: cinco estrellas por error",
        "lead": "Llego a Vietnam de noche, cansado, con la reserva de un hostel baratísimo. El taxista me deja en la puerta de un hotel de cinco estrellas con el mismo nombre, y el personal sale a recogerme las maletas. Era un error. Pero, a ese precio, no pensaba corregirlo esa noche. Y al día siguiente, un tren pasando a un palmo de las casas.",
        "desc": "Mayo de 2019: llegada a Hanói, en Vietnam. Una noche en un hotel de cinco estrellas por una confusión de nombres, un free tour en español, el mercado, la calle del tren, el café Đinh y el lago Hoan Kiem. Capítulo 100 del diario.",
        "resumen": "Una noche de cinco estrellas por error, un free tour en español y un tren rozando las casas de Hanói.",
        "desde": "Escrito en Hanói",
        "hero": ("2019-05-26-hanoi-tren-pasa", "Una locomotora roja pasando por una calle estrechísima de Hanói, rozando las terrazas de un café, con gente haciendo fotos", "50% 50%"),
        "pie_hero": ("Hanói", "Vietnam"),
        "card": ("2019-05-26-hanoi-tren-yo", "De pie sobre las vías del tren en una calle estrecha de Hanói, entre casas y terrazas"),
        "teaser": ('Próximo capítulo', 'Pagodas, un mausoleo y amigos nuevos.'),
    },
    {
        "slug": "hanoi-pagodas-mausoleos-y-amigos-nuevos",
        "cap": 101,
        "fecha": "2019-05-26", "fecha_txt": "Mayo de 2019",
        "titulo": "Hanói: pagodas, mausoleos y amigos nuevos",
        "lead": "Una pagoda roja junto a un lago, farolillos colgando de los árboles, un palacio amarillo y el mausoleo de Ho Chi Minh. Y por las noches, cervezas en la calle con los chicos que conocí en el free tour. Viajar solo dura poco cuando el camino te junta con gente así.",
        "desc": "Mayo de 2019: Hanói con los amigos del free tour. La pagoda de Tran Quoc en el lago del Oeste, el palacio presidencial, el mausoleo de Ho Chi Minh y noches de cena y cervezas en la calle. Capítulo 101 del diario.",
        "resumen": "La pagoda de Tran Quoc, el mausoleo de Ho Chi Minh y noches de cervezas con amigos nuevos.",
        "desde": "Escrito en Hanói",
        "hero": ("2019-05-27-hanoi-tranquoc", "La pagoda de Tran Quoc, una torre roja de varios pisos entre árboles junto a un lago, con farolillos y banderas", "50% 55%"),
        "pie_hero": ("Hanói", "Vietnam"),
        "card": ("2019-05-27-hanoi-mausoleo-yo", "De pie delante del mausoleo de Ho Chi Minh, un edificio de piedra gris con columnas y coronas de flores"),
        "teaser": ('Próximo capítulo', 'Ha Long Bay: mil islas de piedra.'),
    },
    {
        "slug": "halong-bay-mil-islas-de-piedra",
        "cap": 102,
        "fecha": "2019-05-27", "fecha_txt": "Mayo de 2019",
        "titulo": "Ha Long Bay: mil islas de piedra",
        "lead": "Un día en barco por la bahía de Ha Long con los chicos del free tour. Cientos de islas de roca caliza saliendo del agua, una subida a un mirador sobre una cueva y una comida en el barco con viajeros de medio mundo.",
        "desc": "Mayo de 2019: excursión de un día a la bahía de Ha Long desde Hanói, con los amigos del free tour. Barco entre islotes de roca caliza, subida a un mirador junto a una cueva y comida a bordo. Capítulo 102 del diario.",
        "resumen": "Un día en barco por Ha Long Bay, entre cientos de islas de roca caliza, con los amigos del free tour.",
        "desde": "Escrito en Hanói, de vuelta de la bahía",
        "hero": ("2019-05-28-halong-vista", "La bahía de Ha Long desde lo alto: islotes de roca cubiertos de selva sobre agua verde, con barcos turísticos amarrados y navegando", "50% 55%"),
        "pie_hero": ("Ha Long Bay", "Vietnam"),
        "card": ("2019-05-28-halong-trio", "Con dos amigos en la cubierta del barco, abrazados, con las islas de roca de Ha Long detrás"),
        "teaser": ('Próximo capítulo', 'Cientos de escalones hasta lo alto de Ninh Binh.'),
    },
    {
        "slug": "ninh-binh-escaleras-al-cielo",
        "cap": 103,
        "fecha": "2019-05-28", "fecha_txt": "Mayo de 2019",
        "titulo": "Ninh Binh: escaleras al cielo",
        "lead": "Cientos de escalones entre dragones de piedra hasta lo alto de una montaña, con un río serpenteando entre arrozales allá abajo. Después, bicicleta, un columpio frente al lago y una barca de remos entre montañas cubiertas de selva. Ninh Binh, la Ha Long de tierra adentro.",
        "desc": "Mayo de 2019: un día en Ninh Binh, en Vietnam, con los amigos del free tour. La subida a Hang Múa entre dragones de piedra, la pagoda en lo alto, bicicleta, barca de remos con sombrero cónico y los miradores de Trang An. Capítulo 103 del diario.",
        "resumen": "Escaleras entre dragones, una pagoda en la cima, barca entre montañas y los miradores de Trang An.",
        "desde": "Escrito en Ninh Binh",
        "hero": ("2019-05-29-ninhbinh-mirador-rio", "Sentado en un muro de piedra en lo alto de la montaña, con un río serpenteando entre montañas de roca cubiertas de selva y arrozales", "50% 55%"),
        "pie_hero": ("Ninh Binh", "Vietnam"),
        "card": ("2019-05-29-ninhbinh-trangan-mirador", "De espaldas con sombrero cónico en un mirador, con un río verde entre montañas de roca envueltas en bruma"),
        "teaser": ('Próximo capítulo', 'Hue, la antigua capital imperial.'),
    },
    {
        "slug": "hue-la-pagoda-junto-al-rio-del-perfume",
        "cap": 104,
        "fecha": "2019-05-29", "fecha_txt": "Mayo de 2019",
        "titulo": "Hue: la pagoda junto al río del Perfume",
        "lead": "Vuelo de Hanói a Hue, la antigua capital imperial de Vietnam. Antes de reunirme con los chicos, una mañana a solas: una torre de siete pisos sobre el río del Perfume, barcas con cabeza de dragón y un coche azul con una historia que pone la piel de gallina.",
        "desc": "Mayo de 2019: llegada a Hue, en el centro de Vietnam. La pagoda de Thien Mu junto al río del Perfume, sus barcas dragón y el coche del monje Thich Quang Duc. Capítulo 104 del diario.",
        "resumen": "Hue, la antigua capital: la pagoda de Thien Mu, el río del Perfume y el coche azul del monje.",
        "desde": "Escrito en Hue",
        "hero": ("2019-05-31-hue-rio", "Una barca dragón de colores amarrada en el río del Perfume, con otras barcas y montañas verdes reflejadas en el agua", "50% 60%"),
        "pie_hero": ("Hue", "Vietnam"),
        "card": ("2019-05-31-hue-pagoda-yo", "Junto a un incensario de bronce delante de una pagoda de piedra de varios pisos rodeada de pinos"),
        "teaser": ("Próximo capítulo", "Hue en moto."),
    },
    {
        "slug": "hue-el-parque-acuatico-abandonado",
        "cap": 105,
        "fecha": "2019-05-29", "fecha_txt": "Mayo de 2019",
        "titulo": "Hue: el parque acuático abandonado",
        "lead": "Nos reunimos, alquilamos unas motos y nos metemos en el bosque a las afueras de Hue. Allí, en mitad de un lago, nos espera un dragón gigante de hormigón. Es lo que queda de un parque acuático abandonado: toboganes que acaban en agua verde, piscinas vacías y grafitis por todas partes.",
        "desc": "Mayo de 2019: en moto por Hue con los amigos del free tour hasta el parque acuático abandonado de Ho Thuy Tien. El dragón gigante sobre el lago, toboganes entre palmeras, piscinas vacías y gradas comidas por la vegetación. Capítulo 105 del diario.",
        "resumen": "En moto hasta un parque acuático abandonado en Hue: un dragón gigante en el lago y toboganes tragados por la selva.",
        "desde": "Escrito en Hue",
        "hero": ("2019-06-01-hue-parque-dragon-lago", "Un dragón gigante de hormigón con la boca abierta sobre una cúpula con grafitis, en mitad de un lago rodeado de pinos", "50% 50%"),
        "pie_hero": ("Hue", "Vietnam"),
        "card": ("2019-06-01-hue-parque-puente-yo", "De espaldas con mochila caminando por un puente de piedra hacia un dragón gigante de hormigón"),
        "teaser": ('Próximo capítulo', 'Las tumbas de los emperadores.'),
    },
    {
        "slug": "hue-la-tumba-de-khai-dinh",
        "cap": 106,
        "fecha": "2019-05-30", "fecha_txt": "Mayo de 2019",
        "titulo": "Hue: las tumbas de los emperadores",
        "lead": "Hue es famosa por las tumbas de sus emperadores, y nos lanzamos en moto a verlas. La de Khai Dinh: piedra negra, dragones y mandarines por fuera, y una explosión de mosaicos por dentro. Y la de Tu Duc: un jardín de lotos, pinos y pabellones sobre el agua, hecho para disfrutar en vida.",
        "desc": "Mayo de 2019: ruta en moto por las tumbas imperiales de Hue con los amigos del free tour. La tumba de Khai Dinh, con sus mandarines de piedra y la sala de mosaicos, y la tumba de Tu Duc, con su lago de lotos y pabellones. Capítulo 106 del diario.",
        "resumen": "Las tumbas de Khai Dinh y Tu Duc: mandarines de piedra, mosaicos y un lago de lotos.",
        "desde": "Escrito en Hue",
        "hero": ("2019-06-02-hue-khaidinh-estatua", "Una estatua dorada de un emperador sentado bajo un dosel, en una sala cubierta de mosaicos de cristal y porcelana", "50% 40%"),
        "pie_hero": ("Hue", "Vietnam"),
        "card": ("2019-06-02-hue-khaidinh-pabellon-yo", "De pie en la escalera de un pabellón de piedra negra con columnas talladas y dragones en el tejado"),
        "teaser": ('Próximo capítulo', 'La ciudad prohibida de Hue.'),
    },
    {
        "slug": "hue-la-ciudad-imperial",
        "cap": 107,
        "fecha": "2019-05-30", "fecha_txt": "Mayo de 2019",
        "titulo": "Hue: la ciudad imperial",
        "lead": "Murallas, fosos y una puerta monumental con tejados de dragones. Dentro, la que fue la ciudad prohibida de los emperadores de Vietnam: estanques de lotos, árboles podados como paraguas y, frente a la muralla, una bandera enorme ondeando contra el cielo azul.",
        "desc": "Mayo de 2019: la ciudadela imperial de Hue y su ciudad prohibida. La puerta de Ngo Mon, la torre de la bandera, los estanques de lotos y los jardines de la antigua residencia de los emperadores de Vietnam. Capítulo 107 del diario.",
        "resumen": "La ciudadela imperial de Hue: la puerta de Ngo Mon, la torre de la bandera y estanques de lotos.",
        "desde": "Escrito en Hue",
        "hero": ("2019-06-03-hue-ciudadela-puerta", "Con los brazos abiertos delante de la puerta de Ngo Mon, con tejados de dragones y pabellones sobre una muralla de piedra", "50% 45%"),
        "pie_hero": ("Hue", "Vietnam"),
        "card": ("2019-06-03-hue-ciudadela-bandera", "De pie en una explanada delante de la torre de la bandera, con la bandera de Vietnam ondeando y nubes blancas"),
        "teaser": ('Próximo capítulo', 'Un autobús litera, un timo y un hotel para quedarse.'),
    },
    {
        "slug": "hoi-an-timo-a-la-llegada-y-un-hotel-para-quedarse",
        "cap": 108,
        "fecha": "2019-05-31", "fecha_txt": "Mayo de 2019",
        "titulo": "Hoi An: timo a la llegada y un hotel para quedarse",
        "lead": "Una noche tumbado en un autobús litera, dos mototaxistas que no saben dónde está mi hotel y me cobran cinco veces más de lo que vale el viaje. Hoi An empezó torcido. Pero luego llegó el hotel: bañera enorme, kimono, playa y precios de risa. Tan a gusto, que me quedé una noche más.",
        "desc": "Mayo de 2019: de Hue a Hoi An en autobús nocturno con literas, un timo de mototaxistas a la llegada y unos días de descanso en un hotel con bañera, playa, moto alquilada y cenas baratas. Capítulo 108 del diario.",
        "resumen": "Autobús litera, un timo de mototaxistas y un hotel tan bueno que me quedé una noche más.",
        "desde": "Escrito en Hoi An, en remojo",
        "hero": ("2019-06-04-hoian-playa", "Una playa larga de arena blanca con sombrillas de paja, palmeras y el mar azul en calma", "50% 55%"),
        "pie_hero": ("Hoi An", "Vietnam"),
        "card": ("2019-06-04-hoian-espuma", "Sonriendo dentro de una bañera llena de espuma hasta el cuello"),
        "teaser": ("Próximo capítulo", "Hoi An de noche."),
    },
    {
        "slug": "hoi-an-la-ciudad-de-los-farolillos",
        "cap": 109,
        "fecha": "2019-06-01", "fecha_txt": "Junio de 2019",
        "titulo": "Hoi An: la ciudad de los farolillos",
        "lead": "Cuando cae el sol, Hoi An se enciende. Farolillos de seda colgando de los árboles, el río lleno de reflejos de colores, un puente iluminado de oro, casas amarillas de hace siglos y un mercado nocturno que no se acaba nunca.",
        "desc": "Junio de 2019: Hoi An de noche. El casco antiguo con sus casas amarillas, los farolillos de seda, el río iluminado, el mercado nocturno y la puerta del templo de Ba Mu reflejada en el estanque. Capítulo 109 del diario.",
        "resumen": "Hoi An de noche: farolillos, casas amarillas, el río de luces y la puerta de Ba Mu.",
        "desde": "Escrito en Hoi An",
        "hero": ("2019-06-05-hoian-puente", "Un puente iluminado en dorado sobre el río de Hoi An de noche, con farolillos rojos y luces reflejadas en el agua", "50% 55%"),
        "pie_hero": ("Hoi An", "Vietnam"),
        "card": ("2019-06-05-hoian-farolillos", "Farolillos de seda encendidos colgando de las ramas de un árbol de noche"),
        "teaser": ("Próximo capítulo", "Saigón."),
    },
    {
        "slug": "saigon-a-dormir-en-una-capsula",
        "cap": 110,
        "fecha": "2019-06-02", "fecha_txt": "Junio de 2019",
        "titulo": "Saigón: a dormir en una cápsula",
        "lead": "Última parada en Vietnam: Ho Chi Minh, la antigua Saigón. Rascacielos, rotondas con mil motos y, para dormir, una cápsula futurista con luces azules, tele y panel de mandos. Y arriba del todo, una piscina en la azotea. Me enamoré de esta ciudad desde el primer día.",
        "desc": "Junio de 2019: llegada a Ho Chi Minh (Saigón), última parada en Vietnam. Un hotel cápsula con luces de neón, piscina en la azotea y desayuno bufé, y el tráfico de motos del centro. Capítulo 110 del diario.",
        "resumen": "Saigón y un hotel cápsula con luces azules, piscina en la azotea y mil motos en la calle.",
        "desde": "Escrito en Saigón, dentro de una cápsula",
        "hero": ("2019-06-02-saigon-capsula-tele", "El interior de una cápsula de hotel iluminada de azul, con un panel de mandos, un reloj digital y una tele", "50% 50%"),
        "pie_hero": ("Ho Chi Minh", "Vietnam"),
        "card": ("2019-06-02-saigon-rotonda", "Una rotonda llena de motos en el centro de Saigón, con rascacielos y carteles publicitarios"),
        "teaser": ("Próximo capítulo", "Saigón y su historia."),
    },
    {
        "slug": "saigon-la-ciudad-que-me-enamoro",
        "cap": 111,
        "fecha": "2019-06-04", "fecha_txt": "Junio de 2019",
        "titulo": "Saigón, la ciudad que me enamoró",
        "lead": "Una catedral de ladrillo rojo, una oficina de correos que parece una estación de tren, una ópera de estilo francés, un palacio donde terminó una guerra y un museo que te deja en silencio. Saigón es historia en cada esquina. Y yo, cada día, la quería un poco más.",
        "desc": "Junio de 2019: recorriendo Ho Chi Minh (Saigón). La catedral de Notre-Dame, la oficina central de correos, la Ópera, el Palacio de la Reunificación y el Museo de los Vestigios de la Guerra. Capítulo 111 del diario.",
        "resumen": "Catedral, correos, ópera, palacio y un museo de la guerra: la Saigón más cultural.",
        "desde": "Escrito en Saigón",
        "hero": ("2019-06-04-saigon-correos", "La fachada amarilla de la oficina central de correos de Saigón, con un gran reloj sobre la entrada y la bandera de Vietnam", "50% 50%"),
        "pie_hero": ("Ho Chi Minh", "Vietnam"),
        "card": ("2019-06-04-saigon-catedral", "La catedral de Notre-Dame de Saigón, de ladrillo rojo con dos torres, y una estatua de la Virgen delante"),
        "teaser": ("Próximo capítulo", "Los túneles de Cu Chi."),
    },
    {
        "slug": "los-tuneles-de-cu-chi",
        "cap": 112,
        "fecha": "2019-06-05", "fecha_txt": "Junio de 2019",
        "titulo": "Los túneles de Cu Chi",
        "lead": "Excursión desde Saigón a los túneles de Cu Chi, con tres compañeras de furgoneta de lo más simpáticas. En el bosque, un agujero diminuto escondido bajo las hojas. Me meto, cierro la tapa y desaparezco. Literalmente.",
        "desc": "Junio de 2019: excursión desde Saigón a los túneles de Cu Chi en una furgoneta con tres viajeras, una rusa y dos asiáticas amigas de la universidad. La entrada camuflada bajo las hojas, el campamento, las trampas, los túneles por dentro y una comida con amigas nuevas. Capítulo 112 del diario.",
        "resumen": "Los túneles de Cu Chi: una entrada diminuta bajo las hojas en la que me metí hasta desaparecer.",
        "desde": "Escrito en Saigón",
        "hero": ("2019-06-05-cuchi-reaparece", "Riendo, saliendo de un agujero en el suelo del bosque con la tapa cubierta de hojas levantada sobre la cabeza", "50% 45%"),
        "pie_hero": ("Cu Chi", "Vietnam"),
        "card": ("2019-06-05-cuchi-tapa", "Asomando la cabeza desde un agujero en el suelo con una tapa cubierta de hojas sobre la cabeza"),
        "teaser": ("Próximo capítulo", "El delta del Mekong."),
    },
    {
        "slug": "el-delta-del-mekong",
        "cap": 113,
        "fecha": "2019-06-05", "fecha_txt": "Junio de 2019",
        "titulo": "El delta del Mekong",
        "lead": "Después de los túneles, el mismo día, bajamos hasta el delta del Mekong. Un barco con sillones tallados, abejas sin miedo, un carro tirado por un poni, canciones tradicionales y, para terminar, una canoa con sombrero cónico por canales estrechos entre palmeras.",
        "desc": "Junio de 2019: excursión al delta del Mekong con mis compañeras de furgoneta, el mismo día que los túneles de Cu Chi. Barco por el río, una granja de abejas, carro tirado por un poni, música tradicional y canoa por los canales entre palmeras. Capítulo 113 del diario.",
        "resumen": "Barco, abejas, un carro con poni, música tradicional y canoa entre palmeras en el delta del Mekong.",
        "desde": "Escrito en Saigón, de vuelta del delta",
        "hero": ("2019-06-05-mekong-canoa", "Selfie en una canoa estrecha por un canal entre palmeras, todos con sombreros cónicos saludando", "50% 40%"),
        "pie_hero": ("Delta del Mekong", "Vietnam"),
        "card": ("2019-06-05-mekong-carro", "Con mis tres compañeras en un carro con toldo tirado por un poni, en una carretera entre palmeras"),
        "teaser": ("Próximo capítulo", "Bangkok: el Gran Palacio."),
    },
    {
        "slug": "bangkok-el-gran-palacio",
        "cap": 114,
        "fecha": "2019-06-07", "fecha_txt": "Junio de 2019",
        "titulo": "Bangkok: el Gran Palacio",
        "lead": "Último país del viaje. Tailandia. En una semana estaré en un avión de vuelta a España, así que Bangkok tiene que estar a la altura. Y empieza por todo lo alto: un palacio donde hasta los tejados parecen de oro.",
        "desc": "Junio de 2019: llegada a Bangkok, la última etapa del viaje por el sudeste asiático. El Gran Palacio, la estupa dorada, el templo del Buda Esmeralda, el salón del trono de estilo europeo y la guardia real. Capítulo 114 del diario.",
        "resumen": "Último país del viaje: el Gran Palacio de Bangkok, oro por todas partes y un guardia que no parpadea.",
        "desde": "Escrito en Bangkok",
        "hero": ("2019-06-07-bangkok-palacio-esmeralda", "El templo del Buda Esmeralda, con columnas doradas y mosaicos de colores, tejados rematados en puntas doradas y turistas con paraguas", "50% 45%"),
        "pie_hero": ("Bangkok", "Tailandia"),
        "card": ("2019-06-07-bangkok-palacio-guardia", "De pie junto a un guardia real vestido de blanco con casco y fusil, delante de su garita y una estatua de un elefante"),
        "teaser": ("Próximo capítulo", "Wat Pho y el Buda reclinado."),
    },
    {
        "slug": "bangkok-wat-pho-y-el-buda-reclinado",
        "cap": 115,
        "fecha": "2019-06-07", "fecha_txt": "Junio de 2019",
        "titulo": "Bangkok: Wat Pho y el Buda reclinado",
        "lead": "A cinco minutos del Gran Palacio hay un Buda tumbado tan grande que no cabe en ninguna foto. Lo intenté de frente, de lado y desde los pies. Al final me rendí y me hice un selfie con su cabeza al fondo.",
        "desc": "Junio de 2019: el templo de Wat Pho en Bangkok. El Buda reclinado de 46 metros cubierto de pan de oro, las estupas de cerámica, los budas en fila y el salón principal. Capítulo 115 del diario.",
        "resumen": "Un Buda dorado de 46 metros tumbado de lado y un templo lleno de estupas de cerámica.",
        "desde": "Escrito en Bangkok",
        "hero": ("2019-06-07-bangkok-watpho-reclinado", "El Buda reclinado de Wat Pho visto a lo largo, un cuerpo dorado enorme tumbado de lado con la cabeza al fondo", "50% 50%"),
        "pie_hero": ("Bangkok", "Tailandia"),
        "card": ("2019-06-07-bangkok-watpho-cara", "La cara dorada del Buda reclinado vista desde abajo, apoyada sobre la mano, con el techo rojo y dorado detrás"),
        "teaser": ("Próximo capítulo", "Wat Arun, al otro lado del río."),
    },
    {
        "slug": "bangkok-wat-arun-al-otro-lado-del-rio",
        "cap": 116,
        "fecha": "2019-06-07", "fecha_txt": "Junio de 2019",
        "titulo": "Bangkok: Wat Arun, al otro lado del río",
        "lead": "Para terminar el día, cruzar el río Chao Phraya entre barcas de colores hasta el Templo del Amanecer. De lejos parece de piedra blanca. De cerca, está hecho de miles de trocitos de porcelana.",
        "desc": "Junio de 2019: Wat Arun, el Templo del Amanecer de Bangkok, a orillas del río Chao Phraya. Las barcas de colores, la torre cubierta de porcelana con sus demonios guardianes y el Buda del salón principal. Capítulo 116 del diario.",
        "resumen": "El Templo del Amanecer: una torre de porcelana a la orilla del río Chao Phraya.",
        "desde": "Escrito en Bangkok",
        "hero": ("2019-06-07-bangkok-watarun-rio", "Wat Arun a la orilla del río Chao Phraya, con su gran torre blanca, y dos barcas alargadas de colores llenas de gente en primer plano", "50% 50%"),
        "pie_hero": ("Bangkok", "Tailandia"),
        "card": ("2019-06-07-bangkok-watarun-torre", "La torre de Wat Arun vista desde abajo, cubierta de porcelana de colores, con figuras de demonios sosteniendo una de las terrazas"),
        "teaser": ("Próximo capítulo", "Bang Pa-In y un mercado flotante."),
    },
    {
        "slug": "bang-pa-in-y-un-mercado-flotante",
        "cap": 117,
        "fecha": "2019-06-08", "fecha_txt": "Junio de 2019",
        "titulo": "Bang Pa-In y un mercado flotante",
        "lead": "Excursión de un día desde Bangkok. Primera parada, el palacio de verano de los reyes de Siam: un pabellón dorado en medio de un estanque, un faro a rayas y un palacio chino. Después, un mercado donde las tiendas son barcas.",
        "desc": "Junio de 2019: excursión desde Bangkok al palacio real de verano de Bang Pa-In, con su pabellón sobre el agua, la torre a rayas y el palacio chino, y al mercado flotante de Ayothaya. Capítulo 117 del diario.",
        "resumen": "El palacio de verano de Bang Pa-In y un mercado donde se compra desde las barcas.",
        "desde": "Escrito en Bangkok",
        "hero": ("2019-06-08-bangpain-pabellon", "Un pabellón tailandés dorado con tejado de colores en medio de un estanque, reflejado en el agua, con un edificio de columnas blancas detrás", "50% 55%"),
        "pie_hero": ("Bang Pa-In", "Tailandia"),
        "card": ("2019-06-08-bangpain-buganvilla", "Apoyado en una balaustrada blanca junto a una buganvilla, con el pabellón dorado sobre el estanque detrás"),
        "teaser": ("Próximo capítulo", "Ayutthaya, la capital en ruinas."),
    },
    {
        "slug": "ayutthaya-la-capital-en-ruinas",
        "cap": 118,
        "fecha": "2019-06-08", "fecha_txt": "Junio de 2019",
        "titulo": "Ayutthaya, la capital en ruinas",
        "lead": "Una cabeza de Buda atrapada entre las raíces de un árbol, filas de budas sin cabeza, torres de ladrillo rojo y tres estupas que guardan las cenizas de reyes. Ayutthaya fue una de las ciudades más ricas de Asia. Hoy es un campo de ruinas, y es precioso.",
        "desc": "Junio de 2019: las ruinas de Ayutthaya, la antigua capital de Siam. La cabeza de Buda entre las raíces de Wat Mahathat, los budas decapitados, las tres estupas de Wat Phra Si Sanphet y el gran Buda dorado de Wihan Phra Mongkhon Bophit. Capítulo 118 del diario.",
        "resumen": "Una cabeza de Buda entre raíces, budas sin cabeza y tres estupas de reyes en la antigua capital de Siam.",
        "desde": "Escrito en Bangkok, de vuelta de Ayutthaya",
        "hero": ("2019-06-08-ayutthaya-yo-chedis", "De espaldas con la mochila, mirando las tres grandes estupas grises de Wat Phra Si Sanphet entre árboles", "50% 45%"),
        "pie_hero": ("Ayutthaya", "Tailandia"),
        "card": ("2019-06-08-ayutthaya-cabeza-yo", "Sentado con las piernas cruzadas delante de un árbol cuyas raíces rodean una cabeza de Buda de piedra"),
        "teaser": ("Próximo capítulo", "Railay, el último paraíso."),
    },
    {
        "slug": "railay-el-ultimo-paraiso",
        "cap": 119,
        "fecha": "2019-06-09", "fecha_txt": "Junio de 2019",
        "titulo": "Railay, el último paraíso",
        "lead": "Avión de Bangkok a Krabi, barca de madera hasta Railay y un resort para mis últimas noches de viaje. Paredes de roca que salen del mar, arena blanca y agua verde. Si el viaje tiene que terminar, que termine aquí.",
        "desc": "Junio de 2019: vuelo de Bangkok a Krabi y barca hasta Railay Beach, donde paso mis últimas noches del viaje en un resort, entre acantilados de roca caliza y playas de arena blanca. Capítulo 119 del diario.",
        "resumen": "Mis últimas noches de viaje: barca de madera, acantilados sobre el mar y la playa de Railay.",
        "desde": "Escrito en Railay",
        "hero": ("2019-06-09-railay-playa", "La playa de Railay con arena blanca, barcas de cola larga en la orilla y una enorme pared de roca caliza cubierta de selva", "50% 45%"),
        "pie_hero": ("Railay", "Krabi, Tailandia"),
        "card": ("2019-06-09-railay-llegada", "La proa de una barca de madera con borde azul avanzando por agua verde hacia una costa de acantilados"),
        "teaser": ("Próximo capítulo", "El tour de las cuatro islas."),
    },
    {
        "slug": "el-tour-de-las-cuatro-islas",
        "cap": 120,
        "fecha": "2019-06-10", "fecha_txt": "Junio de 2019",
        "titulo": "El tour de las cuatro islas",
        "lead": "Un día entero saltando de isla en isla por el mar de Andamán. Acantilados que caen al agua, una cueva llena de ofrendas muy poco convencionales, islotes de postal y yo, en bañador, sin pensar en nada más.",
        "desc": "Junio de 2019: tour de las cuatro islas desde Railay. Acantilados sobre el agua, la cueva de Phra Nang con sus ofrendas, islotes de roca caliza y un día entero en barca por el mar de Andamán. Capítulo 120 del diario.",
        "resumen": "Acantilados, una cueva de ofrendas curiosas e islotes de postal: un día entero en el mar de Andamán.",
        "desde": "Escrito en Railay",
        "hero": ("2019-06-10-islas-islotes", "Dos islotes de roca caliza cubiertos de selva en medio de un mar turquesa, con una lancha pasando por delante", "50% 50%"),
        "pie_hero": ("Mar de Andamán", "Krabi, Tailandia"),
        "card": ("2019-06-10-islas-lancha-risa", "Sonriendo sentado en la borda de una lancha, en bañador, con una isla verde en el mar detrás"),
        "teaser": ("Próximo capítulo", "Krabi, el último día en Tailandia."),
    },
    {
        "slug": "krabi-el-ultimo-dia-en-tailandia",
        "cap": 121,
        "fecha": "2019-06-13", "fecha_txt": "Junio de 2019",
        "titulo": "Krabi, el último día en Tailandia",
        "lead": "Penúltimo día. Una excursión por Krabi, un templo blanco en lo alto de una escalinata de serpientes doradas y un vuelo de vuelta a Bangkok. Mañana, después de más de año y medio fuera, cojo el avión a casa.",
        "desc": "Junio de 2019: último día en Tailandia. Excursión por Krabi, el templo blanco Wat Kaew Korawaram y vuelo a Bangkok para pasar allí la última noche antes de volver a España. Capítulo 121 del diario.",
        "resumen": "Un templo blanco en Krabi, un vuelo a Bangkok y la última noche lejos de casa.",
        "desde": "Escrito en Bangkok, la última noche",
        "hero": ("2019-06-13-krabi-templo", "Una escalinata blanca con barandillas de serpientes doradas que sube hasta un templo blanco con tejado azul, entre farolas y árboles", "50% 55%"),
        "pie_hero": ("Krabi", "Tailandia"),
        "card": ("2019-06-13-krabi-selfie", "Selfie sonriendo con gafas de sol, mochila y camiseta de Nueva Zelanda delante de un templo blanco"),
        "teaser": ("Próximo capítulo", "Volver a casa."),
    },
    {
        "slug": "volver-a-casa",
        "cap": 122,
        "fecha": "2019-06-14", "fecha_txt": "Junio de 2019",
        "titulo": "Volver a casa",
        "lead": "Bangkok, Moscú, Madrid. Dos aviones, una maleta que se queda por el camino, mi familia esperándome en el aeropuerto un viernes por la noche y mi padre, recuperado, otra vez a mi lado. Se acaba la Working Holiday. Y empieza algo que todavía no sé ni cómo llamar.",
        "desc": "Junio de 2019: vuelta a España con Aeroflot vía Moscú, la maleta que se quedó en la escala, la llegada a Madrid con la familia esperando, el fin de semana juntos y el AVE a Valencia para empezar en Streamloots. Último capítulo de la etapa Working Holiday. Capítulo 122 del diario.",
        "resumen": "Moscú, una maleta perdida, mi familia en Barajas y un AVE a Valencia: el final de la Working Holiday.",
        "desde": "Escrito en Madrid",
        "hero": ("2019-06-15-madrid-parque", "Con familia en un parque de Madrid, una mujer con un bebé en brazos y un chico con gafas, entre árboles", "50% 30%"),
        "pie_hero": ("Madrid", "España"),
        "card": ("2019-06-15-madrid-azotea", "Selfie de cuatro personas, entre ellas mi padre, sonriendo en una azotea con los tejados de Madrid detrás"),
        "teaser": ("Fin de la etapa", "Gracias por leer hasta aquí."),
    },
]


# ---------------- Working Holiday (etapa cerrada) ----------------
# ARTICULOS es el diario de la Working Holiday: está COMPLETO (122 capítulos). No se añaden más.
WHV_N = len(ARTICULOS)
WHV_ETAPAS = [
    ("Nueva Zelanda", "Noviembre de 2017 a julio de 2018", 1, 43,
     "La llegada a Auckland, las cocinas, la ruta por la isla Sur y un último viaje antes de cruzar a Australia."),
    ("Australia: Sídney, Brisbane y Tangalooma", "Julio de 2018 a marzo de 2019", 44, 62,
     "Empezar de cero en Brisbane y casi seis meses de camarero en una isla de arena."),
    ("Australia: la costa este", "Marzo de 2019", 63, 83,
     "De Cairns a Melbourne en furgoneta con Héctor."),
    ("Australia: el desierto y la decisión", "Abril y mayo de 2019", 84, 90,
     "Solo hasta Darwin, un trabajo que no llegó y un mensaje desde Valencia."),
    ("Bali y Singapur", "Mayo de 2019", 91, 99,
     "Templos, arrozales, una moto y la oferta de Streamloots."),
    ("Vietnam", "Mayo y junio de 2019", 100, 113,
     "De Hanói a Saigón, con amigos que fueron apareciendo por el camino."),
    ("Tailandia y vuelta a casa", "Junio de 2019", 114, 122,
     "Bangkok, Ayutthaya, Railay y el vuelo de vuelta a Madrid."),
]
WHV_DESTACADOS = [1, 16, 26, 38, 48, 62, 65, 84, 96, 110, 118, 122]

# ---------------- Otros viajes (después de la Working Holiday) ----------------
# Cada viaje nuevo va en VIAJES, nunca en ARTICULOS. Campos: slug, viaje (nombre del viaje, p. ej.
# "Japón, 2023"), fecha, fecha_txt, titulo, lead, desc, resumen, desde, hero (foto, alt, pos),
# pie_hero (lugar, país), card (foto, alt). El texto va en CUERPOS_VIAJES[slug] (función sin argumentos).
# Las fotos van en assets/img/diario/ con el mismo formato que el diario.
VIAJES = [
    {
        "slug": "mallorca-un-reencuentro-de-nueva-zelanda",
        "viaje": "Mallorca, 2020",
        "fecha": "2020-01-24", "fecha_txt": "24 de enero de 2020",
        "titulo": "Mallorca: un reencuentro de Nueva Zelanda",
        "lead": "Siete meses en Valencia, un trabajo nuevo y la vida otra vez con horarios. Y de repente, un mensaje de Isa, mi amiga de Nueva Zelanda: ven a Mallorca. Así que voy. Un castillo redondo, Palma a mis pies y alguien nuevo a quien conocer: Xisco.",
        "desc": "Enero de 2020: escapada a Mallorca para ver a Isa, mi amiga de Nueva Zelanda, y conocer a su pareja, Xisco. El castillo de Bellver y Palma desde arriba. Primer viaje después de la Working Holiday.",
        "resumen": "Isa, mi amiga de Nueva Zelanda, me espera en Mallorca. Y con ella, el castillo de Bellver y Palma desde arriba.",
        "desde": "Escrito en Palma",
        "hero": ("2020-01-24-mallorca-bellver", "El patio circular del castillo de Bellver visto desde arriba, con dos pisos de arcos y la torre del homenaje detrás", "50% 40%"),
        "pie_hero": ("Palma", "Mallorca"),
        "card": ("2020-01-24-mallorca-abrazo", "Abrazado a Isa, los dos riendo, en un salón"),
    },
    {
        "slug": "mallorca-la-bahia-de-palma-en-velero",
        "viaje": "Mallorca, 2020",
        "fecha": "2020-01-24", "fecha_txt": "24 de enero de 2020",
        "titulo": "Mallorca: la bahía de Palma en velero",
        "lead": "Cubierta de teca, mástiles por todas partes y un mar gris y tranquilo de enero. Xisco nos saca a navegar en su barco por la bahía de Palma. Desde el agua, la catedral parece flotar sobre la ciudad. Y para cerrar el día, una cena entre toneles.",
        "desc": "Enero de 2020: paseo en el velero de Xisco por la bahía de Palma, con la catedral vista desde el mar, y cena entre toneles. El último viaje tranquilo antes de un año que lo cambió todo.",
        "resumen": "Un paseo en el velero de Xisco por la bahía de Palma, con la catedral vista desde el mar.",
        "desde": "Escrito en Palma, de vuelta al puerto",
        "hero": ("2020-01-25-mallorca-catedral", "La cubierta de un velero con la bahía en calma y, al fondo, la catedral de Palma sobre la ciudad", "50% 55%"),
        "pie_hero": ("Bahía de Palma", "Mallorca"),
        "card": ("2020-01-25-mallorca-barco-proa", "Sonriendo en la proa de un velero amarrado, con parka y zapatillas rojas, entre mástiles"),
    },
    {
        "slug": "gandia-altea-y-calpe-un-dia-de-verano",
        "viaje": "Gandía, Altea y Calpe, 2020",
        "fecha": "2020-07-22", "fecha_txt": "22 de julio de 2020",
        "titulo": "Gandía, Altea y Calpe: un día de verano",
        "lead": "El primer verano después del confinamiento. Mascarilla en el bolsillo, coche desde Valencia y un día entero por la costa: piscina y arroz con Jon y María en Gandía, el paseo de Altea y la bahía desde lo alto hasta que se puso el sol.",
        "desc": "Julio de 2020: escapada de un día desde Valencia. Comida con Jon y María en Gandía, paseo marítimo de Altea con el Peñón de Ifach al fondo y Calpe con vistas sobre la bahía hasta última hora de la tarde. El primer verano de la pandemia.",
        "resumen": "Un día por la costa en el primer verano de la pandemia: Gandía con amigos, Altea y la bahía desde arriba.",
        "desde": "Escrito en Valencia, de vuelta a casa",
        "hero": ("2020-07-23-costa-paseo", "Sentado en la barandilla del paseo marítimo de Altea, con la playa de cantos, el mar turquesa, palmeras y una montaña al fondo", "50% 45%"),
        "pie_hero": ("Altea", "Alicante"),
        "card": ("2020-07-23-costa-paseo-ifach", "Sonriendo con gorra hacia atrás, sentado en la barandilla del paseo de Altea, con el Peñón de Ifach al fondo"),
    },
    {
        "slug": "garganta-de-los-montes-una-casa-rural-entre-amigos",
        "viaje": "Garganta de los Montes, 2021",
        "fecha": "2021-04-21", "fecha_txt": "21 de abril de 2021",
        "titulo": "Garganta de los Montes: una casa rural entre amigos",
        "lead": "Un año de pandemia, proyectos que no salieron y ofertas de trabajo que no contestaban. Y de repente, una escapada a una casa rural en la sierra de Madrid con cuatro amigos del máster. Iglesias de piedra, terrazas al sol y la sensación, por fin, de respirar.",
        "desc": "Abril de 2021: escapada a una casa rural en Garganta de los Montes, en la sierra norte de Madrid, con Irene, Cintia, Juan y Alberto, amigos del máster en marketing digital. Un respiro en una época difícil de pandemia, búsqueda de empleo y proyectos que no salieron.",
        "resumen": "Una casa rural en la sierra con amigos del máster, en el año más difícil.",
        "desde": "Escrito en la casa rural, Garganta de los Montes",
        "hero": ("2021-04-24-garganta-grupo-iglesia", "Los cinco abrazados y sonriendo delante de la torre de piedra de la iglesia de Garganta de los Montes", "50% 55%"),
        "pie_hero": ("Garganta de los Montes", "Madrid"),
        "card": ("2021-04-24-garganta-grupo-iglesia", "Los cinco abrazados y sonriendo delante de la torre de piedra de la iglesia"),
    },
    {
        "slug": "xativa-un-castillo-para-levantar-cabeza",
        "viaje": "Xàtiva, 2021",
        "fecha": "2021-12-05", "fecha_txt": "5 de diciembre de 2021",
        "titulo": "Xàtiva: un castillo para levantar cabeza",
        "lead": "Un trabajo nuevo en Lanzadera, amigos del mundo emprendedor y un domingo de diciembre con el cielo limpio. Subimos al castillo de Xàtiva, que se extiende por toda una sierra, y desde arriba, por primera vez en mucho tiempo, todo parecía otra vez en su sitio.",
        "desc": "Diciembre de 2021: escapada desde Valencia al castillo de Xàtiva con Alberto, Blanca y Amaia, amigos del mundo emprendedor. Murallas sobre la sierra, cañones, un jardín con un canal de agua y la ciudad a los pies, en el año en que empecé a levantar cabeza.",
        "resumen": "Un domingo en el castillo de Xàtiva con amigos emprendedores, cuando las cosas empezaban a salir.",
        "desde": "Escrito en Valencia",
        "hero": ("2021-12-05-xativa-castillo", "El castillo de Xàtiva sobre una colina rocosa, con sus murallas almenadas, un pino y una bandera, bajo un cielo azul", "50% 40%"),
        "pie_hero": ("Xàtiva", "Valencia"),
        "card": ("2021-12-05-xativa-selfie", "Selfie de los cuatro sonriendo en lo alto del castillo, con la llanura y los montes detrás"),
    },
    {
        "slug": "javea-una-semana-en-familia",
        "viaje": "Jávea, 2022",
        "fecha": "2022-09-26", "fecha_txt": "26 de septiembre de 2022",
        "titulo": "Jávea: una semana en familia",
        "lead": "Dos apartamentos, tres generaciones y una semana entera junto al mar a finales de septiembre. Mis padres con mi abuela en uno, mi hermano y yo en el otro. Azoteas al atardecer, cenas frente al puerto y la sensación de tener tiempo, por fin, para estar juntos.",
        "desc": "Septiembre de 2022: una semana en Jávea con mi familia. Mis padres, mi abuela, mi hermano y yo, en dos apartamentos. Atardeceres desde la azotea, cenas frente al puerto y paseos por la playa.",
        "resumen": "Una semana en Jávea con mis padres, mi abuela y mi hermano, a finales de septiembre.",
        "desde": "Escrito en Jávea",
        "hero": ("2022-09-24-javea-playa", "Panorámica de la playa de Jávea al atardecer, con cantos, el paseo de palmeras, un velero y los montes al fondo bajo un cielo nublado", "50% 55%"),
        "pie_hero": ("Jávea", "Alicante"),
        "card": ("2022-09-24-javea-familia", "Selfie con mi hermano y mi madre en una azotea al atardecer, con una torre de piedra detrás"),
    },
    {
        "slug": "peniscola-un-dia-entre-la-niebla",
        "viaje": "Peníscola, 2022",
        "fecha": "2022-12-06", "fecha_txt": "6 de diciembre de 2022",
        "titulo": "Peníscola: un día entre la niebla",
        "lead": "Un día de puente, Amaia y un pueblo blanco encaramado a una roca sobre el mar. La niebla se lo tragaba todo y, aun así, o quizá por eso, Peníscola estaba más bonita que nunca.",
        "desc": "Diciembre de 2022: escapada de un día a Peníscola con mi amiga Amaia. Calles blancas con balcones de hierro, la muralla sobre el acantilado, el puerto desde arriba y un paseo por la playa entre la niebla.",
        "resumen": "Un día con Amaia en Peníscola: calles blancas, murallas sobre el mar y mucha niebla.",
        "desde": "Escrito en Valencia, de vuelta",
        "hero": ("2022-12-06-peniscola-tejados", "Los tejados rojos y las casas blancas de Peníscola desde arriba, con el puerto, el espigón y la bahía bajo la niebla", "50% 70%"),
        "pie_hero": ("Peníscola", "Castellón"),
        "card": ("2022-12-06-peniscola-calle", "Paseando por una calle estrecha de casas blancas con balcones de hierro, con un abrigo marrón"),
    },
    {
        "slug": "altea-un-barranco-bajo-tres-puentes",
        "viaje": "Altea, 2023",
        "fecha": "2023-04-02", "fecha_txt": "2 de abril de 2023",
        "titulo": "Altea: un barranco bajo tres puentes",
        "lead": "Un domingo de abril con Alberto y Blanca, un barranco tan estrecho que casi se tocan las paredes y tres puentes cruzando el cielo, uno encima de otro. Un día para respirar en una época en la que ya me rondaba la cabeza cambiar de rumbo.",
        "desc": "Abril de 2023: escapada de un día a Altea con Alberto y Blanca. Un paseo por el fondo del barranco del Mascarat, entre paredes de roca y bajo tres puentes superpuestos, en pleno primer curso del doctorado.",
        "resumen": "Un barranco estrecho y tres puentes sobre la cabeza, con Alberto y Blanca, cerca de Altea.",
        "desde": "Escrito en Valencia, de vuelta",
        "hero": ("2023-04-02-mascarat-puentes", "Tres puentes superpuestos cruzando un barranco de roca anaranjada bajo un cielo azul intenso: uno de piedra con un gran arco, otro blanco de hormigón y uno metálico al fondo", "50% 40%"),
        "pie_hero": ("Barranco del Mascarat", "Alicante"),
        "card": ("2023-04-02-mascarat-caminando", "Caminando con sudadera blanca por el fondo de un barranco estrecho entre altas paredes de roca"),
    },
    {
        "slug": "loalto-un-cumpleanos-entre-vinedos",
        "viaje": "Venta del Moro, 2023",
        "fecha": "2023-06-12", "fecha_txt": "12 de junio de 2023",
        "titulo": "LoAlto: un cumpleaños entre viñedos",
        "lead": "Para celebrar el cumpleaños de Iñigo, seis amigos, una finca a 750 metros de altitud en el interior de Valencia y cepas viejas retorcidas sobre tierra roja. Paseo entre viñas, visita a la bodega y una cata con vistas.",
        "desc": "Junio de 2023: visita a la bodega LoAlto, en la finca Casa Lo Alto de Venta del Moro (D. O. Utiel-Requena), para celebrar el cumpleaños de Iñigo con Pablo, Alberto, Blanca y Lucho. Viñedos entre pinos, depósitos y una cata con vistas.",
        "resumen": "Cepas viejas sobre tierra roja, una bodega y una cata con amigos en Venta del Moro.",
        "desde": "Escrito en Valencia, de vuelta",
        "hero": ("2023-06-12-loalto-grupo", "Los seis amigos de pie delante de un viñedo de cepas viejas sobre tierra roja, con pinos al fondo", "50% 60%"),
        "pie_hero": ("Venta del Moro", "Valencia"),
        "card": ("2023-06-12-loalto-cata", "Los seis amigos sonriendo alrededor de una mesa de cata con copas y tres botellas, delante de un ventanal con vistas al campo"),
    },
    {
        "slug": "javea-un-cumpleanos-en-el-mar",
        "viaje": "Jávea, 2023",
        "fecha": "2023-07-15", "fecha_txt": "15 de julio de 2023",
        "titulo": "Jávea: un cumpleaños en el mar",
        "lead": "Pleno julio, un barco fondeado en una cala de agua turquesa, gafas de bucear y acantilados cubiertos de pinos. Así celebramos el cumpleaños de Alberto: con Blanca, Pablo, Romana y el Mediterráneo entero para nosotros.",
        "desc": "Julio de 2023: día en barco por la costa de Jávea para celebrar el cumpleaños de Alberto, con Blanca, Pablo y Romana. Calas de agua turquesa, snorkel y acantilados.",
        "resumen": "Un barco, una cala turquesa y snorkel para celebrar el cumpleaños de Alberto.",
        "desde": "Escrito en Valencia, todavía con sal en la piel",
        "hero": ("2023-07-15-javea-barco", "Los cinco amigos en bañador en la proa de un barco, con un acantilado cubierto de pinos y el mar turquesa detrás", "50% 45%"),
        "pie_hero": ("Jávea", "Alicante"),
        "card": ("2023-07-15-javea-barco-2", "Los cinco amigos mojados y sonriendo en la cubierta de un barco, con aletas y gafas de bucear, en una cala con barcos y acantilados"),
    },
    {
        "slug": "cala-moraig-agua-turquesa-bajo-el-acantilado",
        "viaje": "Cala Moraig, 2023",
        "fecha": "2023-08-25", "fecha_txt": "25 de agosto de 2023",
        "titulo": "Cala Moraig: agua turquesa bajo el acantilado",
        "lead": "Agosto, Alberto, Romana y una cala escondida al pie de un acantilado gigante. Bajada entre pinos, piedras blancas, agua turquesa y, para terminar, una cerveza fría junto a una piscina.",
        "desc": "Agosto de 2023: día de playa en Cala Moraig, en Benitatxell (Alicante), con Alberto y Romana. Una cala de cantos al pie de un acantilado, agua turquesa y una cerveza para cerrar el día.",
        "resumen": "Una cala de cantos al pie de un acantilado enorme y agua turquesa, con Alberto y Romana.",
        "desde": "Escrito en Valencia, de vuelta",
        "hero": ("2023-08-01-moraig-vista", "Cala Moraig desde arriba: una playa de cantos con sombrillas al pie de acantilados y un gran peñasco sobre el mar azul", "50% 55%"),
        "pie_hero": ("Cala Moraig", "Alicante"),
        "card": ("2023-08-01-moraig-rocas", "Sentado en una roca con gafas de sol junto al mar turquesa, con un gran acantilado detrás"),
    },
    {
        "slug": "benidorm-la-decision-frente-al-mar",
        "viaje": "Benidorm, 2023",
        "fecha": "2023-09-24", "fecha_txt": "24 de septiembre de 2023",
        "titulo": "Benidorm: la decisión frente al mar",
        "lead": "Unos días con mis padres y mi abuela a finales de septiembre. Atardeceres desde el Balcón del Mediterráneo, rascacielos que se encienden sobre la playa y, entre paseo y paseo, la decisión que llevaba meses rondándome: empezar algo mío.",
        "desc": "Septiembre de 2023: unos días en Benidorm con mis padres y mi abuela. El Balcón del Mediterráneo al atardecer, las playas de Levante y Poniente y una escapada a la fábrica de chocolates Valor. Aquí decidí hacerme autónomo y arrancar AGIL Growth.",
        "resumen": "Unos días con mi familia en Benidorm, atardeceres sobre el mar y la decisión de crear AGIL Growth.",
        "desde": "Escrito en Benidorm",
        "hero": ("2023-09-25-benidorm-levante", "La playa de Levante de Benidorm al atardecer, con los rascacielos y el paseo iluminado, el mar en calma y el cielo rosa", "50% 50%"),
        "pie_hero": ("Benidorm", "Alicante"),
        "card": ("2023-09-25-benidorm-balcon", "El Balcón del Mediterráneo de Benidorm, un mirador de balaustradas blancas sobre una roca, lleno de gente al atardecer"),
    },
    {
        "slug": "albarracin-cuando-las-cosas-empiezan-a-salir",
        "viaje": "Albarracín, 2023",
        "fecha": "2023-12-08", "fecha_txt": "8 de diciembre de 2023",
        "titulo": "Albarracín: cuando las cosas empiezan a salir",
        "lead": "Puente de diciembre, cuatro amigos y un pueblo rosa colgado sobre un río, con murallas que trepan por el monte. Y en el bolsillo, una noticia que todavía me cuesta creer: un contrato predoctoral de tres años en la UCJC.",
        "desc": "Diciembre de 2023: escapada a Albarracín (Teruel) con Pablo, Romana y Alberto. Calles empinadas, casas de color rosa, la catedral, las murallas sobre el monte y un atardecer desde lo alto, justo después de conseguir el contrato predoctoral en la UCJC.",
        "resumen": "Un pueblo rosa, murallas sobre el monte y la sensación de que, por fin, las cosas salen.",
        "desde": "Escrito en Albarracín",
        "hero": ("2023-12-08-albarracin-desde-arriba", "Albarracín visto desde lo alto al atardecer: tejados y casas rosadas, la torre de la catedral con su chapitel de azulejos y las paredes del cañón detrás", "50% 45%"),
        "pie_hero": ("Albarracín", "Teruel"),
        "card": ("2023-12-08-albarracin-grupo", "Los cuatro amigos sonriendo en lo alto del pueblo, con una torre de ladrillo, la catedral y el monte detrás"),
    },
    {
        "slug": "chelva-azul-blanco-y-agua",
        "viaje": "Chelva, 2024",
        "fecha": "2024-02-04", "fecha_txt": "4 de febrero de 2024",
        "titulo": "Chelva: azul, blanco y agua",
        "lead": "Un domingo de febrero en el interior de Valencia. Calles pintadas de azul y blanco, fuentes en cada esquina, una iglesia barroca enorme para un pueblo tan pequeño y, a las afueras, el río abriéndose paso entre la roca.",
        "desc": "Febrero de 2024: escapada de un día a Chelva, en la comarca de Los Serranos (Valencia). Sus barrios de casas azules y blancas, la iglesia de los Ángeles, fuentes y lavaderos, una poza turquesa, un túnel excavado en la roca y el río entre chopos.",
        "resumen": "Calles azules, fuentes en cada esquina y el río entre la roca: un domingo en Chelva.",
        "desde": "Escrito en Valencia, de vuelta",
        "hero": ("2024-02-04-chelva-calle-azul", "Una calle estrecha en cuesta con casas blancas de zócalos y ventanas azules, balcones de hierro y el monte al fondo", "50% 60%"),
        "pie_hero": ("Chelva", "Valencia"),
        "card": ("2024-02-04-chelva-yo-calle", "Sonriendo en una calle de casas blancas y azules, con balcones de hierro y el monte al fondo"),
    },
    {
        "slug": "anna-cascadas-entre-el-verde",
        "viaje": "Anna, 2024",
        "fecha": "2024-03-24", "fecha_txt": "24 de marzo de 2024",
        "titulo": "Anna: cascadas entre el verde",
        "lead": "Un domingo gris de marzo, un sendero que baja entre pinos y ruinas cubiertas de hiedra y, al fondo, el ruido del agua. En Anna, a una hora de Valencia, el río cae en cascadas entre paredes verdes como si estuviéramos en otro país.",
        "desc": "Marzo de 2024: escapada de un día a Anna (Valencia). Un sendero entre pinos y ruinas, cascadas que caen sobre pozas turquesa, barranquistas bajando en rápel y una foto de grupo con bastones improvisados.",
        "resumen": "Un sendero entre ruinas y pinos y unas cascadas que caen sobre pozas turquesa, a una hora de Valencia.",
        "desde": "Escrito en Valencia, de vuelta",
        "hero": ("2024-03-24-anna-cascada", "Una cascada doble cayendo por una pared cubierta de musgo y helechos sobre una poza turquesa, conmigo de espaldas sobre una roca", "50% 45%"),
        "pie_hero": ("Anna", "Valencia"),
        "card": ("2024-03-24-anna-grupo", "Tres amigos sonriendo con bastones de caña delante de una cascada y una poza"),
    },
    {
        "slug": "marruecos-tamraght-olas-y-un-hostel-junto-al-mar",
        "viaje": "Marruecos, 2024",
        "fecha": "2024-04-05", "fecha_txt": "5 de abril de 2024",
        "titulo": "Marruecos: Tamraght, olas y un hostel junto al mar",
        "lead": "Cinco años sin salir de España. Y por fin, un avión. Una semana en Marruecos que empieza en Tamraght, un pueblo de surfistas en la costa atlántica: un hostel con desayuno, una playa inmensa y atardeceres que tiñen todo de naranja.",
        "desc": "Abril de 2024: primer viaje fuera de España en años. Llegada a Marruecos y primeros días en Tamraght, en la costa atlántica, en un hostel con desayuno cerca de la playa y con la idea de hacer surf. Playas enormes, olas y atardeceres.",
        "resumen": "Primer viaje fuera de España en años: un hostel en Tamraght, olas atlánticas y atardeceres naranjas.",
        "desde": "Escrito en Tamraght",
        "hero": ("2024-04-05-tamraght-atardecer", "El sol bajando sobre el Atlántico en un cielo naranja, con su reflejo en la arena mojada y una persona caminando por la playa", "50% 50%"),
        "pie_hero": ("Tamraght", "Marruecos"),
        "card": ("2024-04-05-tamraght-dunas", "Una playa enorme de arena dorada con una valla de madera sobre la duna, un tamarisco y una roca en la orilla"),
    },
    {
        "slug": "marruecos-agadir-desde-la-kasbah",
        "viaje": "Marruecos, 2024",
        "fecha": "2024-04-06", "fecha_txt": "6 de abril de 2024",
        "titulo": "Marruecos: Agadir desde la kasbah",
        "lead": "Una muralla blanca en lo alto de un monte, camellos esperando turistas y, a los pies, una bahía inmensa de arena dorada. Agadir se ve mejor desde arriba. Y después, abajo: mezquitas, un zoco lleno de vida y la playa vacía al final del día.",
        "desc": "Abril de 2024: día en Agadir. La kasbah de Agadir Oufella con la bahía y el puerto a los pies, las mezquitas, el zoco y la playa al caer la tarde. Segundo capítulo del viaje a Marruecos.",
        "resumen": "La bahía de Agadir desde la kasbah, mezquitas, un zoco lleno de vida y la playa al final del día.",
        "desde": "Escrito en Tamraght",
        "hero": ("2024-04-06-agadir-bahia", "La bahía de Agadir desde lo alto de la kasbah: una playa curva de arena dorada, la ciudad blanca y el puerto deportivo con casas de tejados rojos", "50% 60%"),
        "pie_hero": ("Agadir", "Marruecos"),
        "card": ("2024-04-06-agadir-yo-muro", "Sentado sonriendo en el muro de piedra del mirador de la kasbah, con la bahía de Agadir detrás"),
    },
    {
        "slug": "marruecos-marrakech-la-ciudad-roja",
        "viaje": "Marruecos, 2024",
        "fecha": "2024-04-09", "fecha_txt": "9 de abril de 2024",
        "titulo": "Marruecos: Marrakech, la ciudad roja",
        "lead": "Un autobús de madrugada desde Agadir, cabras subidas a los árboles en mitad del camino y, al llegar, la ciudad roja: el minarete de la Koutoubia, zocos que no se acaban, un cuscús y la plaza Jemaa el-Fna empezando a despertar.",
        "desc": "Abril de 2024: excursión en autobús de Agadir a Marrakech. Las cabras en los arganes, la mezquita Koutoubia, los zocos de la medina, un cuscús y la plaza Jemaa el-Fna. Cuarto capítulo del viaje a Marruecos.",
        "resumen": "Cabras en los árboles, la Koutoubia, los zocos de la medina y la plaza Jemaa el-Fna.",
        "desde": "Escrito en el autobús de vuelta a Agadir",
        "hero": ("2024-04-09-marrakech-koutoubia", "El minarete de la Koutoubia, alto y de piedra rojiza, bajo un cielo azul intenso, con palmeras y una plaza delante", "50% 35%"),
        "pie_hero": ("Marrakech", "Marruecos"),
        "card": ("2024-04-09-marrakech-cabras-arbol", "Un argán a contraluz con una docena de cabras subidas a sus ramas"),
    },
    {
        "slug": "marruecos-tamraght-surf-y-despedida",
        "viaje": "Marruecos, 2024",
        "fecha": "2024-04-10", "fecha_txt": "10 de abril de 2024",
        "titulo": "Marruecos: surf, té y despedida en Tamraght",
        "lead": "Una tabla verde más alta que yo, un acantilado desde el que mirar a los surfistas, un paseo entre adelfas y una tetera de plata en el salón del hostel. Último día en Tamraght antes de volver a casa.",
        "desc": "Abril de 2024: el día de surf en Tamraght y el último día del viaje a Marruecos. Las olas desde el acantilado, un paseo hacia el pueblo y té a la menta en el salón del hostel. Último capítulo del viaje a Marruecos.",
        "resumen": "El día de surf, los surfistas desde el acantilado y un té a la menta para despedirme de Marruecos.",
        "desde": "Escrito en Tamraght, la última noche",
        "hero": ("2024-04-10-tamraght-sentado", "Sentado en lo alto del acantilado, de perfil, mirando el mar con surfistas en el agua", "50% 55%"),
        "pie_hero": ("Tamraght", "Marruecos"),
        "card": ("2024-04-10-tamraght-te", "Sonriendo sentado con las piernas cruzadas en un sofá marroquí, con el portátil, una tetera de plata y un vaso de té en la mesa"),
    },
    {
        "slug": "sagunto-un-castillo-de-un-kilometro",
        "viaje": "Sagunto, 2024",
        "fecha": "2024-04-20", "fecha_txt": "20 de abril de 2024",
        "titulo": "Sagunto: un castillo de un kilómetro",
        "lead": "Diez días después de volver de Marruecos, un sábado con Alberto a media hora de Valencia. Un castillo que recorre toda la cresta de un monte, un teatro romano con tejado de madera y, desde arriba, el pueblo, los naranjos y el mar.",
        "desc": "Abril de 2024: escapada de un día a Sagunto con Alberto. El castillo que recorre la cresta del monte, el teatro romano restaurado y las vistas sobre el pueblo, la huerta y el Mediterráneo.",
        "resumen": "Un castillo que ocupa todo un monte, un teatro romano y el mar al fondo, con Alberto.",
        "desde": "Escrito en Valencia, de vuelta",
        "hero": ("2024-04-20-sagunto-castillo", "Las murallas almenadas del castillo de Sagunto recorriendo la cresta de un monte de roca y matorral, bajo un cielo azul", "50% 45%"),
        "pie_hero": ("Sagunto", "Valencia"),
        "card": ("2024-04-20-sagunto-teatro-yo", "Sonriendo con gorra apoyado en una barandilla del teatro romano de Sagunto, con la escena de ladrillo y el tejado de madera detrás"),
    },
    {
        "slug": "portaventura-un-fin-de-semana-de-atracciones",
        "viaje": "PortAventura, 2024",
        "fecha": "2024-07-27", "fecha_txt": "27 de julio de 2024",
        "titulo": "PortAventura: un fin de semana de atracciones",
        "lead": "Último fin de semana de julio, calor de verdad y un plan para volver a tener quince años: PortAventura con Héctor y Manuela. Rápidos que te dejan empapado, la montaña rusa más alta de Europa al fondo y un Coliseo en mitad de la Costa Dorada.",
        "desc": "Julio de 2024: fin de semana en PortAventura (Salou) con Héctor y Manuela. Los rápidos del Far West, Ferrari Land con su montaña rusa gigante y la Italia en miniatura del parque.",
        "resumen": "Rápidos, Ferrari Land y un Coliseo en Salou: un fin de semana de atracciones con Héctor y Manuela.",
        "desde": "Escrito en Salou",
        "hero": ("2024-07-27-portaventura-rapidos", "Tres amigos sonriendo con gafas de sol en una barca redonda de los rápidos, bajo una pasarela de madera y con rocas rojas detrás", "50% 45%"),
        "pie_hero": ("Salou", "Tarragona"),
        "card": ("2024-07-27-portaventura-selfie", "Selfie de tres amigos con gafas de sol en una atracción de agua, uno con el pulgar hacia arriba"),
    },
    {
        "slug": "lisboa-tranvias-amarillos-y-cuestas",
        "viaje": "Portugal, 2024",
        "fecha": "2024-08-24", "fecha_txt": "24 de agosto de 2024",
        "titulo": "Lisboa: tranvías amarillos y cuestas",
        "lead": "Cinco días en Portugal con Alberto, empezando por Lisboa. Primera tarde: la Avenida da Liberdade, un funicular amarillo que sube la cuesta casi en vertical, las fuentes del Rossio y una ciudad que no se acaba nunca de subir y bajar.",
        "desc": "Agosto de 2024: primer día en Lisboa con Alberto. Avenida da Liberdade, Restauradores, el Elevador da Glória, el Rossio, Santa Justa y el Carmo.",
        "resumen": "Primer día en Lisboa: la Glória, el Rossio y una ciudad hecha de cuestas.",
        "desde": "Escrito en Lisboa, la primera noche",
        "hero": ("lisboa-gloria-3", "El funicular amarillo de la Glória subiendo una calle empinada entre fachadas con grafitis", "50% 50%"),
        "pie_hero": ("Lisboa", "Portugal"),
        "card": ("lisboa-rossio-fuente", "Sonriendo delante de una fuente de bronce en la plaza del Rossio"),
    },
    {
        "slug": "lisboa-de-la-baixa-a-belem",
        "viaje": "Portugal, 2024",
        "fecha": "2024-08-25", "fecha_txt": "25 de agosto de 2024",
        "titulo": "Lisboa: de la Baixa a Belém",
        "lead": "Segundo día en Lisboa: el arco de la Rua Augusta, la Praça do Comércio abierta al Tajo, la Torre de Belém, la calle rosa y, de noche, la catedral iluminada.",
        "desc": "Agosto de 2024: segundo día en Lisboa con Alberto. Rua Augusta, Praça do Comércio, el Tajo, la Torre de Belém, Pink Street y la Sé de noche.",
        "resumen": "De la Rua Augusta al Tajo, de Belém a la calle rosa y la Sé de noche.",
        "desde": "Escrito en Lisboa",
        "hero": ("lisboa-belem-yo", "Sentado en un muro delante de la Torre de Belém, con camiseta blanca y gafas de sol", "50% 45%"),
        "pie_hero": ("Lisboa", "Portugal"),
        "card": ("lisboa-comercio-yo", "De pie en la Praça do Comércio, con la estatua ecuestre de José I detrás"),
    },
    {
        "slug": "sintra-pozos-tuneles-y-palacios",
        "viaje": "Portugal, 2024",
        "fecha": "2024-08-26", "fecha_txt": "26 de agosto de 2024",
        "titulo": "Sintra: pozos, túneles y palacios",
        "lead": "Un pozo que baja nueve pisos en espiral, túneles de roca bajo una cascada, un palacio amarillo y rojo encima de una montaña y, de vuelta en Lisboa, el atardecer desde el Carmo.",
        "desc": "Agosto de 2024: excursión a Sintra con Alberto. La Quinta da Regaleira y su pozo iniciático, el Palacio da Pena y, de vuelta en Lisboa, el atardecer desde el Carmo.",
        "resumen": "La Quinta da Regaleira, el Palacio da Pena y un atardecer en el Carmo.",
        "desde": "Escrito en Lisboa, de vuelta de Sintra",
        "hero": ("sintra-pena-cupulas", "El Palacio da Pena, amarillo y rojo, con sus cúpulas bajo un cielo azul", "50% 50%"),
        "pie_hero": ("Sintra", "Portugal"),
        "card": ("sintra-arcos-sentado", "Sentado entre los arcos de una terraza del Palacio da Pena, con el valle verde detrás"),
    },
    {
        "slug": "cascais-la-boca-del-infierno",
        "viaje": "Portugal, 2024",
        "fecha": "2024-08-27", "fecha_txt": "27 de agosto de 2024",
        "titulo": "Cascais: la Boca do Inferno",
        "lead": "Penúltimo día. Escapada a Cascais: acantilados que el mar ha ido abriendo en cuevas, un faro a rayas azules, una playa pequeña y un baño en agua tranquila antes de volver a Lisboa.",
        "desc": "Agosto de 2024: día en Cascais con Alberto. La Boca do Inferno, el faro de Santa Marta, la playa y la plaza del centro.",
        "resumen": "La Boca do Inferno, el faro de Santa Marta y un baño en Cascais.",
        "desde": "Escrito en Lisboa",
        "hero": ("cascais-cuevas", "Acantilados de roca con cuevas en la base y el mar turquesa rompiendo, en la Boca do Inferno", "50% 50%"),
        "pie_hero": ("Cascais", "Portugal"),
        "card": ("cascais-alberto", "Con Alberto sobre las rocas de la Boca do Inferno, los dos con gafas de sol"),
    },
    {
        "slug": "lisboa-atardecer-en-el-castillo",
        "viaje": "Portugal, 2024",
        "fecha": "2024-08-27", "fecha_txt": "27 de agosto de 2024",
        "titulo": "Lisboa: atardecer en el castillo",
        "lead": "De vuelta de Cascais, la última tarde la guardamos para lo más alto: el Castelo de São Jorge. El Tajo, el puente rojo, toda Lisboa a los pies y el sol cayendo detrás de las colinas.",
        "desc": "Agosto de 2024: última tarde en Lisboa con Alberto. La Sé, el Castelo de São Jorge, las vistas sobre el Tajo y el atardecer desde las murallas.",
        "resumen": "La última tarde en Lisboa: el Castelo de São Jorge y el sol cayendo sobre la ciudad.",
        "desde": "Escrito en Lisboa, la última noche",
        "hero": ("castelo-sube", "Subiendo las escaleras de la muralla con mochila, el sol bajando sobre los tejados de Lisboa", "50% 50%"),
        "pie_hero": ("Lisboa", "Portugal"),
        "card": ("castelo-alberto", "Con Alberto en la muralla del castillo, el sol del atardecer detrás de los dos"),
    },
    {
        "slug": "valladolid-luces-de-navidad",
        "viaje": "Castilla y Le\u00f3n, 2024",
        "fecha": "2024-12-06", "fecha_txt": "6 de diciembre de 2024",
        "titulo": "Valladolid: luces de Navidad",
        "lead": "Puente de diciembre en casa de mi hermano, que vive en Valladolid. Tres días, tres ciudades. Primera parada, la suya: la fachada de San Pablo, un patio de columnas retorcidas y la Plaza Mayor encendida para la Navidad.",
        "desc": "Diciembre de 2024: puente en Valladolid con mi hermano. San Pablo, el patio de San Gregorio, la Plaza Mayor iluminada y una noche con amigos.",
        "resumen": "Visita a mi hermano en Valladolid: San Pablo, la Plaza Mayor y las luces de Navidad.",
        "desde": "Escrito en Valladolid",
        "hero": ("2024-12-valladolid-san-pablo", "La fachada de piedra labrada de la iglesia de San Pablo, en Valladolid, con el cielo azul", "50% 40%"),
        "pie_hero": ("Valladolid", "España"),
        "card": ("2024-12-valladolid-plaza-noche", "De noche en la Plaza Mayor de Valladolid, con el árbol de luces y el ayuntamiento iluminado"),
    },
    {
        "slug": "salamanca-piedra-dorada",
        "viaje": "Castilla y Le\u00f3n, 2024",
        "fecha": "2024-12-07", "fecha_txt": "7 de diciembre de 2024",
        "titulo": "Salamanca: piedra dorada",
        "lead": "Segundo día del puente. Salamanca, la ciudad que brilla de color miel: la Plaza Mayor con su árbol gigante, la Casa de las Conchas, las torres de la Clerecía y toda la ciudad vista desde arriba con mi hermano.",
        "desc": "Diciembre de 2024: Salamanca con mi hermano. La Plaza Mayor, la Clerecía y la Casa de las Conchas, la Catedral Nueva y las vistas desde las torres.",
        "resumen": "La Plaza Mayor, la Clerecía y Salamanca desde lo alto de sus torres.",
        "desde": "Escrito en Valladolid, de vuelta de Salamanca",
        "hero": ("2024-12-salamanca-catedral", "Las catedrales de Salamanca vistas desde lo alto de una torre, con los tejados a los pies", "50% 50%"),
        "pie_hero": ("Salamanca", "España"),
        "card": ("2024-12-salamanca-hermano", "Con mi hermano en lo alto de una torre, con la catedral de Salamanca detrás"),
    },
    {
        "slug": "leon-la-catedral-de-luz",
        "viaje": "Castilla y Le\u00f3n, 2024",
        "fecha": "2024-12-08", "fecha_txt": "8 de diciembre de 2024",
        "titulo": "León: la catedral de luz",
        "lead": "Último día del puente. León y su catedral, que parece hecha más de vidrio que de piedra. Vidrieras de colores por todas partes, un claustro tranquilo y la Casa Botines de Gaudí.",
        "desc": "Diciembre de 2024: León con mi hermano. La catedral y sus vidrieras, el retablo mayor, el claustro y la Casa Botines.",
        "resumen": "La catedral de León, sus vidrieras y la Casa Botines con mi hermano.",
        "desde": "Escrito de vuelta",
        "hero": ("2024-12-leon-vidrieras", "El interior de la catedral de León, con las vidrieras de colores sobre el retablo mayor", "50% 40%"),
        "pie_hero": ("León", "España"),
        "card": ("2024-12-leon-hermano", "Con mi hermano delante del rosetón de la catedral de León, en el claustro"),
    },
    {
        "slug": "cracovia-la-ciudad-de-los-reyes",
        "viaje": "Cracovia, 2025",
        "fecha": "2025-04-09", "fecha_txt": "9 de abril de 2025",
        "titulo": "Cracovia: la ciudad de los reyes",
        "lead": "Un viaje que era la ilusión de mi padre: Cracovia, los dos juntos. Primera mañana con free tour: la plaza del mercado, una leyenda con cuchillo, la universidad de Copérnico y el castillo del Wawel, donde vivieron los reyes y, durante la guerra, el gobernador nazi.",
        "desc": "Abril de 2025: viaje a Cracovia con mi padre. Free tour por la ciudad vieja: la plaza del mercado, Santa María, la lonja de los paños, el Collegium Maius y el Wawel.",
        "resumen": "Con mi padre en Cracovia: la plaza del mercado, sus leyendas y el castillo del Wawel.",
        "desde": "Escrito en Cracovia",
        "hero": ("2025-04-09-cracovia-wawel-catedral", "La catedral del Wawel con torres de ladrillo, cúpulas y la cúpula dorada de la capilla de Segismundo", "50% 50%"),
        "pie_hero": ("Cracovia", "Polonia"),
        "card": ("2025-04-09-cracovia-florianska", "La calle Floriańska con la torre de la basílica de Santa María al fondo"),
    },
    {
        "slug": "cracovia-kazimierz-y-el-gueto",
        "viaje": "Cracovia, 2025",
        "fecha": "2025-04-09", "fecha_txt": "9 de abril de 2025",
        "titulo": "Cracovia: Kazimierz y el gueto",
        "lead": "La tarde que mi padre estaba esperando. Una cruz por Katyn, el antiguo barrio judío de Kazimierz, un patio donde se rodó La lista de Schindler y, al otro lado del río, la plaza de las sillas vacías del gueto.",
        "desc": "Abril de 2025: segundo free tour en Cracovia con mi padre. Katyn, el barrio judío de Kazimierz, la sinagoga Remuh, el patio de La lista de Schindler, Podgórze y la plaza de los Héroes del Gueto.",
        "resumen": "Kazimierz, el patio de La lista de Schindler y las sillas vacías del gueto, con mi padre.",
        "desde": "Escrito en Cracovia, por la noche",
        "hero": ("2025-04-09-cracovia-sillas", "Sillas de bronce vacías repartidas por la plaza de los Héroes del Gueto", "50% 60%"),
        "pie_hero": ("Podgórze", "Cracovia"),
        "card": ("2025-04-09-cracovia-sillas-padre", "Mi padre y yo junto a una silla de bronce en la plaza de los Héroes del Gueto"),
    },
    {
        "slug": "auschwitz-birkenau-con-mi-padre",
        "viaje": "Cracovia, 2025",
        "fecha": "2025-04-10", "fecha_txt": "10 de abril de 2025",
        "titulo": "Auschwitz: el día que mi padre esperaba",
        "lead": "El día que daba sentido al viaje. En coche hasta Oświęcim: la puerta de Arbeit macht frei, los bloques de ladrillo, las maletas con nombre, el muro de la muerte, las alambradas y el crematorio. Un día para caminar en silencio.",
        "desc": "Abril de 2025: visita a Auschwitz con mi padre. La puerta, los bloques y sus vitrinas, el muro de la muerte, las alambradas y el crematorio I.",
        "resumen": "Auschwitz con mi padre: el día más duro del viaje y el que le daba sentido.",
        "desde": "Escrito en Cracovia, por la noche",
        "hero": ("2025-04-10-auschwitz-pasillo", "Un pasillo de adoquines entre bloques de Auschwitz, con la doble alambrada y una torre de vigilancia al fondo", "50% 50%"),
        "pie_hero": ("Auschwitz", "Polonia"),
        "card": ("2025-04-10-auschwitz-arbeit", "La puerta de Auschwitz con el letrero Arbeit macht frei"),
    },
    {
        "slug": "birkenau-las-vias-del-final",
        "viaje": "Cracovia, 2025",
        "fecha": "2025-04-10", "fecha_txt": "10 de abril de 2025",
        "titulo": "Birkenau: las vías del final",
        "lead": "La tarde del día más duro. Las vías que entran bajo la torre de Birkenau, un vagón de madera, barracones, una placa en judeoespañol y, para terminar, la vuelta a la plaza de Cracovia buscando luz y gente.",
        "desc": "Abril de 2025: Birkenau con mi padre. La puerta y las vías, el vagón de las deportaciones, los barracones, el monumento con su placa en judeoespañol y la tarde en la plaza del mercado de Cracovia.",
        "resumen": "Las vías de Birkenau con mi padre y, al final del día, la plaza de Cracovia.",
        "desde": "Escrito en Cracovia, por la noche",
        "hero": ("2025-04-10-birkenau-vias", "Las vías del tren de Birkenau entrando hacia la puerta de ladrillo con su torre", "50% 55%"),
        "pie_hero": ("Birkenau", "Polonia"),
        "card": ("2025-04-10-birkenau-juntos", "Mi padre y yo en las vías de Birkenau, con la torre de la puerta detrás"),
    },
    {
        "slug": "plaszow-la-colina-del-campo",
        "viaje": "Cracovia, 2025",
        "fecha": "2025-04-11", "fecha_txt": "11 de abril de 2025",
        "titulo": "Płaszów: la colina del campo",
        "lead": "Último día en Cracovia. Antes de la fábrica de Schindler, la colina donde estuvo el campo de Amon Göth: una casa gris, una lápida nueva, bloques de hormigón entre la hierba y una cruz con corona de espinas.",
        "desc": "Abril de 2025: visita con mi padre a Płaszów, el antiguo campo de Amon Göth en Cracovia. La Casa Gris, la lápida de Sara Schenirer, las ruinas y la cruz en recuerdo de los polacos asesinados.",
        "resumen": "La colina de Płaszów, donde estuvo el campo de Amon Göth, con mi padre.",
        "desde": "Escrito en Cracovia",
        "hero": ("2025-04-11-plaszow-ruinas", "Grandes bloques de hormigón rotos y cubiertos de musgo sobre la hierba", "50% 55%"),
        "pie_hero": ("Płaszów", "Cracovia"),
        "card": ("2025-04-11-plaszow-padre-ruinas", "Mi padre con gafas de sol entre los bloques de hormigón de Płaszów"),
    },
    {
        "slug": "cracovia-la-fabrica-de-schindler",
        "viaje": "Cracovia, 2025",
        "fecha": "2025-04-11", "fecha_txt": "11 de abril de 2025",
        "titulo": "Cracovia: la fábrica de Schindler",
        "lead": "La última visita del viaje. La fábrica de Oskar Schindler, hoy un museo sobre la Cracovia ocupada: bandos nazis, un tranvía prohibido a los judíos, la escalera de las calles y el despacho desde el que Schindler salvó a más de mil personas.",
        "desc": "Abril de 2025: el museo de la fábrica de Schindler en Cracovia con mi padre. La ciudad ocupada, la universidad, el tranvía 77, la oficina y el despacho de Schindler, y la vuelta a casa.",
        "resumen": "La fábrica de Schindler con mi padre y el final del viaje a Cracovia.",
        "desde": "Escrito en el avión de vuelta",
        "hero": ("2025-04-11-schindler-despacho", "El escritorio de roble de Schindler delante de un gran mapa de Europa", "50% 55%"),
        "pie_hero": ("Cracovia", "Polonia"),
        "card": ("2025-04-11-schindler-padre-oficina", "Mi padre junto a un escritorio con una máquina de escribir antigua en la fábrica de Schindler"),
    },
    {
        "slug": "barcelona-gaudi-de-noche",
        "viaje": "Costa Azul, 2025",
        "fecha": "2025-08-25", "fecha_txt": "25 de agosto de 2025",
        "titulo": "Barcelona: Gaudí de noche",
        "lead": "Primera parada de una ruta por la Costa Azul con un destino final: Milán, donde empieza mi estancia doctoral en la Bocconi. Un brunch para empezar y, de noche, la Casa Batlló y las dos caras de la Sagrada Família.",
        "desc": "Agosto de 2025: primera etapa de la ruta por la Costa Azul hacia Milán. Barcelona de noche: la Casa Batlló y las fachadas de la Pasión y el Nacimiento de la Sagrada Família.",
        "resumen": "Primera parada camino de Milán: la Casa Batlló y la Sagrada Família de noche.",
        "desde": "Escrito en Barcelona, la primera noche",
        "hero": ("2025-08-25-barcelona-pasion", "La fachada de la Pasión de la Sagrada Família iluminada de noche", "50% 40%"),
        "pie_hero": ("Barcelona", "España"),
        "card": ("2025-08-25-barcelona-batllo", "La fachada de la Casa Batlló iluminada de noche"),
    },
    {
        "slug": "montpellier-el-rey-sol-y-los-lotos",
        "viaje": "Costa Azul, 2025",
        "fecha": "2025-08-26", "fecha_txt": "26 de agosto de 2025",
        "titulo": "Montpellier: el Rey Sol y los lotos",
        "lead": "Primera parada en Francia. Un arco de triunfo para Luis XIV, una catedral con aire de fortaleza, un estanque de lotos en el jardín botánico más antiguo del país y la plaza de la Comedia llena de terrazas.",
        "desc": "Agosto de 2025: segunda etapa de la ruta en coche hacia Milán. Montpellier: el arco del Peyrou, Luis XIV, la catedral de San Pedro, el Jardín de las Plantas, la torre de la Babote y la plaza de la Comedia.",
        "resumen": "Primera parada en Francia: el arco de Luis XIV, la catedral, los lotos y la plaza de la Comedia.",
        "desde": "Escrito en Montpellier",
        "hero": ("2025-08-26-montpellier-arco", "El arco de triunfo de Montpellier, de piedra dorada, con la bandera francesa encima", "50% 45%"),
        "pie_hero": ("Montpellier", "Francia"),
        "card": ("2025-08-26-montpellier-comedie", "La terraza del Café Riche en la plaza de la Comedia de Montpellier"),
    },
    {
        "slug": "marsella-la-bonne-mere-y-el-puerto-viejo",
        "viaje": "Costa Azul, 2025",
        "fecha": "2025-08-27", "fecha_txt": "27 de agosto de 2025",
        "titulo": "Marsella: la Bonne Mère y el Puerto Viejo",
        "lead": "Tercera etapa camino de Milán. El Puerto Viejo, una basílica dorada que vigila la ciudad desde la colina, el Château d'If bajo una nube de tormenta, un palacio levantado para celebrar la llegada del agua y calles llenas de grafitis.",
        "desc": "Agosto de 2025: tercera etapa de la ruta en coche hacia Milán. Marsella: el Vieux-Port, el Palacio del Pharo, Notre-Dame de la Garde, el Château d'If, el Palacio Longchamp y los grafitis.",
        "resumen": "El Puerto Viejo, Notre-Dame de la Garde, el Château d'If y el Palacio Longchamp.",
        "desde": "Escrito en Marsella",
        "hero": ("2025-08-27-marsella-vista-puerto", "El Puerto Viejo de Marsella y el fuerte de San Juan vistos desde Notre-Dame de la Garde", "50% 60%"),
        "pie_hero": ("Marsella", "Francia"),
        "card": ("2025-08-27-marsella-puerto-garde", "El puerto de Marsella con Notre-Dame de la Garde en lo alto de la colina"),
    },
    {
        "slug": "saint-tropez-yates-y-contraventanas",
        "viaje": "Costa Azul, 2025",
        "fecha": "2025-08-28", "fecha_txt": "28 de agosto de 2025",
        "titulo": "Saint-Tropez: yates y contraventanas",
        "lead": "Cuarta etapa camino de Milán. Un desayuno de treinta y cinco euros en el café más famoso del puerto, yates que parecen edificios y, dos calles más allá, el pueblo de pescadores de siempre, con sus fachadas color salmón y sus contraventanas verdes.",
        "desc": "Agosto de 2025: cuarta etapa de la ruta en coche hacia Milán. Saint-Tropez: desayuno en el Sénéquier, el puerto de los yates, las calles del pueblo y las vistas desde la ciudadela.",
        "resumen": "Desayuno en el Sénéquier, el puerto de los yates y el pueblo visto desde la ciudadela.",
        "desde": "Escrito en Saint-Tropez",
        "hero": ("2025-08-28-sttropez-vista", "Saint-Tropez visto desde la ciudadela, con tejados de teja y el golfo al fondo", "50% 45%"),
        "pie_hero": ("Saint-Tropez", "Francia"),
        "card": ("2025-08-28-sttropez-yo-yate", "De pie con camiseta blanca delante de un yate en el puerto de Saint-Tropez"),
    },
    {
        "slug": "niza-la-bahia-de-los-angeles",
        "viaje": "Costa Azul, 2025",
        "fecha": "2025-08-29", "fecha_txt": "29 de agosto de 2025",
        "titulo": "Niza: la Bahía de los Ángeles",
        "lead": "Quinta etapa camino de Milán, y por fin un día azul. Una Juana de Arco dorada, un mercado en una estación de tren, la plaza Masséna a cuadros, la catedral del casco viejo y la Bahía de los Ángeles desde la colina del Castillo. Al final, un atardecer de tormenta en Villeneuve-Loubet.",
        "desc": "Agosto de 2025: quinta etapa de la ruta en coche hacia Milán. Niza: la Gare du Sud, la plaza Masséna, la fuente del Sol, Santa Reparata, la colina del Castillo y el Paseo de los Ingleses, y el atardecer en Villeneuve-Loubet.",
        "resumen": "La plaza Masséna, el casco viejo y la Bahía de los Ángeles desde la colina del Castillo.",
        "desde": "Escrito en Villeneuve-Loubet",
        "hero": ("2025-08-29-niza-promenade-2", "La Bahía de los Ángeles y el Paseo de los Ingleses vistos desde la colina del Castillo", "50% 55%"),
        "pie_hero": ("Niza", "Francia"),
        "card": ("2025-08-29-niza-promenade", "La Bahía de los Ángeles vista desde la colina del Castillo"),
    },
    {
        "slug": "monaco-el-casino-y-el-puerto",
        "viaje": "Costa Azul, 2025",
        "fecha": "2025-08-30", "fecha_txt": "30 de agosto de 2025",
        "titulo": "Mónaco: el casino y el puerto",
        "lead": "Sexta etapa camino de Milán. Media hora desde Niza y otro país sin frontera: el Casino de Montecarlo, una Fortuna con los ojos vendados, la ópera de Garnier mirando al mar y el puerto lleno de yates bajo la Roca.",
        "desc": "Agosto de 2025: sexta etapa de la ruta en coche hacia Milán. Mónaco: el Casino de Montecarlo, la estatua de la Fortuna, la Salle Garnier y el puerto Hércules.",
        "resumen": "El Casino de Montecarlo, la ópera mirando al mar y el puerto de los yates.",
        "desde": "Escrito en Mónaco",
        "hero": ("2025-08-30-monaco-puerto", "El puerto Hércules de Mónaco lleno de yates, con la montaña y la Roca al fondo", "50% 50%"),
        "pie_hero": ("Montecarlo", "Mónaco"),
        "card": ("2025-08-30-monaco-yo-sentado-2", "Sentado frente al Casino de Montecarlo con gafas de sol"),
    },
    {
        "slug": "monaco-la-roca-y-el-palacio",
        "viaje": "Costa Azul, 2025",
        "fecha": "2025-08-30", "fecha_txt": "30 de agosto de 2025",
        "titulo": "Mónaco: la Roca y el palacio",
        "lead": "La otra cara de Mónaco. Primero, los coches: los del Café de París, los del puerto y la colección privada del príncipe; después, la subida a la Roca, el Palacio del Príncipe con su salón del trono, la catedral donde está enterrada Grace Kelly y el príncipe navegante al timón.",
        "desc": "Agosto de 2025: segunda parte del día en Mónaco. Los coches del puerto, la colección privada del príncipe, la subida a la Roca, el Palacio del Príncipe por dentro, la catedral y la estatua de Alberto I.",
        "resumen": "Coches de lujo, la subida a la Roca y el Palacio del Príncipe por dentro.",
        "desde": "Escrito en Mónaco, por la noche",
        "hero": ("2025-08-30-monaco-palacio-cola", "La fachada del Palacio del Príncipe de Mónaco con su torre almenada", "50% 45%"),
        "pie_hero": ("Mónaco-Ville", "Mónaco"),
        "card": ("2025-08-30-monaco-yo-palacio", "De pie delante del Palacio del Príncipe de Mónaco"),
    },
    {
        "slug": "genova-colon-palacios-y-rayas",
        "viaje": "Costa Azul, 2025",
        "fecha": "2025-08-31", "fecha_txt": "31 de agosto de 2025",
        "titulo": "Génova: Colón, palacios y rayas",
        "lead": "Última etapa antes de Milán. El monumento a Colón, una iglesia forrada de oro, el patio del Palacio Tursi, la fuente de la Piazza De Ferrari y una catedral a rayas blancas y negras.",
        "desc": "Agosto de 2025: última etapa de la ruta en coche hacia Milán. Génova: el monumento a Colón, la via Balbi, la Annunziata, el Palacio Tursi, la Piazza De Ferrari, el Palacio Ducal y la catedral de San Lorenzo.",
        "resumen": "Colón, la Annunziata, la Piazza De Ferrari y la catedral a rayas: última parada antes de Milán.",
        "desde": "Escrito en Génova",
        "hero": ("2025-08-31-genova-ferrari-panoramica", "Panorámica de la Piazza De Ferrari de Génova con la fuente en el centro", "50% 55%"),
        "pie_hero": ("Génova", "Italia"),
        "card": ("2025-08-31-genova-san-lorenzo-yo", "Delante de la catedral a rayas de San Lorenzo en Génova"),
    },
    {
        "slug": "genova-la-casa-de-colon-y-el-puerto",
        "viaje": "Costa Azul, 2025",
        "fecha": "2025-08-31", "fecha_txt": "31 de agosto de 2025",
        "titulo": "Génova: la casa de Colón y el puerto",
        "lead": "La tarde del último día del viaje. Los palacios de la via Garibaldi, una iglesia construida encima de unas tiendas, la casa donde Colón pasó su infancia y el Porto Antico. Mañana empieza la Bocconi.",
        "desc": "Agosto de 2025: segunda parte del día en Génova. Los Palazzi dei Rolli de la via Garibaldi, el Gesù, San Pietro in Banchi, la Casa di Colombo y el Porto Antico.",
        "resumen": "Los palacios de la via Garibaldi, la casa de Colón y el puerto: última tarde antes de Milán.",
        "desde": "Escrito en Génova, la última noche del viaje",
        "hero": ("2025-08-31-genova-porto-antico", "El Porto Antico de Génova con veleros, grúas y la ciudad en las colinas", "50% 55%"),
        "pie_hero": ("Génova", "Italia"),
        "card": ("2025-08-31-genova-palazzo-rosso", "La fachada roja del Palazzo Rosso en la via Garibaldi de Génova"),
    },
    {
        "slug": "milan-llegada-a-la-bocconi",
        "viaje": "Milán, 2025",
        "fecha": "2025-09-06", "fecha_txt": "6 de septiembre de 2025",
        "titulo": "Milán: llegada a la Bocconi",
        "lead": "Al final de la Costa Azul, Milán. Casi cuatro meses de estancia doctoral en la Universidad Bocconi. Primera semana: el campus de los edificios redondos, la Porta Ticinese y, de noche, la Galleria y el Duomo con la luna llena.",
        "desc": "Septiembre de 2025: llegada a Milán para la estancia internacional del doctorado en la Universidad Bocconi. El campus, la Porta Ticinese, la Galleria Vittorio Emanuele II y el Duomo de noche.",
        "resumen": "Primera semana en Milán: el campus de la Bocconi, la Porta Ticinese y el Duomo de noche.",
        "desde": "Escrito en Milán",
        "hero": ("2025-09-06-milan-duomo", "El Duomo de Milán iluminado de noche con la estatua de Vittorio Emanuele II", "50% 55%"),
        "pie_hero": ("Milán", "Italia"),
        "card": ("2025-09-06-milan-bocconi", "Las letras de SDA Bocconi entre flores rojas en el campus"),
    },
    {
        "slug": "milan-seminarios-y-una-cena-en-la-bocconi",
        "viaje": "Milán, 2025",
        "fecha": "2025-10-02", "fecha_txt": "2 de octubre de 2025",
        "titulo": "Milán: seminarios y una cena en la Bocconi",
        "lead": "Un mes de estancia en la Bocconi. Seminarios de investigación a la hora de comer, uno sobre recomendaciones predictivas que parecía hecho para mi tesis, y una cena con los profesores que me invitaron y el resto del departamento.",
        "desc": "Septiembre y octubre de 2025: seminarios del departamento de marketing de la Bocconi y cena con los profesores del departamento durante la estancia doctoral en Milán.",
        "resumen": "Seminarios del departamento de marketing y una cena con los profesores de la Bocconi.",
        "desde": "Escrito en Milán",
        "hero": ("2025-09-17-bocconi-seminario", "Un profesor presentando un seminario en un aula de la Bocconi", "50% 50%"),
        "pie_hero": ("Bocconi", "Milán"),
        "card": ("2025-10-02-bocconi-cena", "Cena con los profesores del departamento en un restaurante de Milán"),
    },
    {
        "slug": "milan-los-miercoles-de-aperitivo",
        "viaje": "Milán, 2025",
        "fecha": "2025-12-04", "fecha_txt": "Septiembre a diciembre de 2025",
        "titulo": "Milán: los miércoles de aperitivo",
        "lead": "Llegar solo a una ciudad nueva tiene una cura: encontrar a tu gente. En Milán la encontré en hablame.mucho, un grupo que quedaba cada miércoles a las siete para el aperitivo y una sola regla: hablar en español.",
        "desc": "De septiembre a diciembre de 2025: las quedadas de los miércoles del grupo hablame.mucho en Milán, aperitivo y conversación en español durante la estancia en la Bocconi.",
        "resumen": "Aperitivo los miércoles con hablame.mucho: la forma de hacer amigos en Milán.",
        "desde": "Escrito en Milán, antes de volver",
        "hero": ("2025-milan-aperitivo-septiembre", "Un grupo sonriendo en la terraza de un bar de Milán con una banderita de España", "50% 50%"),
        "pie_hero": ("Milán", "Italia"),
        "card": ("2025-milan-aperitivo-octubre-3", "Un grupo en el aperitivo de los miércoles con tapas y una banderita de España"),
    },
    {
        "slug": "milan-adios-a-giorgio-armani",
        "viaje": "Milán, 2025",
        "fecha": "2025-09-07", "fecha_txt": "7 de septiembre de 2025",
        "titulo": "Milán: adiós a Giorgio Armani",
        "lead": "Tres días después de llegar a Milán murió Giorgio Armani. El domingo fui a despedirlo a la capilla ardiente del Armani/Teatro y, al lado, al Armani/Silos, donde seguía abierta la exposición que él mismo había comisariado: veinte años de alta costura Privé.",
        "desc": "Septiembre de 2025: la capilla ardiente de Giorgio Armani en el Armani/Teatro de Milán y la exposición Giorgio Armani Privé 2005–2025 en el Armani/Silos.",
        "resumen": "La despedida de Giorgio Armani y la exposición de sus veinte años de alta costura.",
        "desde": "Escrito en Milán",
        "hero": ("2025-09-07-armani-luna", "Dos vestidos marfil junto a una luna creciente iluminada en la exposición Armani Privé", "50% 45%"),
        "pie_hero": ("Armani/Silos", "Milán"),
        "card": ("2025-09-07-armani-cartel", "El rótulo de la exposición Giorgio Armani Privé 2005–2025"),
    },
    {
        "slug": "milan-las-maquinas-de-leonardo",
        "viaje": "Milán, 2025",
        "fecha": "2025-10-17", "fecha_txt": "17 de octubre de 2025",
        "titulo": "Milán: las máquinas de Leonardo",
        "lead": "Una tarde en Leonardo3, el museo de las máquinas de Leonardo da Vinci dentro de la Galleria. Alas para volar con brazos y piernas, un león mecánico con lirios en el pecho, un soldado robot, instrumentos imposibles y una Última Cena con sus colores originales.",
        "desc": "Octubre de 2025: visita al museo Leonardo3 en la Galleria Vittorio Emanuele II de Milán. Máquinas voladoras, el león mecánico, la bombarda múltiple, el soldado robot, los instrumentos musicales y la Última Cena restaurada.",
        "resumen": "Leonardo3: las máquinas voladoras, el león mecánico y la Última Cena con sus colores.",
        "desde": "Escrito en Milán",
        "hero": ("2025-10-17-leonardo-volador-2", "Máquinas voladoras de Leonardo colgadas del techo del museo Leonardo3", "50% 45%"),
        "pie_hero": ("Leonardo3", "Milán"),
        "card": ("2025-10-17-leonardo-leon", "El león mecánico de Leonardo con un ramo de lirios"),
    },
    {
        "slug": "milan-dentro-del-duomo",
        "viaje": "Milán, 2025",
        "fecha": "2025-10-18", "fecha_txt": "18 de octubre de 2025",
        "titulo": "Milán: dentro del Duomo",
        "lead": "Mes y medio pasando por delante y por fin la visita completa. El mármol color miel al atardecer, las vidrieras como cómics de cristal, el beato Ferrari en su urna y, debajo de todo, el baptisterio donde la tradición dice que san Ambrosio bautizó a san Agustín.",
        "desc": "Octubre de 2025: visita al Duomo de Milán. El exterior al atardecer, el presbiterio, las vidrieras, la urna del beato Andrea Carlo Ferrari y la zona arqueológica con el baptisterio de San Giovanni alle Fonti.",
        "resumen": "El Duomo por dentro: vidrieras, el beato Ferrari y el baptisterio bajo la catedral.",
        "desde": "Escrito en Milán",
        "hero": ("2025-10-18-duomo-fachada", "El costado del Duomo de Milán iluminado por la luz dorada de la tarde", "50% 40%"),
        "pie_hero": ("Duomo", "Milán"),
        "card": ("2025-10-18-duomo-vidriera", "Una vidriera del Duomo de Milán"),
    },
    {
        "slug": "milan-el-museo-del-duomo",
        "viaje": "Milán, 2025",
        "fecha": "2025-10-18", "fecha_txt": "18 de octubre de 2025",
        "titulo": "Milán: el museo del Duomo",
        "lead": "La otra mitad de la visita: el museo donde acaba lo que la catedral se ha ido quitando de encima. Una maqueta de madera de varios metros, gárgolas del tamaño de una persona y, en los patios, la Madonnina a escala real.",
        "desc": "Octubre de 2025: el Museo del Duomo en el Palazzo Reale de Milán. La maqueta de madera de la catedral, las gárgolas, las estatuas originales y la réplica de la Madonnina.",
        "resumen": "La maqueta de madera, las gárgolas y la Madonnina de cerca.",
        "desde": "Escrito en Milán",
        "hero": ("2025-10-18-duomo-maqueta", "La maqueta de madera del Duomo de Milán en una sala oscura", "50% 50%"),
        "pie_hero": ("Museo del Duomo", "Milán"),
        "card": ("2025-10-18-duomo-madonnina", "La réplica dorada de la Madonnina"),
    },
    {
        "slug": "lago-di-como-un-domingo-de-trekking",
        "viaje": "Milán, 2025",
        "fecha": "2025-10-26", "fecha_txt": "26 de octubre de 2025",
        "titulo": "Lago di Como: un domingo de trekking",
        "lead": "Madrugón, coche desde Milán y un sendero de hojas secas monte arriba. Arriba, el lago de Como casi entero a mis pies y, al final, Varenna vista desde el cielo.",
        "desc": "Octubre de 2025: excursión de un día desde Milán al lago de Como. Trekking por el bosque otoñal, miradores sobre el lago y Varenna desde lo alto.",
        "resumen": "Un sendero de otoño, el lago entero desde arriba y Varenna a vista de pájaro.",
        "desde": "Escrito en Milán",
        "hero": ("2025-10-26-como-panoramica", "Panorámica del lago de Como desde lo alto", "50% 55%"),
        "pie_hero": ("Lago di Como", "Italia"),
        "card": ("2025-10-26-como-varenna", "Varenna vista desde arriba"),
    },
    {
        "slug": "florencia-free-tour-de-manana",
        "viaje": "Florencia, 2025",
        "fecha": "2025-11-01", "fecha_txt": "1 de noviembre de 2025",
        "titulo": "Florencia: primer día, de la Signoria al Piazzale",
        "lead": "Tres días en Florencia. El primero empieza con un free tour: el arco de la Piazza della Repubblica, el Palazzo Vecchio, el Arno, los gigantes de madera de KAWS en el Palazzo Strozzi y el Duomo. Y por la tarde, la ciudad entera desde el Piazzale Michelangelo.",
        "desc": "Noviembre de 2025: primer día en Florencia con un free tour por la Piazza della Repubblica, la Signoria, el Arno, el Palazzo Strozzi y el Duomo, y subida al Piazzale Michelangelo.",
        "resumen": "Free tour por el centro, KAWS en el Palazzo Strozzi y la postal desde el Piazzale Michelangelo.",
        "desde": "Escrito en Florencia",
        "hero": ("2025-11-01-florencia-panoramica", "Florencia desde el Piazzale Michelangelo con la cúpula del Duomo", "50% 50%"),
        "pie_hero": ("Florencia", "Italia"),
        "card": ("2025-11-01-florencia-duomo", "La fachada de la catedral de Florencia"),
    },
    {
        "slug": "florencia-domingo-en-los-uffizi",
        "viaje": "Florencia, 2025",
        "fecha": "2025-11-02", "fecha_txt": "2 de noviembre de 2025",
        "titulo": "Florencia: domingo gratis en los Uffizi",
        "lead": "Primer domingo de mes: museos gratis en toda Italia. Madrugón para tener el Duomo para mí solo y, después, los Uffizi: Gentile da Fabriano, los duques de Urbino, la Tribuna y, sobre todo, Botticelli.",
        "desc": "Noviembre de 2025: segundo día en Florencia. El Duomo vacío a primera hora y la Galería de los Uffizi gratis el primer domingo de mes: Botticelli, Piero della Francesca, la Tribuna y las vistas del Ponte Vecchio.",
        "resumen": "El Duomo vacío al amanecer y los Uffizi gratis: Botticelli, la Tribuna y el Ponte Vecchio desde la ventana.",
        "desde": "Escrito en Florencia",
        "hero": ("2025-11-02-florencia-tribuna", "La Tribuna de los Uffizi con paredes rojas y cúpula dorada", "50% 45%"),
        "pie_hero": ("Galería de los Uffizi", "Florencia"),
        "card": ("2025-11-02-florencia-venus", "El nacimiento de Venus de Botticelli"),
    },
    {
        "slug": "florencia-frente-al-david",
        "viaje": "Florencia, 2025",
        "fecha": "2025-11-02", "fecha_txt": "2 de noviembre de 2025",
        "titulo": "Florencia: frente al David",
        "lead": "Después de los Uffizi, una rueda de queso con pasta dentro en la puerta de una osteria y la cola de la Galería de la Academia. Al fondo, bajo la cúpula, el David de Miguel Ángel: más de cinco metros de mármol a punto de enfrentarse a Goliat.",
        "desc": "Noviembre de 2025: la Galería de la Academia de Florencia gratis el primer domingo de mes y el David de Miguel Ángel.",
        "resumen": "La Galería de la Academia y el David de Miguel Ángel, por fin en persona.",
        "desde": "Escrito en Florencia",
        "hero": ("2025-11-02-florencia-david", "El David de Miguel Ángel en la Galería de la Academia", "50% 30%"),
        "pie_hero": ("Galería de la Academia", "Florencia"),
        "card": ("2025-11-02-florencia-david", "El David de Miguel Ángel"),
    },
    {
        "slug": "florencia-el-palazzo-vecchio-por-dentro",
        "viaje": "Florencia, 2025",
        "fecha": "2025-11-02", "fecha_txt": "2 de noviembre de 2025",
        "titulo": "Florencia: el Palazzo Vecchio por dentro",
        "lead": "Cierro el domingo gratis en el Palazzo Vecchio: el salón de los Quinientos, la leyenda del Leonardo escondido bajo los frescos de Vasari y una sala con el mundo entero pintado en las paredes. Y al salir, Hércules y Neptuno.",
        "desc": "Noviembre de 2025: el Palazzo Vecchio de Florencia, el Salone dei Cinquecento, la sala de los mapas, la Loggia dei Lanzi y la fuente de Neptuno.",
        "resumen": "El salón de los Quinientos, la sala de los mapas y la Loggia dei Lanzi.",
        "desde": "Escrito en Florencia",
        "hero": ("2025-11-02-florencia-salone", "El Salone dei Cinquecento del Palazzo Vecchio desde arriba", "50% 40%"),
        "pie_hero": ("Palazzo Vecchio", "Florencia"),
        "card": ("2025-11-02-florencia-globo", "El globo de la sala de los mapas del Palazzo Vecchio"),
    },
    {
        "slug": "florencia-pitti-y-boboli",
        "viaje": "Florencia, 2025",
        "fecha": "2025-11-02", "fecha_txt": "2 de noviembre de 2025",
        "titulo": "Florencia: Pitti y Boboli hasta la noche",
        "lead": "El último cartucho del domingo gratis: los Jardines de Boboli con la ciudad a los pies, la Gruta Grande de Buontalenti y, dentro del Palazzo Pitti, la Galería Palatina y una Sala Blanca de lámparas encendidas cuando ya es de noche.",
        "desc": "Noviembre de 2025: el Palazzo Pitti y los Jardines de Boboli en Florencia, la Gruta Grande, la Galería Palatina y la Sala Blanca.",
        "resumen": "Boboli, la Gruta Grande y la Sala Blanca del Palazzo Pitti para cerrar el domingo.",
        "desde": "Escrito en Florencia",
        "hero": ("2025-11-02-florencia-sala-bianca", "La Sala Blanca del Palazzo Pitti con lámparas encendidas", "50% 40%"),
        "pie_hero": ("Palazzo Pitti", "Florencia"),
        "card": ("2025-11-02-florencia-grotta", "La Gruta Grande de Boboli"),
    },
    {
        "slug": "pisa-la-plaza-de-los-milagros",
        "viaje": "Florencia, 2025",
        "fecha": "2025-11-03", "fecha_txt": "3 de noviembre de 2025",
        "titulo": "Pisa: la plaza de los Milagros",
        "lead": "Último día en la Toscana y cielo azul en Pisa. El baptisterio, la catedral y la torre sobre un césped verdísimo; dentro de la catedral, mosaicos de oro y san Ranieri en su urna; y una escapada a la Piazza dei Cavalieri.",
        "desc": "Noviembre de 2025: excursión a Pisa. La plaza de los Milagros, el baptisterio, el interior de la catedral, la urna de san Ranieri y la Piazza dei Cavalieri.",
        "resumen": "El baptisterio, la catedral por dentro y la Piazza dei Cavalieri.",
        "desde": "Escrito en Pisa",
        "hero": ("2025-11-03-pisa-plaza", "La plaza de los Milagros de Pisa con el baptisterio, la catedral y la torre", "50% 55%"),
        "pie_hero": ("Pisa", "Italia"),
        "card": ("2025-11-03-pisa-duomo-fachada", "La fachada de la catedral de Pisa"),
    },
    {
        "slug": "pisa-subir-a-la-torre",
        "viaje": "Florencia, 2025",
        "fecha": "2025-11-03", "fecha_txt": "3 de noviembre de 2025",
        "titulo": "Pisa: subir a la torre que se inclina",
        "lead": "Las fotos de rigor empujando la torre y, después, la subida: un nivel Zeiss que mide cuánto gira, un tubo de piedra hueco, escalones gastados que te desequilibran y, arriba, las campanas de bronce con Pisa a los pies.",
        "desc": "Noviembre de 2025: subida a la torre inclinada de Pisa. La base, el interior hueco, la escalera y las campanas del campanario.",
        "resumen": "La torre inclinada por fuera, por dentro y desde las campanas.",
        "desde": "Escrito en Pisa",
        "hero": ("2025-11-03-pisa-torre", "La torre inclinada de Pisa bajo un cielo azul", "50% 40%"),
        "pie_hero": ("Torre de Pisa", "Italia"),
        "card": ("2025-11-03-pisa-campana-1890", "Aitor junto a una campana en lo alto de la torre de Pisa"),
    },
    {
        "slug": "roma-del-coliseo-a-la-fontana-di-trevi",
        "viaje": "Roma, 2025",
        "fecha": "2025-11-20", "fecha_txt": "20 de noviembre de 2025",
        "titulo": "Roma: del Coliseo a la Fontana di Trevi",
        "lead": "Héctor y Manuela vienen a verme y nos vemos en Roma. Primer día: el Coliseo, el Foro, las vistas desde el Vittoriano, la mano en la Bocca della Verità, el Panteón de día y de noche, la moneda en la Fontana di Trevi y pasta romana para cerrar.",
        "desc": "Noviembre de 2025: primer día en Roma con Héctor y Manuela. El Coliseo, el Foro Romano, el Vittoriano, la Bocca della Verità, el Panteón y la Fontana di Trevi.",
        "resumen": "Coliseo, Foro, Panteón y Trevi con Héctor y Manuela.",
        "desde": "Escrito en Roma",
        "hero": ("2025-11-20-roma-vista-coliseo", "El Coliseo al fondo de la avenida de los Foros Imperiales vista desde el Vittoriano", "50% 55%"),
        "pie_hero": ("Roma", "Italia"),
        "card": ("2025-11-20-roma-trevi", "La Fontana di Trevi de noche"),
    },
    {
        "slug": "roma-la-cripta-de-los-capuchinos",
        "viaje": "Roma, 2025",
        "fecha": "2025-11-21", "fecha_txt": "21 de noviembre de 2025",
        "titulo": "Roma: la cripta de los Capuchinos y el Coliseo de noche",
        "lead": "Por la mañana, solo, bajo a la cripta de los Capuchinos: capillas decoradas con los huesos de miles de frailes. Por la noche, el Coliseo encendido y una cena con Jordana y su familia, que han venido a pasar el fin de semana.",
        "desc": "Noviembre de 2025: la cripta de los Capuchinos en la via Veneto de Roma, el Coliseo iluminado de noche y una cena con amigos.",
        "resumen": "La cripta de huesos de los Capuchinos, el Coliseo de noche y una cena con Jordana y su familia.",
        "desde": "Escrito en Roma",
        "hero": ("2025-11-21-roma-coliseo-noche", "El Coliseo de noche con los arcos iluminados", "50% 45%"),
        "pie_hero": ("Roma", "Italia"),
        "card": ("2025-11-21-roma-cripta-calaveras", "Muro de calaveras en la cripta de los Capuchinos"),
    },
    {
        "slug": "roma-un-dia-en-el-vaticano",
        "viaje": "Roma, 2025",
        "fecha": "2025-11-22", "fecha_txt": "22 de noviembre de 2025",
        "titulo": "Roma: de Trevi a los Museos Vaticanos",
        "lead": "Un día de turismo todos juntos: Trevi de día, la escalinata de la plaza de España y, al otro lado del Tíber, los Museos Vaticanos. La Galería de los Mapas, la sala de Constantino, la Pinacoteca, una gaviota que posa y la escalera en espiral.",
        "desc": "Noviembre de 2025: Fontana di Trevi, plaza de España y los Museos Vaticanos: Galería de los Mapas, Estancias de Rafael, Pinacoteca y la escalera de caracol.",
        "resumen": "Trevi, la plaza de España y los Museos Vaticanos en grupo.",
        "desde": "Escrito en Roma",
        "hero": ("2025-11-22-roma-mapas", "La Galería de los Mapas de los Museos Vaticanos", "50% 40%"),
        "pie_hero": ("Museos Vaticanos", "Ciudad del Vaticano"),
        "card": ("2025-11-22-roma-escalera", "La escalera de caracol de los Museos Vaticanos"),
    },
    {
        "slug": "roma-san-pedro-y-sant-angelo-de-noche",
        "viaje": "Roma, 2025",
        "fecha": "2025-11-22", "fecha_txt": "22 de noviembre de 2025",
        "titulo": "Roma: San Pedro y Sant'Angelo de noche",
        "lead": "Al salir de los museos ya es de noche: la plaza de San Pedro casi vacía y brillante, la cúpula encendida, la via della Conciliazione y, al final, el Castel Sant'Angelo en naranja con su puente de ángeles.",
        "desc": "Noviembre de 2025: la plaza de San Pedro, la columnata de Bernini, la via della Conciliazione y el Castel Sant'Angelo iluminados de noche.",
        "resumen": "San Pedro, la Conciliazione y el Castel Sant'Angelo de noche.",
        "desde": "Escrito en Roma",
        "hero": ("2025-11-22-roma-san-pedro", "La basílica de San Pedro iluminada de noche", "50% 50%"),
        "pie_hero": ("Ciudad del Vaticano", "Roma"),
        "card": ("2025-11-22-roma-santangelo", "El Castel Sant'Angelo iluminado de noche"),
    },
    {
        "slug": "milan-free-tour-con-rebeca",
        "viaje": "Milán, 2025",
        "fecha": "2025-12-02", "fecha_txt": "2 de diciembre de 2025",
        "titulo": "Milán por capas: free tour con Rebeca",
        "lead": "Tres meses en Milán y por fin un free tour para entenderla. Con Rebeca: el dedo de Cattelan frente a la Bolsa, las ruinas del palacio imperial romano, Sant'Ambrogio, Constantino con publicidad detrás y la Darsena en la niebla.",
        "desc": "Diciembre de 2025: free tour por Milán. Piazza Affari y L.O.V.E. de Cattelan, el palacio imperial romano, la torre de los Gorani, Sant'Ambrogio, San Lorenzo, Sant'Eustorgio y la Darsena.",
        "resumen": "La Milán romana, Sant'Ambrogio y la Darsena en un día gris.",
        "desde": "Escrito en Milán",
        "hero": ("2025-12-02-milan-santambrogio", "El atrio de la basílica de Sant'Ambrogio de Milán", "50% 45%"),
        "pie_hero": ("Milán", "Italia"),
        "card": ("2025-12-02-milan-borsa", "La escultura L.O.V.E. frente a la Bolsa de Milán"),
    },
    {
        "slug": "venecia-el-palacio-ducal",
        "viaje": "Venecia, 2025",
        "fecha": "2025-12-06", "fecha_txt": "6 de diciembre de 2025",
        "titulo": "Venecia: llegar por el agua y entrar en el Palacio Ducal",
        "lead": "Tres días en Venecia antes de despedirme de Italia. Al salir de la estación, el Gran Canal; por los callejones, un campanario torcido; y en el Palacio Ducal, un patio de encaje de piedra, la Escalera de Oro, salas forradas de Tintoretto y Veronés y la laguna a contraluz.",
        "desc": "Diciembre de 2025: llegada a Venecia y visita al Palacio Ducal. El Gran Canal, el patio, la Escalera de Oro, las salas con Tintoretto y Veronés, la armería y la vista de San Giorgio Maggiore.",
        "resumen": "El Gran Canal, el patio del Palacio Ducal, la Escalera de Oro y la laguna a contraluz.",
        "desde": "Escrito en Venecia",
        "hero": ("2025-12-05-venecia-patio", "El patio del Palacio Ducal de Venecia con las cúpulas de San Marcos", "50% 50%"),
        "pie_hero": ("Venecia", "Italia"),
        "card": ("2025-12-05-venecia-canal-grande", "El Gran Canal con San Simeone Piccolo"),
    },
    {
        "slug": "venecia-de-san-marcos-a-la-accademia",
        "viaje": "Venecia, 2025",
        "fecha": "2025-12-06", "fecha_txt": "6 de diciembre de 2025",
        "titulo": "Venecia: de San Marcos a la Accademia",
        "lead": "La tarde del primer día entero: San Marcos reflejada en un charco, el árbol de Navidad junto al Palacio Ducal, la basílica llena de oro y velas, el Gran Canal desde Rialto, campanarios que se inclinan y la postal de la Salute desde el puente de la Accademia.",
        "desc": "Diciembre de 2025: la plaza y la basílica de San Marcos, el puente de Rialto, el Campo Santo Stefano y el Gran Canal desde el puente de la Accademia.",
        "resumen": "San Marcos, Rialto, Santo Stefano y la Salute desde la Accademia.",
        "desde": "Escrito en Venecia",
        "hero": ("2025-12-06-venecia-accademia", "El Gran Canal desde el puente de la Accademia con la Salute al fondo", "50% 50%"),
        "pie_hero": ("Venecia", "Italia"),
        "card": ("2025-12-06-venecia-san-marcos-reflejo", "San Marcos reflejada en un charco"),
    },
    {
        "slug": "venecia-ultimo-dia-y-una-gondola",
        "viaje": "Venecia, 2025",
        "fecha": "2025-12-07", "fecha_txt": "7 de diciembre de 2025",
        "titulo": "Venecia: último día, marea y una góndola",
        "lead": "El último día amanece con la plaza de San Marcos llena de charcos y el agua de la laguna subiendo hasta las góndolas. Sesión de fotos frente a la basílica y el campanile, un saludo a Tommaseo y, por fin, un rato en góndola por el Gran Canal.",
        "desc": "Diciembre de 2025: último día en Venecia. La plaza de San Marcos con la marea, las góndolas en la orilla, el Campo Santo Stefano y un paseo en góndola por el Gran Canal.",
        "resumen": "San Marcos con charcos, las góndolas con la marea y por fin un paseo en góndola.",
        "desde": "Escrito en Venecia",
        "hero": ("2025-12-07-venecia-gondolas", "Góndolas amarradas con la marea y San Giorgio Maggiore al fondo", "50% 55%"),
        "pie_hero": ("Venecia", "Italia"),
        "card": ("2025-12-07-venecia-gondola", "Aitor en góndola por el Gran Canal"),
    },
]
CUERPOS_VIAJES = {}


def viajes_ordenados():
    """Todos los artículos de viajes en orden cronológico estricto (por fecha)."""
    inicio = {}
    for v in VIAJES:
        inicio[v["viaje"]] = min(inicio.get(v["viaje"], v["fecha"]), v["fecha"])
    return sorted(VIAJES, key=lambda v: v["fecha"])


def tarjeta_diario(a, sizes="(max-width:640px) 80vw, 25vw"):
    foto, alt = a["card"]
    w, h = Image.open(os.path.join(ROOT, "assets/img/diario", foto + "-1600.webp")).size
    src = f"/assets/img/diario/{foto}"
    im = (f'<img src="{src}-800.webp" srcset="{src}-800.webp 800w, {src}-1600.webp {w}w" sizes="{sizes}" '
          f'width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">')
    return (f'<a class="tarjeta" href="/experiencias/{a["slug"]}/">{im}<span class="chip">Capítulo {a["cap"]}</span>'
            f'<div class="tarjeta-texto"><h3>{a["titulo"]}</h3><time datetime="{a["fecha"]}">{a["fecha_txt"]}</time></div></a>')


def tarjeta_viaje(v, sizes="(max-width:640px) 80vw, 25vw"):
    foto, alt = v["card"]
    w, h = Image.open(os.path.join(ROOT, "assets/img/diario", foto + "-1600.webp")).size
    src = f"/assets/img/diario/{foto}"
    im = (f'<img src="{src}-800.webp" srcset="{src}-800.webp 800w, {src}-1600.webp {w}w" sizes="{sizes}" '
          f'width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">')
    return (f'<a class="tarjeta" href="/experiencias/{v["slug"]}/">{im}<span class="chip">{v["viaje"]}</span>'
            f'<div class="tarjeta-texto"><h3>{v["titulo"]}</h3><time datetime="{v["fecha"]}">{v["fecha_txt"]}</time></div></a>')


# ---------------- Inicio ----------------
home_hero = f"""  <section class="hero">
    <div class="hero-foto">{img("wanaka-roys-peak", "Vista panorámica desde Roys Peak, Wanaka", eager=True, pos="55% 40%")}</div>
    <div class="wrap hero-inner">
      <div>
        <h1>Euforia<br>Viajera</h1>
        <p>Viajes, experiencias y aprendizajes desde 2017. De la Working Holiday Visa en Nueva Zelanda y Australia a otros rincones del mundo.</p>
        <div class="acciones">
          <a class="btn btn-claro" href="/experiencias/">Ver experiencias</a>
          <a class="btn btn-linea" href="/working-holiday-visa/">Working Holiday Visa</a>
        </div>
      </div>
      <p class="pie-foto"><span class="mano">Roys Peak, Wanaka</span><small>44°42′ S, 169°03′ E</small></p>
    </div>
  </section>"""

carrusel = "\n".join("        " + tarjeta_diario(a) for a in ARTICULOS if a["cap"] in WHV_DESTACADOS)
viajes_home = ""
if VIAJES:
    viajes_home = """
  <section class="seccion">
    <div class="wrap">
      <div class="cabecera-seccion">
        <h2>Últimos viajes</h2>
        <a class="enlace" href="/experiencias/">Ver todos los viajes</a>
      </div>
      <div class="carrusel aparece">
""" + "\n".join("        " + tarjeta_viaje(v) for v in viajes_ordenados()[::-1][:8]) + """
      </div>
    </div>
  </section>
"""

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
        <span class="sello">Etapa cerrada · 2017–2019</span>
        <h2>Working Holiday Visa: Nueva Zelanda y Australia</h2>
        <p>El diario completo de diecinueve meses viviendo, trabajando y viajando al otro lado del mundo. {WHV_N} capítulos, desde el día que me fui de Madrid hasta el día que volví.</p>
        {ruta_html("ruta")}
        <div class="acciones-fila">
          <a class="btn btn-lago" href="/working-holiday-visa/">Ver el diario completo</a>
          <a class="btn btn-borde" href="/experiencias/{ARTICULOS[0]['slug']}/">Empezar por el capítulo 1</a>
        </div>
      </div>
    </div>
  </section>

{viajes_home}
  <section class="seccion seccion-niebla">
    <div class="wrap">
      <div class="cabecera-seccion">
        <div><span class="mano etiqueta-mano">Working Holiday · 2017–2019</span><h2>Momentos del diario</h2></div>
        <a class="enlace" href="/working-holiday-visa/">Ver los {WHV_N} capítulos</a>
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
        <p>La Working Holiday Visa en Nueva Zelanda y Australia ya está contada entera. A partir de aquí, el resto de viajes que han ido dejando huella, cada uno en su sitio.</p>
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

# ---------------- Working Holiday Visa (etapa cerrada) ----------------
def entrada_cap(a):
    foto, alt = a["card"]
    w, h = Image.open(os.path.join(ROOT, "assets/img/diario", foto + "-1600.webp")).size
    src = f"/assets/img/diario/{foto}"
    im = (f'<img src="{src}-800.webp" srcset="{src}-800.webp 800w, {src}-1600.webp {w}w" '
          f'sizes="(max-width:640px) 100vw, (max-width:980px) 50vw, 33vw" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">')
    return ('        <a class="entrada aparece" href="/experiencias/' + a["slug"] + '/">\n'
            f'          <div class="entrada-foto">{im}<span class="chip">Capítulo {a["cap"]}</span></div>\n'
            f'          <h3>{a["titulo"]}</h3>\n'
            f'          <p>{a["resumen"]}</p>\n'
            f'          <time class="meta" datetime="{a["fecha"]}">{a["fecha_txt"]}</time>\n'
            '        </a>')


def bloque_etapa(nombre, cuando, ini, fin, texto):
    caps = [a for a in ARTICULOS if ini <= a["cap"] <= fin]
    return f"""      <section class="etapa" id="etapa-{ini}">
        <div class="etapa-cabecera aparece">
          <span class="meta">Capítulos {ini} a {fin} · {cuando}</span>
          <h2>{nombre}</h2>
          <p class="lead">{texto}</p>
        </div>
        <div class="rejilla-blog">
""" + "\n".join(entrada_cap(a) for a in caps) + """
        </div>
      </section>"""


etapas_nav = "\n".join(f'          <li><a href="#etapa-{ini}">{nombre}</a></li>' for nombre, _, ini, _, _ in WHV_ETAPAS)
whv_body = hoja(f"""      <div class="cuerpo">
      <div class="texto">
        <section class="aparece">
          <span class="sello">Etapa cerrada · noviembre de 2017 a junio de 2019</span>
          <h2>Diecinueve meses al otro lado del mundo</h2>
          <p class="lead">En noviembre de 2017 me fui de Madrid con una maleta envuelta en plástico, dos visados Working Holiday y una carpeta llena de papeles. Volví en junio de 2019 con un trabajo esperándome en Valencia.</p>
          <p>Entre medias: cocinas en Auckland, la isla Sur en coche, casi seis meses de camarero en una isla de Australia, la costa este en furgoneta, el desierto hasta Darwin y un mes por el sudeste asiático antes de volver a casa. Todo contado como un diario, día a día, en el momento en que pasaba.</p>
          <ul class="cifras">
            <li><strong>{WHV_N}</strong><span>capítulos</span></li>
            <li><strong>19</strong><span>meses</span></li>
            <li><strong>6</strong><span>países</span></li>
          </ul>
          <div class="acciones-fila">
            <a class="btn btn-lago" href="/experiencias/{ARTICULOS[0]['slug']}/">Empezar por el capítulo 1</a>
            <a class="btn btn-borde" href="/experiencias/{ARTICULOS[-1]['slug']}/">Leer el final</a>
          </div>
        </section>
        <section class="aparece">
          <h2>El viaje, año a año</h2>
          {ruta_html("cronologia")}
        </section>
      </div>
      <aside class="lateral">
        <h2>Las etapas</h2>
        <ul>
{etapas_nav}
          <li><a href="/experiencias/">Otros viajes</a></li>
        </ul>
      </aside>
      </div>
      <div class="etapas">
""" + "\n".join(bloque_etapa(*e) for e in WHV_ETAPAS) + """
      </div>""") + """

  <section class="cita">
    <div class="wrap">
      <blockquote><p>Una etapa para aprender a vivir con menos cosas y más historias.</p></blockquote>
    </div>
  </section>"""

write("working-holiday-visa/index.html", page("/working-holiday-visa/", "Working Holiday Visa: el diario completo (2017–2019) | Euforia Viajera",
      f"El diario completo de mi Working Holiday Visa en Nueva Zelanda y Australia, de noviembre de 2017 a junio de 2019: {WHV_N} capítulos, de Auckland a la vuelta a casa.",
      hero_pagina("sydney-opera", "Ópera de Sídney junto al mar", "Working Holiday Visa",
                  f"Nueva Zelanda, Australia y el sudeste asiático entre 2017 y 2019. Una etapa cerrada, contada entera en {WHV_N} capítulos.",
                  kicker="Diario completo · 2017–2019", pie=("Sídney", "Australia"), pos="60% 45%"),
      whv_body))

# ---------------- Destinos ----------------
DEST = [("wanaka-roys-peak", "Nueva Zelanda", "Working Holiday Visa, montaña, lagos y rutas inolvidables."),
        ("sydney-opera", "Australia", "Sídney, costa y una nueva forma de mirar el viaje."),
        ("bali-puerta", "Indonesia", "Bali, templos, cultura y caos bonito."),
        ("singapur-marina", "Singapur", "Arquitectura, modernidad y contraste asiático."),
        ("vietnam-lago", "Vietnam", "Paisajes verdes, agua, montañas y calma."),
        ("tailandia-ayutthaya", "Tailandia", "Templos, historia y rutas por el sudeste asiático.")]
DEST_ENLACE = {"Nueva Zelanda": "/working-holiday-visa/#etapa-1", "Australia": "/working-holiday-visa/#etapa-44",
               "Indonesia": "/working-holiday-visa/#etapa-91", "Singapur": "/working-holiday-visa/#etapa-91",
               "Vietnam": "/working-holiday-visa/#etapa-100", "Tailandia": "/working-holiday-visa/#etapa-114"}
dest_cards = "\n".join(
    "        " + tarjeta(f, n, DEST_ENLACE.get(n, "/experiencias/"), n, f"<p>{t}</p>", sizes="(max-width:640px) 100vw, 50vw", destino=True)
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

# ---------------- Experiencias: otros viajes ----------------
def entrada_viaje(v):
    foto, alt = v["card"]
    w, h = Image.open(os.path.join(ROOT, "assets/img/diario", foto + "-1600.webp")).size
    src = f"/assets/img/diario/{foto}"
    im = (f'<img src="{src}-800.webp" srcset="{src}-800.webp 800w, {src}-1600.webp {w}w" '
          f'sizes="(max-width:640px) 100vw, (max-width:980px) 50vw, 33vw" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">')
    return ('        <a class="entrada aparece" href="/experiencias/' + v["slug"] + '/">\n'
            f'          <div class="entrada-foto">{im}<span class="chip">{v["viaje"]}</span></div>\n'
            f'          <h3>{v["titulo"]}</h3>\n'
            f'          <p>{v["resumen"]}</p>\n'
            f'          <time class="meta" datetime="{v["fecha"]}">{v["fecha_txt"]}</time>\n'
            '        </a>')


if VIAJES:
    viajes_html = '      <div class="rejilla-blog">\n' + "\n".join(
        entrada_viaje(v) for v in viajes_ordenados()) + '\n      </div>'
else:
    viajes_html = """      <div class="vacio aparece">
        <p class="mano">Próximamente</p>
        <p>Aquí irán los viajes que vinieron después: cada uno con su historia y sus fotos. El primero está en camino.</p>
      </div>"""

primera = ARTICULOS[0]
exp_body = hoja(f"""      <a class="bloque-whv aparece" href="/working-holiday-visa/">
        <div class="bloque-whv-foto">{img("wanaka-roys-peak", "Vista desde Roys Peak, Wanaka", sizes="(max-width:980px) 100vw, 45vw", pos="55% 40%")}</div>
        <div class="bloque-whv-texto">
          <span class="sello sello-claro">Etapa cerrada · 2017–2019</span>
          <h2>El diario de la Working Holiday</h2>
          <p>Nueva Zelanda, Australia y el sudeste asiático en {WHV_N} capítulos. Una etapa completa, con su principio y su final, que tiene su propia sección.</p>
          <span class="enlace-claro">Ver el diario completo</span>
        </div>
      </a>

      <div class="cabecera-seccion cabecera-viajes">
        <div><span class="mano etiqueta-mano">Después de la Working Holiday</span><h2>Otros viajes</h2><p class="lead">Los viajes que vinieron después, contados uno a uno.</p></div>
      </div>
{viajes_html}""")
write("experiencias/index.html", page("/experiencias/", "Experiencias | Euforia Viajera",
      "Viajes contados sin prisa. El diario completo de la Working Holiday Visa (2017–2019) y los viajes que vinieron después.",
      hero_pagina("vietnam-lago", "Paisaje de Vietnam con lago y montañas", "Experiencias",
                  "Viajes contados sin prisa. La Working Holiday tiene su propio diario; aquí empiezan todos los demás.",
                  kicker="Historias viajeras", pie=("Vietnam", ""), pos="50% 60%"),
      exp_body))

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
          <li><a href="/experiencias/">Ver experiencias</a></li>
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
          <li><a href="/experiencias/">Experiencias</a></li>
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
            + "".join(f'<figure class="polaroid-suelta">{dimg(x[0], x[1], sizes="(max-width:640px) 48vw, 300px", pos=(x[3] if len(x) > 3 else None))}<figcaption>{x[2]}</figcaption></figure>' for x in (a, b))
            + '</div>')


def trayecto(paradas, aqui, estoy=False):
    """paradas: lista de ciudades; aqui: índice del tramo en curso (entre parada i e i+1)."""
    items = []
    llegado = estoy or aqui >= len(paradas) - 1
    for i, p in enumerate(paradas):
        estado = "hecho" if i <= aqui else "pendiente"
        if llegado and i == aqui:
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
<p>Si ayer, paseando por el museo, me hubieran dicho que hoy cenaría en mi propia casa, no me lo habría creído. Pues aquí estoy: tengo piso y esta noche hemos brindado por ello con vino tinto.</p>

<h2>Adiós, YMCA</h2>
<p>Después de una semana viendo pisos compartidos, por fin tengo casa: un piso en el centro de Auckland. Se acabó dormir con la maleta a medio abrir y vivir pendiente de la hora de salida del hostel.</p>
<p>Lo mejor del piso no son las paredes, sino la gente que hay dentro.</p>

<h2>Una casa, cuatro banderas</h2>
<p>Vivo con Anais, una chica mexicana, con un chico de Nueva Zelanda y con otro de Canadá. Cuatro países debajo del mismo techo.</p>
<p>Con un neozelandés y un canadiense en casa, el inglés va a ser obligatorio hasta para pedir la sal. Y con Anais, al menos, tendré con quién desahogarme en español cuando no me salga una palabra.</p>
{foto("2017-11-14-cena-piso", "Selfie en la mesa de la cena de bienvenida con mis compañeros de piso y las luces de la ciudad al fondo", "La cena de bienvenida en el piso nuevo", ancha=True)}
<p>Para estrenar la convivencia hemos hecho una cena de bienvenida: ensalada, una botella de tinto y las luces de la ciudad al otro lado de la ventana. Nada del otro mundo. Y, a la vez, todo un mundo para alguien que hace una semana aterrizaba sin saber muy bien dónde se metía.</p>

<h2>Lo que queda en la lista</h2>
<p>Esta semana toca ver escuelas con Iñigo. Y después, lo más importante: trabajo. Pero hoy no. Hoy toca disfrutar de tener, por fin, una llave propia en el bolsillo.</p>

{lista("La lista del domingo, actualizada", [
    (True, "Llegar a Auckland"),
    (True, "Una cama en el YMCA, de momento"),
    (True, "Encontrar piso compartido"),
    (False, "Ver escuelas con Iñigo"),
    (False, "Conseguir trabajo para ahorrar y viajar"),
])}

<p>Tres de cinco en una semana. Nada mal para alguien que llegó desorientado.</p>

{posdata("22 de noviembre de 2017", f"""
<p>Han pasado nueve días desde que escribí todo esto y tenía que volver para añadir algo: la vida aquí empieza a coger ritmo.</p>
<p>Ya tengo escuela. Me he decidido por Worldwide, en el centro de Auckland: inglés todos los días con gente de medio mundo, que es justo lo que venía buscando. Y con Growpro la cosa no se queda en los papeles: organizan quedadas y barbacoas para que los recién llegados no se sientan solos. Funciona. Empiezo a tener amigos.</p>
{foto("2017-11-clase-worldwide", "Foto de grupo de mi clase en la escuela Worldwide, con compañeros de muchos países", "Mi clase en Worldwide: medio mundo en una sola aula", ancha=True)}
<p>En clase ya tengo compañeros de medio mundo. Entre semana, inglés. Al terminar, planes. Esta noche, por ejemplo, cena y cervezas con amigos. Hace dos semanas no tenía ni casa ni escuela. Hoy tengo gente con la que brindar.</p>
{pareja(("2017-11-22-cena-cervezas", "Brindando con cerveza con dos amigos en una terraza", "Cervezas un miércoles cualquiera"), ("2017-11-barbacoa-growpro", "Foto de grupo en una barbacoa de Growpro en un parque", "Las barbacoas de Growpro"))}
""")}

<p class="remate">Ahora toca lo más difícil: encontrar trabajo.</p>
"""



def cuerpo_capitulo_4():
    return f"""
<p>Escribo esto en una casa que esta mañana no sabía que existía, de unas personas a las que no conocía, en un pueblo en el que no tenía pensado dormir. Y todo empezó con un autobús.</p>

{trayecto(["Auckland", "Paihia", "El tour por el norte"], 1, estoy=True)}

<h2>Rumbo al norte</h2>
<p>Anais, mi compañera de piso mexicana, y yo teníamos un plan: subir en autobús de Auckland a Paihia y desde allí hacer un tour por el norte de la Isla Norte. Mochila, ganas y el paisaje de Nueva Zelanda pasando por la ventana.</p>
{foto("2017-11-14-camino-del-norte", "Colinas verdes con casas y una araucaria vistas camino del norte", "Camino del norte", ancha=True)}

<h2>No llegamos</h2>
<p>El plan tenía un fallo: no llegamos a tiempo. El tour se fue sin nosotros y nos quedamos en Paihia con las mochilas a la espalda, mirándonos con cara de «¿y ahora qué?».</p>
<p>No teníamos alojamiento ni plan B. Teníamos una tarde entera por delante en uno de los rincones más bonitos del país. Así que hicimos lo único sensato: caminar.</p>

<h2>Plan B: la Bahía de las Islas</h2>
<p>Paihia está en la Bahía de las Islas, y el nombre no engaña: agua tranquila de un color entre verde y azul, islotes cubiertos de bosque y barcos fondeados por todas partes.</p>
{foto("2017-11-14-paihia-sonrisa", "Sonriendo frente a la bahía con una isla cubierta de bosque al fondo", "Cara de tour perdido, versión feliz")}
{pareja(("2017-11-14-paihia-rocas-espalda", "De espaldas sobre las rocas mirando la bahía", "Explorando las rocas"), ("2017-11-14-paihia-perfil", "De perfil frente al agua con islas al fondo", "Al fondo, un parapente"))}
<p>Bajamos a las rocas, llenas de conchas pegadas, y anduvimos por la orilla sin rumbo. En la arena, un ostrero negro con el pico naranja iba y venía con las olas como si el sitio fuera suyo. Seguramente lo es.</p>
{foto("2017-11-14-paihia-rocas", "Caminando por una plataforma de rocas junto al mar con islas al fondo", "Rocas, mar y ninguna prisa", ancha=True)}
{foto("2017-11-14-paihia-ostrero", "Ostrero negro de pico naranja en la orilla de la playa", "El dueño de la playa")}

<h2>Una tarde sin plan</h2>
<p>Después, césped, sombra y la bahía delante. Anais se tumbó bajo los árboles y yo me senté a mirar el agua. Sin horarios, sin tour y, por primera vez en días, sin ninguna lista que tachar.</p>
{foto("2017-11-14-paihia-anais-cesped", "Anais sentada a la sombra de los árboles junto a la playa de Paihia", "Anais, a la sombra", ancha=True)}
{pareja(("2017-11-14-paihia-cesped", "Sentado en el césped frente al agua con gafas de sol", "Sin prisa", "22% 50%"), ("2017-11-14-paihia-anais", "Anais con gafas de sol bajo un árbol", "Anais"))}
<p>Paihia es pequeño: una calle con palmeras, heladerías, tiendas de recuerdos y gente en chanclas. Se recorre en un rato. Y se disfruta despacio.</p>
{foto("2017-11-14-paihia-calle", "Calle principal de Paihia con palmeras, terrazas y una heladería", "La calle principal de Paihia")}

<h2>Llamar a la puerta</h2>
<p>Cuando empezó a caer la tarde, el problema seguía ahí: no teníamos dónde dormir. Anais tenía unos amigos canadienses viviendo por la zona. No les habíamos avisado. Nos presentamos igual.</p>
<p>Y nos abrieron la puerta. Así, sin más. Esta noche hemos cenado con ellos, todos alrededor de su mesa, como si nos conociéramos de siempre.</p>
{foto("2017-11-14-cena-amigos-canadienses", "Cenando con Anais y sus amigos canadienses alrededor de una mesa de madera", "Cena improvisada con los amigos de Anais", ancha=True)}
<p>Hace ocho días aterricé en este país desorientado. Hoy unos desconocidos me han hecho sitio en su mesa. Creo que esto también va de eso.</p>
<p class="remate">Mañana, segundo intento: el tour que hoy se nos escapó.</p>
"""



def cuerpo_capitulo_5():
    return f"""
<p>Ayer se nos escapó el tour. Hoy no. Autobús desde Paihia y un día entero rumbo al norte, hasta donde se acaba la carretera y empieza el océano.</p>

{trayecto(["Paihia", "Kauris", "Cabo Reinga", "Dunas", "Playa", "Paihia"], 5)}

<h2>Gigantes de madera</h2>
<p>La primera parada ha sido Manginangina, un paseo cortito, de 390 metros, por una pasarela entre kauris, los árboles gigantes de esta parte de Nueva Zelanda. Troncos rectos que suben y suben hasta perderse arriba, entre helechos y un verde que no se acaba.</p>
{pareja(("2017-11-15-manginangina-cartel", "Junto al cartel de Manginangina Kauri Walk en el bosque", "Primera parada"), ("2017-11-15-kauris-pasarela", "En la pasarela de madera del bosque de kauris", "La pasarela"))}
<p>Cinco minutos de paseo, según el cartel. Pero cuesta irse cuando miras hacia arriba.</p>
{foto("2017-11-15-kauris-brazos", "Con los brazos abiertos mirando hacia arriba entre troncos de kauri altísimos", "Mirando hacia arriba, muy arriba", vertical=True)}

<h2>El final de la carretera</h2>
<p>Y después, el cabo Reinga: la punta norte de la Isla Norte. Un faro blanco, acantilados verdes y, abajo, dunas, playas e islotes en un mar de un azul que no parece de verdad.</p>
{foto("2017-11-15-cabo-reinga-vista", "Vista desde lo alto del cabo Reinga de una playa larga con dunas e islotes", "La vista desde el cabo", ancha=True)}
<p>Aquí se juntan el mar de Tasmania y el océano Pacífico. Y para los maoríes es un lugar sagrado: el sitio desde el que las almas emprenden su último viaje. Algo de eso se nota. Es de esos sitios donde uno se queda callado mirando el horizonte.</p>
{pareja(("2017-11-15-cabo-reinga-faro", "Delante del faro blanco del cabo Reinga", "El faro"), ("2017-11-15-cabo-reinga-sonrisa", "Sonriendo con la costa del cabo Reinga detrás", "Ni tan mal", "40% 50%"))}
{foto("2017-11-15-cabo-reinga-anais", "Con Anais sentados en un muro de piedra sobre el acantilado del cabo Reinga", "Anais y yo, en la punta norte", ancha=True)}

<h2>El letrero amarillo</h2>
<p>Junto al faro hay un poste lleno de flechas amarillas con distancias: el ecuador, a 3.827 kilómetros. El polo sur, a 6.211. Tokio, Seúl, Vancouver...</p>
{foto("2017-11-15-cabo-reinga-letrero", "Poste con flechas amarillas que indican distancias al ecuador, al polo sur y a varias ciudades", "Todo queda lejos desde aquí")}
<p>Madrid no aparece. No hace falta: ya sé que está lejísimos.</p>

<h2>Bajar una duna en tabla</h2>
<p>La siguiente parada ha sido de las que no se olvidan: unas dunas de arena enormes, tan altas que la gente de arriba parecía de juguete. Nos han dado una tabla a cada uno, unas instrucciones rápidas y a subir.</p>
{foto("2017-11-15-dunas-grupo", "Grupo de gente con tablas de colores escuchando instrucciones al pie de una duna gigante", "Instrucciones antes de subir", ancha=True)}
<p>Subir cuesta mucho más que bajar. Bajar dura unos segundos, tumbado boca abajo sobre la tabla, con arena en la cara y gritando sin querer.</p>
{pareja(("2017-11-15-dunas-tabla", "Posando descalzo con una tabla azul en la duna", "Listo para bajar"), ("2017-11-15-dunas-selfie", "Selfie con cara de esfuerzo y la tabla en la duna", "Subiendo otra vez", "45% 50%"))}
{foto("2017-11-15-dunas-bajada", "Tumbado sobre la tabla a punto de bajar la duna", "Allá voy")}

<h2>Una playa sin final</h2>
<p>Para terminar, una playa enorme, de esas que se pierden en el horizonte. Arena dura, conchas por todas partes, nubes pesadas y el agua reflejando el cielo. Descalzo, con los vaqueros remangados, he caminado sin rumbo un buen rato.</p>
{foto("2017-11-15-playa-amplia", "De pie descalzo en una playa enorme con el cielo nublado reflejado en la arena mojada", "Una playa que no se acaba", ancha=True)}
{pareja(("2017-11-15-playa-pies", "Pies descalzos sobre la arena mojada entre conchas", "Conchas por todas partes"), ("2017-11-15-playa-perfil", "Caminando de perfil por la orilla", "Sin prisa"))}

<h2>Fajitas en casa ajena</h2>
<p>Al caer la tarde, vuelta a Paihia. Y otra noche en casa de los amigos canadienses de Anais, que ayer nos abrieron la puerta sin avisar y hoy nos la han vuelto a abrir. Esta vez, Anais ha cocinado fajitas para todos. Una mexicana haciendo fajitas para unos canadienses y un español en Nueva Zelanda. Esto ya es otra cosa.</p>
<p>Mañana por la mañana volvemos a Auckland.</p>
<p class="remate">Ayer perdimos un tour. Hoy he llegado al final de Nueva Zelanda.</p>
"""



def cuerpo_capitulo_6():
    return f"""
<p>Es sábado, y esta semana tocaba algo más que clase y piso. Primer fin de semana fuera con amigos: Iñigo, el de Growpro, Iñaki y Aitor. Sí, otro Aitor. Dos en el mismo grupo: cada vez que alguien dice mi nombre, nos giramos los dos.</p>

{trayecto(["Auckland", "Rotorua", "Carretera", "Waitara", "Taranaki"], 3, estoy=True)}

<h2>Subiendo a Rotovegas</h2>
<p>Primera parada: Rotorua. Aquí la llaman Rotovegas, y lo dicen en serio: arriba del monte, al salir de la góndola, te recibe un cartel copiado del de Las Vegas. Abajo, el lago y la ciudad.</p>
{foto("2017-11-18-gondola-selfie", "Selfie de cuatro amigos sonriendo dentro de una cabina de la góndola", "Los cuatro, en la góndola", ancha=True)}
{foto("2017-11-18-rotovegas-brazos", "Cuatro amigos con casco y los brazos en alto delante del cartel Welcome to Fabulous Rotovegas", "Welcome to fabulous Rotovegas", ancha=True)}

<h2>Cuesta abajo y sin frenos (casi)</h2>
<p>Lo mejor estaba arriba: unos carritos sin motor que bajan por una pista de cemento llena de curvas. Casco, un freno de mano y a correr. Ninguno de los cuatro iba a dejar ganar a los demás.</p>
{pareja(("2017-11-18-luge-cascos", "Con casco verde en la cola, haciendo el gesto de surf junto a un amigo con casco azul", "En la cola, con casco", "50% 40%"), ("2017-11-18-rotovegas", "Los cuatro abrazados con casco delante del cartel de Rotovegas", "Antes de bajar"))}
<p>En el casco pone que una vez nunca es suficiente. No pienso discutírselo.</p>

<h2>Carretera hacia la costa</h2>
<p>Después, a la carretera, rumbo a la costa oeste. Kilómetros de colinas verdes, lagos que aparecen de repente y paredes de roca con el asfalto serpenteando abajo. Paramos donde nos apetecía, porque aquí cualquier curva es un mirador.</p>
{foto("2017-11-18-lago", "Lago rodeado de colinas verdes, árboles y cañas en primer plano", "Una de esas paradas", ancha=True)}
{pareja(("2017-11-18-mirador-roca", "Sentado en una roca sobre un mirador, con un acantilado y una carretera que serpentea junto a un río", "Desde arriba"), ("2017-11-18-mirador-espalda", "De espaldas mirando la carretera y el río entre acantilados y pinos", "Por ahí veníamos", "30% 50%"))}

<h2>Atardecer en Waitara</h2>
<p>Llegamos a Waitara con la luz dorada de la tarde. Una playa de arena negra, gaviotas por todas partes, rocas cubiertas de algas y casitas en lo alto del acantilado.</p>
{foto("2017-11-18-waitara-playa", "Playa de arena negra con olas, gaviotas y colinas iluminadas por la luz dorada del atardecer", "Waitara, con la última luz", ancha=True)}
<p>Nos hemos sentado en las rocas con unas cervezas a ver caer el sol. Sin prisa, sin plan, sin nada más que hacer.</p>
{foto("2017-11-18-waitara-sol", "El sol bajando sobre el mar, reflejado en la arena mojada, con un acantilado oscuro a la izquierda", "El sol, bajando", ancha=True)}
{pareja(("2017-11-18-waitara-siluetas", "Tres siluetas a contraluz con los brazos en alto sobre las rocas", "A contraluz"), ("2017-11-18-waitara-brindis", "Cuatro amigos a contraluz brindando con cervezas, con el monte Taranaki al fondo", "Brindis con vistas", "40% 50%"))}
<p>En la foto del brindis, al fondo a la derecha, hay una montaña con forma de cono perfecto. Es el monte Taranaki, un volcán. Y mañana vamos a subirlo.</p>

<h2>A dormir pronto</h2>
<p>Hemos encontrado un hostal para descansar unas horas. Mañana madrugamos mucho: hay que estar temprano al pie de la montaña. Escribo esto con las piernas cansadas de todo el día y la cabeza todavía en ese cielo naranja.</p>
{foto("2017-11-18-waitara-atardecer", "Dos siluetas junto al acantilado frente a un cielo naranja y azul sobre el mar", "Así acabó el sábado", ancha=True)}
<p class="remate">Hoy lo he visto desde la playa. Mañana lo veré desde arriba.</p>
"""



def cuerpo_capitulo_7():
    return f"""
<p>El despertador ha sonado cuando todavía era de noche. En la cocina del hostal, medio dormidos, hemos preparado unos bocadillos, los hemos metido en las mochilas y nos hemos ido. El volcán que ayer veíamos desde la playa nos estaba esperando.</p>

{trayecto(["Hostal", "Parque nacional", "Sendero", "Nieve", "Hielo"], 4)}

<h2>Un volcán con sombrero</h2>
<p>Al llegar, la montaña tenía la cima escondida entre nubes, como si no quisiera que la viéramos todavía. Abajo, matorral verde. Arriba, nieve. Y en medio, un cono casi perfecto.</p>
{foto("2017-11-19-volcan-nubes", "El monte Taranaki nevado con la cima cubierta de nubes y matorral verde delante", "Buenos días, Taranaki", ancha=True)}
<p>Estamos en el Parque Nacional de Egmont, que es el otro nombre del Taranaki. Un vistazo al mapa del cartel, cuatro caras de sueño y para arriba.</p>
{pareja(("2017-11-19-cartel-egmont", "Dos amigos mirando el cartel del Egmont National Park al inicio del sendero", "Mirando el mapa", "40% 50%"), ("2017-11-19-cruce-senderos", "Dos amigos subiendo unos escalones de madera junto a un cruce de senderos con flechas amarillas", "Por aquí"))}

<h2>Por encima de las nubes</h2>
<p>El camino empieza tranquilo, entre matojos dorados y escalones de madera. Pero sube, y sube, y en algún momento te giras y ya no ves el valle: ves nubes. Las tienes debajo. Hemos dejado el mundo un piso más abajo.</p>
{foto("2017-11-19-mar-de-nubes", "Un mar de nubes sobre el valle visto desde la ladera, con matas de hierba dorada", "El valle, debajo de las nubes", ancha=True)}
<p>Y de repente las nubes de arriba también se han ido, y el cielo se ha quedado de un azul casi irreal. Ahí estaba la cima, blanca, muy cerca y muy lejos a la vez.</p>
{foto("2017-11-19-escalones-cima", "De pie en unos escalones de madera con la cima nevada del Taranaki detrás y el cielo azul intenso", "Ahí arriba está la cima", ancha=True)}

<h2>Roca, nieve y piernas</h2>
<p>A partir de ahí, se acabó el paseo. Roca volcánica suelta, lenguas de nieve, escalones metálicos, un poste rojo cada pocos metros para no perder el camino. Cada paso cuesta el doble. Abajo, una antena y una cabaña que ya parecen de juguete.</p>
{foto("2017-11-19-canal-nieve", "Dos amigos subiendo entre rocas y nieve por un canal, con una antena y una cabaña pequeñas allá abajo", "Cada vez más pequeño todo lo de abajo", ancha=True)}
{pareja(("2017-11-19-amigos-arriba", "Dos amigos abrazados en la roca volcánica con el bosque y la costa muy abajo", "Ya queda menos", "45% 50%"), ("2017-11-19-amigo-rocas", "Un amigo sentado entre rocas oscuras y nieve con el cielo azul y nubes abajo", "Descanso merecido", "75% 50%"))}
{foto("2017-11-19-amigo-nieve", "Un amigo con capucha apoyado en un bastón sobre las rocas, con un nevero y la llanura verde hasta el mar", "Desde aquí se ve hasta el mar", ancha=True)}

<h2>El hielo dijo basta</h2>
<p>Hemos subido hasta donde el hielo nos ha dejado. Más arriba la nieve se volvía hielo de verdad, y sin crampones ni piolet aquello ya no era una buena idea. Nos hemos mirado y no ha hecho falta decir nada: hasta aquí.</p>
<p>Me he sentado en una roca a recuperar el aliento. Debajo, el bosque, las granjas, la costa, nubes sueltas como algodones. Arriba, el cielo. Ni rastro del ruido de los últimos dos años.</p>
{foto("2017-11-19-sentado-roca", "Sentado en una roca de la ladera mirando la llanura y las nubes desde muy arriba", "El mejor asiento de Nueva Zelanda", ancha=True)}
<p>Ahí arriba, ese bocadillo de hostal me ha sabido a gloria.</p>
<p class="remate">No he llegado a la cima. He llegado a otro sitio, que hoy me importa más.</p>
"""



def cuerpo_capitulo_8():
    return f"""
<p>Ayer hubo barbacoa de Growpro, y entre salchichas y cervezas alguien soltó la idea: ¿y si mañana nos vamos todos a Bethells? Dicho y hecho. Esta mañana éramos un grupo enorme rumbo a la costa oeste.</p>
<p>En el coche de Iñigo íbamos él, Aitor, yo y un chico español que conocimos ayer en la barbacoa. Vive en una granja. Eso, en ese momento, era solo un dato. Luego ha resultado ser el final del día.</p>

{trayecto(["Auckland", "Bethells", "Pizzas", "La granja", "Auckland"], 4)}

<h2>La costa oeste</h2>
<p>Bethells está a nada de Auckland, pero parece otro planeta. Colinas verdes que caen de golpe al mar, rocas enormes en el agua y una arena casi negra, de origen volcánico. Desde arriba, las olas entran en filas, una detrás de otra, sin prisa.</p>
{foto("2017-11-26-cala", "Una cala de arena negra entre colinas verdes con rocas en el agua y olas", "Primera vista de la playa", ancha=True)}
{foto("2017-11-26-mirador-costa", "Sonriendo con gafas de sol en lo alto, con la playa y las colinas detrás", "Con vistas", ancha=True, pos="30% 50%")}

<h2>Somos un montón</h2>
<p>Hemos subido por un sendero hasta lo alto del acantilado. Españoles, latinos, gente que hace tres semanas no conocía a nadie aquí. Ahora tengo un grupo. Eso, cuando estás a 20.000 kilómetros de casa, vale mucho.</p>
{foto("2017-11-26-costa-panoramica", "La costa vista desde lo alto con una playa larga, rocas y olas blancas", "Desde arriba", ancha=True)}
{pareja(("2017-11-26-grupo-poses", "Seis amigos posando con caras divertidas en lo alto del acantilado", "Seriedad, ante todo", "50% 50%"), ("2017-11-26-playa-arena-negra", "Dos amigos con los brazos abiertos en la playa de arena negra", "Abajo, en la arena", "40% 50%"))}
{foto("2017-11-26-grupo-growpro", "Foto de grupo de unas quince personas sentadas en la hierba con el mar detrás", "La familia Growpro, casi al completo", ancha=True)}
<p>Para comer, pizzas en un restaurante de allí mismo. Después de la caminata, sabían a gloria.</p>

<h2>Un desvío a la granja</h2>
<p>A la vuelta tocaba dejar en su casa al chico de la barbacoa. Y su casa era una granja de verdad: colinas verdes, vallas de madera y un corral lleno de terneros blancos y negros que se acercaban a curiosear en cuanto nos apoyábamos en la valla.</p>
{pareja(("2017-11-26-terneros-valla", "Un amigo apoyado en una valla de madera frente a muchos terneros blancos y negros", "Público atento", "25% 50%"), ("2017-11-26-terneros-cerca", "Apoyado en la valla observando a los terneros en el corral", "Hola, vecinos", "25% 50%"))}
<p>Nos ha enseñado la granja con calma, como quien enseña su casa. Y entonces ha aparecido él.</p>

<h2>El torito blanco</h2>
<p>Un torito pequeño, completamente blanco, que se paseaba suelto por la pradera como si fuera el dueño del lugar. Nada de miedo: se dejaba acariciar, se acercaba, se iba, volvía. Ha sido la estrella de la tarde.</p>
{foto("2017-11-26-torito-pradera", "Un torito blanco en la pradera con dos amigos detrás y terneros pastando al fondo", "La estrella de la tarde", ancha=True)}
{pareja(("2017-11-26-torito-caricia", "Un amigo con gorra acariciando la cabeza del torito blanco", "Hacer amigos"), ("2017-11-26-torito-paseo", "Con gafas de sol junto al torito blanco en la pradera", "Posando con el jefe", "45% 50%"))}
<p>Hace tres semanas aterricé aquí sin conocer a nadie. Hoy he pasado el domingo con quince personas, he comido pizza frente al mar y he acariciado un toro en una granja neozelandesa. No sé muy bien cómo ha pasado. Pero ha pasado.</p>
<p class="remate">Vine buscando un cambio. Creo que hoy me ha encontrado él a mí.</p>
"""



def cuerpo_capitulo_9():
    return f"""
<p>Hoy he hecho algo nuevo: conducir en Nueva Zelanda. Coche de alquiler, Isa de copiloto y rumbo al sur, al Tongariro.</p>

{trayecto(["Auckland", "Carretera", "Hostel", "Tongariro", "Auckland"], 4)}

<h2>Todo al revés</h2>
<p>Aquí se conduce por la izquierda. El volante está a la derecha y las rotondas se toman al revés. Los primeros kilómetros he ido agarrado al volante, repitiendo en voz baja «izquierda, izquierda, izquierda» en cada cruce. Isa, al lado, hacía de copiloto, de GPS y de conciencia.</p>
<p>Poco a poco el cuerpo se acostumbra. Y cuando dejas atrás Auckland, la carretera se vacía, el paisaje se abre y te das cuenta de que estás conduciendo por Nueva Zelanda. Tú. Por la izquierda.</p>
<p>Esta noche dormimos en un hostel cerca del parque. Mañana, temprano, el trekking. Dicen que es uno de los mejores del país. Ya contaré.</p>

<h2>Diez de diciembre: cruzando el Tongariro</h2>
<p>Escribo esto ya de vuelta en Auckland, con las piernas destrozadas y la cabeza llena de colores.</p>
<p>El Parque Nacional de Tongariro es el más antiguo de Nueva Zelanda, y se nota que es tierra de volcanes. Hoy nos ha recibido con niebla. Mucha niebla. Caminábamos entre roca volcánica oscura sin ver más allá de unos metros, y de repente la nube se abría y aparecía todo.</p>
{pareja(("2017-12-09-niebla-isa", "Con Isa con los brazos abiertos sobre la roca volcánica, rodeados de niebla", "Isa y yo, dentro de la nube", "45% 50%"), ("2017-12-09-niebla-mirando-arriba", "Riendo con la cabeza hacia arriba en una ladera de roca volcánica entre la niebla", "Buscando el cielo", "50% 40%"))}

<h2>Un cráter rojo</h2>
<p>Lo primero que nos ha dejado sin palabras ha sido el cráter rojo. Literalmente rojo: tierra de color óxido y rocas negras. Parecía otro planeta. Y yo, en lo alto, con los brazos abiertos y la gorra en la mano, como si lo hubiera conquistado.</p>
{foto("2017-12-09-crater-rojo", "Con los brazos abiertos y la gorra en la mano delante de un cráter de tierra roja y roca negra", "En lo alto del cráter rojo", ancha=True)}

<h2>Los lagos esmeralda</h2>
<p>Y luego, al bajar, los lagos. Tres charcas de agua verde esmeralda y turquesa metidas en el cráter, con vapor saliendo de las laderas y un hilo de gente caminando a su alrededor. El color les viene de los minerales del terreno volcánico. Con la niebla, todavía parecían menos reales.</p>
{foto("2017-12-09-lagos-esmeralda", "Tres lagos de color verde esmeralda y turquesa en un paisaje volcánico con vapor y niebla", "Los lagos esmeralda", ancha=True)}
{pareja(("2017-12-09-lagos-espalda", "De espaldas con gorra mirando el lago verde desde una roca", "Sin palabras", "55% 50%"), ("2017-12-09-lagos-isa", "Isa sentada en una roca sonriendo con el lago verde detrás", "Isa, feliz", "45% 50%"))}

<h2>Bajando por el bosque</h2>
<p>La última parte ha sido otro mundo: un bosque húmedo y verde, escaleras de madera, helechos y musgo por todas partes. Después de horas de roca y niebla, era como volver a la vida. Isa bajaba los escalones saltando. Yo, ya, contando los pasos.</p>
{pareja(("2017-12-09-bosque-escaleras", "Isa saltando con los brazos abiertos en unas escaleras de madera en el bosque", "Isa, con energía de sobra"), ("2017-12-09-bosque-sendero", "Caminando de espaldas con mochila por un sendero en el bosque", "Los últimos metros"))}
<p>Después, coche, carretera y de vuelta a Auckland. Por la izquierda, claro. Esta vez sin repetirlo en voz baja.</p>
<p class="remate">Hace poco más de un mes aterricé aquí desorientado. Hoy he cruzado un volcán y he vuelto conduciendo.</p>
"""



def cuerpo_capitulo_10():
    return f"""
<p>Se acabó el mes intensivo de inglés en la World Wide. Cuatro semanas de clases cada día, compañeros de medio mundo y una profesora que nos ha aguantado a todos. Ya no hay excusa: toca lo que vine a hacer. Trabajar, ahorrar y luego viajar.</p>
{foto("2017-12-14-clase-despedida", "Foto de grupo de la clase de inglés con compañeros de muchos países y la profesora", "La clase de la World Wide, al completo", ancha=True)}

{trayecto(["Clases", "Buscar", "Trials", "Contratado"], 3)}

<h2>Martes: a buscar</h2>
<p>El martes me puse en serio a buscar trabajo. Pensaba que me iba a costar semanas. El jueves, es decir, hoy, ya tenía dos pruebas.</p>
<p>Aquí funciona así: antes de contratarte, te hacen un <em>trial</em>. Vas unas horas, trabajas como uno más y ven cómo te mueves. Tres horas en cada sitio y que hable tu trabajo.</p>

<h2>Jueves: dos trials, dos trabajos</h2>
<p>El primero, en Ostro, un restaurante en Britomart con una sala enorme acristalada mirando al puerto. Por la noche, con las mesas montadas y las luces del agua al fondo, impresiona. Yo no voy a estar en la sala, claro: voy a estar dentro, de <em>kitchenhand</em>, ayudante de cocina. Lo que haga falta.</p>
{pareja(("2017-12-14-ostro-sala", "Sala del restaurante de noche con mesas de mármol y luces del puerto", "La sala de Ostro", "45% 50%"), ("2017-12-14-ostro-pase", "La barra de pase de la cocina de noche con copas alineadas y platos", "El pase, donde salen los platos", "70% 50%"))}
<p>El segundo, a unos pasos, también en Britomart: el Country Club, una pizzería hamburguesería con terraza cubierta, banderines de colores y cocina de freidoras y plancha.</p>
{pareja(("2017-12-14-terraza-country", "Terraza cubierta del Country Club antes de abrir, con taburetes sobre las mesas y banderines de colores", "El Country Club, antes de abrir"), ("2017-12-14-cocina-country", "Cocina de acero inoxidable con freidoras, plancha y estanterías", "Mi otra cocina"))}
<p>Los dos me han dicho que sí. Y yo, a los dos también.</p>

<h2>Las reglas del juego</h2>
<p>El visado Working Holiday tiene su letra pequeña: puedo trabajar como máximo tres meses con cada empleador, eso sí, sin límite de horas. Así que el plan está claro. Tres meses, dos trabajos, todas las horas que pueda. Y con lo ahorrado, a recorrer el país.</p>
<p class="remate">Hace mes y medio aterricé sin trabajo ni piso. Hoy tengo dos cocinas esperándome.</p>

{posdata("marzo de 2018", f"""
<p>Han pasado tres meses. Tres meses casi sin un día de descanso. De una cocina a la otra, del fregadero a la freidora, del turno de mediodía al de la noche. Volvía al piso, dormía y vuelta a empezar.</p>
<p>Ha sido duro. Mucho más de lo que imaginaba. De vez en cuando conseguía escaparme a comer con los amigos, y esas comidas me sabían a gloria. Pero el trabajo me tenía atado.</p>
{foto("2017-12-14-comida-amigos", "Comiendo con amigos en una terraza con lucecitas, carne a la brasa y cervezas en la mesa", "Una de esas comidas que me salvaban la semana")}
<p>Eso sí: la cuenta del banco ya no es la misma. Y eso, en un Working Holiday, significa una cosa. Que se acerca el momento de viajar.</p>
""")}
"""



def cuerpo_capitulo_11():
    return f"""
<p>Anoche fue Nochebuena y la pasé trabajando, entre platos y fogones. Y, sinceramente, no me importó demasiado. Aquí en diciembre es verano, la ciudad huele a vacaciones y la Navidad se vive de otra manera.</p>
<p>Hoy, en cambio, tenía el día para mí. Así que me he ido con María, una amiga de las quedadas de Growpro, a pasar el día de Navidad en Waiheke, una isla en el golfo de Hauraki, a un ferry de distancia de Auckland.</p>

{trayecto(["Nochebuena", "Ferry", "Waiheke", "Vuelta"], 3)}

<h2>Una isla a un ferry de distancia</h2>
<p>Ferry desde el centro, comida preparada de casa en la mochila y a navegar. Al llegar, bahías de agua turquesa llenas de veleros fondeados, colinas doradas y casitas entre los árboles. Parecía una postal.</p>
{foto("2017-12-25-bahia-veleros", "De pie en la orilla con gafas de sol y una bahía llena de veleros detrás", "Bienvenido a Waiheke", ancha=True, pos="40% 50%")}
{foto("2017-12-25-bahia-desde-arriba", "Una bahía de agua turquesa vista desde lo alto, llena de veleros, con colinas verdes alrededor", "La bahía, desde el camino", ancha=True)}

<h2>Caminando por la costa</h2>
<p>Hemos ido por los senderos que bordean la costa, de mirador en mirador. Cada curva tenía una vista mejor que la anterior: islas en el horizonte, acantilados cubiertos de harakeke, el lino neozelandés, y unos árboles que parecían palmeras despeinadas.</p>
{pareja(("2017-12-25-mirador", "Con gafas de sol en un mirador con el mar y varias islas al fondo", "Con vistas al golfo", "25% 50%"), ("2017-12-25-harakeke-mar", "Ladera con lino neozelandés y árboles de copa despeinada sobre el mar turquesa", "Verde y azul", "50% 50%"))}
<p>Y luego está el pohutukawa. Lo llaman el árbol de Navidad de Nueva Zelanda, porque florece justo en diciembre, de un rojo intenso. Aquí no hay abetos ni nieve: hay árboles retorcidos con flores rojas colgando sobre el mar.</p>
{foto("2017-12-25-pohutukawa", "Ramas retorcidas de un pohutukawa con flores rojas sobre el agua turquesa", "El árbol de Navidad de aquí", ancha=True)}

<h2>Primer baño del verano</h2>
<p>Y, claro, había que bañarse. El 25 de diciembre, en bañador, metido en el mar con un islote cubierto de árboles delante. Si me lo llegan a decir hace un año, no me lo creo.</p>
{foto("2017-12-25-agua-sentado", "Sentado en la orilla dentro del agua clara con un islote verde al fondo", "Navidad, versión antípodas", ancha=True)}
{pareja(("2017-12-25-agua-caminando", "Caminando dentro del mar en calma bajo un cielo azul", "Al agua", "50% 60%"), ("2017-12-25-agua-brazos", "Con los brazos en alto dentro del agua, con un islote al lado", "¡Feliz Navidad!", "30% 60%"))}

<h2>Viñedos y arena blanca</h2>
<p>Waiheke es famosa por sus viñedos, y se entiende: filas de viñas bajando hacia el mar, con agapantos azules en los bordes del camino. Y en otra parte de la isla, una playa larga de arena blanca, gente bañándose y nada de prisa.</p>
{pareja(("2017-12-25-agapantos-vinedo", "Agapantos azules en primer plano con un viñedo y el mar al fondo", "Viñas con vistas"), ("2017-12-25-playa-arena", "Playa de arena blanca con gente paseando junto a la orilla", "Arena blanca"))}

<h2>De vuelta</h2>
<p>Al caer la tarde, de vuelta al ferry, con la luz del sol reflejada en el agua y los veleros quietos en la bahía. Cansado, con sal en la piel y la sensación de haber tenido un buen día.</p>
{foto("2017-12-25-ferry", "En la cubierta del ferry con gorra, con veleros y la luz de la tarde sobre el agua", "Despidiéndome de Waiheke", ancha=True, pos="65% 50%")}
<p>Esta mañana, mientras cogíamos el ferry, en España todavía era Nochebuena: aquí vamos doce horas por delante. Ahora allí empieza el día de Navidad. Yo ya lo he vivido entero, en una isla, en verano.</p>
<p class="remate">Mi primera Navidad lejos de casa no ha tenido turrón. Ha tenido mar.</p>
"""



def cuerpo_capitulo_12():
    return f"""
<p>Última noche del año. Hace doce meses no podía imaginarme que la pasaría aquí, en Auckland, en pleno verano y al otro lado del mundo.</p>
<p>El plan ha sido sencillo: cena con María y, después, a ver los fuegos. Nada de fiesta hasta el amanecer. Mañana trabajo.</p>

{trayecto(["Cena", "Sky Tower", "Fuegos", "A casa"], 3)}

<h2>Cena japonesa</h2>
<p>Hemos empezado en un japonés pequeño, con caligrafía colgada en la pared y una lámina del monte Fuji. Tempura, arroz, un par de cervezas y una conversación de esas que solo salen cuando estás lejos de casa: qué hemos hecho este año, qué queremos hacer el siguiente.</p>
{foto("2017-12-31-cena-maria", "María y yo sentados a la mesa en un restaurante japonés con platos y cervezas", "Última cena de 2017", ancha=True)}

<h2>La cuenta atrás</h2>
<p>Al salir, la ciudad ya estaba en la calle. La Sky Tower, iluminada de colores, llevaba la cuenta atrás proyectada en la torre: minutos y segundos para el año nuevo. Hemos ido bajando hacia el puerto entre la gente.</p>
{pareja(("2017-12-31-sky-tower-cuenta-atras", "La Sky Tower iluminada de verde y azul con la cuenta atrás en la torre y la calle llena de gente", "Cuenta atrás en la torre", "50% 30%"), ("2017-12-31-muelle-crucero", "De pie en el muelle de noche con un ferry y un crucero iluminado detrás", "Esperando en el puerto", "60% 50%"))}

<h2>Medianoche</h2>
<p>Y a las doce, la torre ha estallado. Fuegos rojos, blancos y dorados saliendo de la Sky Tower, todo el puerto mirando hacia arriba y un ruido de gente celebrando que me ha puesto la piel de gallina.</p>
{foto("2017-12-31-fuegos-sky-tower", "Fuegos artificiales rojos y blancos alrededor de la Sky Tower, con la multitud mirando desde el puerto", "Feliz 2018", vertical=True)}
<p>Lo más curioso es pensar en España. Aquí vamos doce horas por delante, así que mientras yo brindaba por el año nuevo, allí eran las doce del mediodía del día 31. Mi familia todavía estaba preparando la cena. Yo ya vivía en 2018.</p>
{foto("2017-12-31-selfie-maria", "Selfie con María de noche con la Sky Tower iluminada al fondo", "María y yo, ya en 2018", ancha=True)}
<p>Y luego, a casa. Sin fiesta, sin resaca. Mañana hay turno.</p>
<p class="remate">He empezado el año antes que nadie en casa. Y lo he empezado aquí.</p>

{posdata("semanas después", f"""
<p>Sigue pasando el tiempo y sigo igual: cocina, piso, cocina. Los días se parecen mucho entre ellos.</p>
<p>Entre medias, he cumplido 31 años. Lejos de casa, pero no solo: con amigos, unas cervezas y gorritos de fiesta. Un cumpleaños que no olvidaré.</p>
{foto("2017-12-31-cumpleanos", "Amigos sonriendo alrededor de una mesa de noche con gorros de fiesta y cervezas", "Mi cumpleaños número 31")}
<p>Algún día libre me he escapado a ver una regata en el puerto. Me he subido a uno de los barcos expuestos y me he puesto al timón, aunque sea de mentira.</p>
{foto("2017-12-31-regata-timon", "Al timón de un velero de regata con la vela azul y morada detrás", "Capitán por un rato", vertical=True)}
<p>Y poco más. Seguir trabajando, seguir ahorrando. Pero la cuenta atrás para viajar ya ha empezado.</p>
""")}
"""



def cuerpo_capitulo_13():
    return f"""
<p>Por fin, carretera. Isa, Iñigo y yo, un coche y cuatro días por delante. El plan era no tener demasiado plan: tirar hacia el lago Taupo, bajar luego por la costa este de la Isla Norte y dormir donde nos pillara la noche.</p>

{trayecto(["Auckland", "Taupo", "Carretera", "Costa este", "Auckland"], 4)}

<h2>Casa nueva: de tela</h2>
<p>Primer problema: no teníamos dónde dormir. Así que hemos parado en uno de esos grandes almacenes que hay en cualquier pueblo de Nueva Zelanda, donde venden de todo, y hemos salido con una tienda de campaña, sacos de dormir y una almohada. Todo nuevo, todo con la etiqueta todavía puesta.</p>
{pareja(("2018-02-05-roadtrip-tienda", "Tienda de campaña roja y gris montada junto al coche entre árboles", "Nuestra casa estos días"), ("2018-02-05-roadtrip-tienda-dentro", "Interior de la tienda con tres sacos de dormir extendidos y una almohada", "Tres sacos, cero espacio", "50% 60%"))}
<p>Montarla por primera vez ha tenido su gracia. Pero ahí está, en pie. Esta noche, a dormir en el suelo. Y sinceramente, después de semanas encerrado entre fogones, me parece un hotel de cinco estrellas.</p>

<h2>El lago Taupo</h2>
<p>El lago Taupo es enorme. Tanto que parece el mar: agua azul oscura hasta donde alcanza la vista y montañas en la otra orilla. Me he sentado en el borde de un muelle con los pies colgando y no me he movido en un buen rato.</p>
{foto("2018-02-05-roadtrip-lago-muelle", "Sentado en el borde de un muelle con gorra, mirando el lago azul con montañas al fondo", "Taupo, que parece el mar", ancha=True, pos="70% 50%")}
<p>Al atardecer hemos encontrado un sitio junto al agua con pufs gigantes tirados en la hierba, banderas de medio mundo y el sol bajando sobre el lago. No se puede pedir más.</p>
{pareja(("2018-02-05-roadtrip-lago-atardecer", "Silueta tumbado en un puf a la orilla del lago con el sol de frente y banderas", "Atardecer en el lago", "40% 50%"), ("2018-02-05-roadtrip-pufs-lago", "Dos amigos riendo y peleándose encima de unos pufs gigantes junto al lago", "Guerra de pufs"))}

<h2>Kilómetros y más kilómetros</h2>
<p>Los días siguientes han sido carretera pura. Carreteras rectas entre pinos donde no pasa un coche en minutos, y en una de ellas no he podido resistirme: salto en mitad del asfalto, con los brazos abiertos.</p>
{foto("2018-02-05-roadtrip-salto-carretera", "Saltando con brazos y piernas abiertos en medio de una carretera vacía entre pinos", "Libre", vertical=True)}
<p>Por el camino, un paso a nivel perdido entre helechos. Ni un tren a la vista, así que sesión de fotos. Isa y yo haciendo el tonto con la señal de <em>Railway crossing</em>, y yo paseando por las vías como en una película.</p>
{pareja(("2018-02-05-roadtrip-cruce-tren", "Isa y yo posando junto a una señal de paso a nivel y un stop entre helechos", "Stop, que hay foto"), ("2018-02-05-roadtrip-cruce-tren-poses", "Isa y yo haciendo poses a cada lado de la señal de paso a nivel", "Versión gimnasia"))}
{foto("2018-02-05-roadtrip-vias", "Caminando por unas vías de tren en curva con hierba alrededor", "Por las vías", ancha=True, pos="50% 40%")}

<h2>La costa este</h2>
<p>Y luego, la costa este. Calas de agua turquesa, islotes cubiertos de verde, troncos que el mar ha dejado en la orilla y caballos pastando sueltos al borde del acantilado. Uno se ha acercado a curiosear, como si quisiera salir en la foto.</p>
{foto("2018-02-05-roadtrip-caballos-costa", "Dos caballos en un prado junto a una cala turquesa con islotes y árboles", "Vecinos curiosos", ancha=True)}
<p>Cuatro días intensos. Muchas horas de coche, noches en el suelo, cansancio del bueno y la sensación, por primera vez desde que llegué, de estar viajando de verdad. No visitando: viajando.</p>
<p class="remate">Cuatro días robados a la cocina. Y ahora ya sé para qué estoy ahorrando.</p>
"""



def cuerpo_capitulo_14():
    return f"""
<p>Hoy es domingo y he madrugado, pero por una vez no ha sido para ir a la cocina. Iñigo e Isa se habían apuntado a un duatlón: correr, bici y volver a correr. Yo no. Yo iba de acompañante oficial, con la cámara colgada y ganas de verlos sufrir un poco.</p>

{trayecto(["Madrugón", "Boxes", "Carrera", "Meta"], 3)}

<h2>Antes de la salida</h2>
<p>Hemos llegado temprano, con el sol todavía bajo sobre el agua. La zona de boxes era un mar de bicis colgadas en barras, cascos, zapatillas y cajas con números. Isa e Iñigo buscando su sitio, colocando la bici, repasando todo dos veces. Yo, mirando.</p>
{foto("2018-02-18-amanecer", "El sol de la mañana reflejado sobre el agua en calma, con boyas y una colina a la derecha", "Buenos días, Auckland", ancha=True)}
{pareja(("2018-02-18-boxes", "Isa e Iñigo colocando sus bicis en la zona de boxes", "Dejando las bicis listas", "40% 50%"), ("2018-02-18-yo-boxes", "De pie con gafas de sol junto a la zona de boxes y el mar detrás", "El acompañante oficial", "45% 40%"))}
{foto("2018-02-18-transicion", "Cientos de bicis en la zona de transición, con banderas y el mar al fondo", "Bicis hasta donde alcanza la vista", ancha=True)}
<p>Alrededor, ambiente de domingo: carpas de marcas, mesas de picnic, gente con café en la mano y familias enteras animando. Aquí el deporte se vive así, al aire libre y sin prisa.</p>
{foto("2018-02-18-carpas", "Carpas de colores y mesas de picnic sobre el césped con gente desayunando", "Ambiente de domingo", ancha=True)}

<h2>Gorros amarillos</h2>
<p>El mismo día había también triatlón, así que entre una cosa y otra nos ha tocado ver a los nadadores: una fila de gorros amarillos metidos en el agua junto al muelle, esperando la señal. Y al rato, saliendo a toda prisa, salpicando, quitándose las gafas mientras corrían hacia las bicis.</p>
{pareja(("2018-02-18-salida-agua", "Nadadores con gorros amarillos esperando la salida dentro del agua junto a un muelle", "Esperando la salida"), ("2018-02-18-salida-nadadores", "Nadadores saliendo del agua corriendo junto a una boya hinchable", "¡A por las bicis!"))}

<h2>Mis corredores</h2>
<p>Y luego, ellos. Iñigo, con su mono negro, corriendo por la orilla con cara de estar pasándolo regular. Y yo en la valla, gritando su nombre como si fuera la final de unos Juegos.</p>
{foto("2018-02-18-inigo-orilla", "Iñigo corriendo con mono de triatlón negro por la orilla, con el mar y las colinas detrás", "Iñigo, en plena carrera", ancha=True, pos="55% 45%")}
{pareja(("2018-02-18-inigo-meta", "Iñigo corriendo hacia la meta por un pasillo de césped con público a los lados", "La recta final", "45% 40%"), ("2018-02-18-isa-meta", "Isa con el dorsal sacando músculo y sonriendo", "Isa, terminada y orgullosa"))}
<p>Los dos han terminado. Cansados, sudados y con una sonrisa de oreja a oreja. Isa ha posado sacando bíceps, como tiene que ser.</p>
<p class="remate">Hoy no he corrido ni un metro. Pero he vuelto a casa igual de contento que si lo hubiera hecho.</p>
"""



def cuerpo_capitulo_15():
    return f"""
<p>Otra escapada. Esta vez éramos cinco: Iñigo, Chignas, Aroa, María y yo. Destino, New Plymouth, en la costa de Taranaki. Tres noches para recorrer la zona sin prisa y sin despertador.</p>

{trayecto(["Auckland", "New Plymouth", "La costa", "Auckland"], 3)}

<h2>Primera noche: barbacoa</h2>
<p>Nada más llegar, lo primero: encender la parrilla. Hamburguesas, salchichas, verduras a la brasa y pan tostado colocado en fila sobre la encimera. La foto ha salido movida, pero es que ahí nadie se estaba quieto.</p>
{foto("2018-02-newplymouth-barbacoa", "Dos amigos cocinando de noche en una parrilla con hamburguesas, salchichas y verduras", "Cena de bienvenida", ancha=True)}

<h2>Olas sobre piedras negras</h2>
<p>La costa de aquí no se parece a ninguna otra que haya visto. Prados verdes que terminan de golpe en una playa de cantos negros, olas largas rompiendo una detrás de otra y surfistas esperando la suya en el agua, con el cielo gris encima.</p>
{foto("2018-02-newplymouth-mirando-olas", "De espaldas mirando las olas desde la hierba, con una playa de piedras negras", "Mirando el mar", ancha=True, pos="30% 50%")}
{pareja(("2018-02-newplymouth-orilla", "De pie en la hierba junto a la orilla de piedras negras y el mar", "Al borde de la costa", "25% 55%"), ("2018-02-newplymouth-brazos-roca", "Con los brazos abiertos encima de una roca en la playa de cantos negros", "Rey de la roca", "75% 55%"))}
<p>Como no teníamos tablas, nos hemos conformado con surfear en seco: unos troncos al borde del prado, postura de surfista y a aguantar el equilibrio. Los de verdad, al fondo, con sus tablas.</p>
{pareja(("2018-02-newplymouth-grupo-troncos", "Tres amigos haciendo equilibrios sobre troncos de madera con el mar detrás", "Campeonato de surf en seco"), ("2018-02-newplymouth-surf-tronco", "En postura de surfista sobre un tronco con las olas al fondo", "Mi mejor ola", "30% 55%"))}

<h2>Desayunos sin reloj</h2>
<p>Las mañanas han sido lentas, de esas que tanto echaba de menos entre turno y turno. Desayunos largos en terrazas de madera: tortitas, beicon, plátano a la plancha y café. Nadie mirando la hora.</p>
{foto("2018-02-newplymouth-brunch", "Cuatro amigos desayunando tortitas y beicon en una mesa de madera al aire libre", "Tortitas para empezar el día", ancha=True)}
{foto("2018-02-newplymouth-cafe-selfie", "Selfie con cuatro amigos sonriendo en la mesa de un café luminoso", "Los cinco, en la mesa", ancha=True, pos="40% 50%")}

<h2>Curry para despedirnos</h2>
<p>Y para cerrar, cena en un restaurante indio lleno de farolillos de colores, cojines bordados y una figura de madera con turbante y bigote a la que no he podido resistirme a abrazar.</p>
{foto("2018-02-newplymouth-restaurante-indio", "Sentado en un restaurante indio abrazando una figura de madera pintada con turbante", "Mi nuevo amigo", vertical=True)}
<p>Tres noches que se han pasado volando. Volvemos a Auckland con la piel salada, la tripa llena y la sensación de que este grupo ya es algo más que gente con la que quedar.</p>
<p class="remate">Llegué sin conocer a nadie. Ahora, cuando viajo, viajo con amigos.</p>
"""



def cuerpo_capitulo_16():
    return f"""
<p>Ha sido mi última semana en las cocinas. Tres meses entre fregaderos, freidoras y turnos dobles, y de repente se acabó. Hoy he cerrado la puerta del piso con la mochila hecha y la sensación rara de que algo grande termina y algo todavía más grande empieza.</p>
<p>Iñigo me ha llevado al aeropuerto después de desayunar. Una foto en la acera, un abrazo y para dentro.</p>
{foto("2018-03-21-aeropuerto-inigo", "Con Iñigo en la acera del aeropuerto de Auckland, con la maleta", "Iñigo, el último en despedirme", ancha=True, pos="40% 50%")}

{trayecto(["Auckland", "Christchurch", "La ciudad", "Oamaru"], 2)}

<h2>Aterrizar en la isla Sur</h2>
<p>Un vuelo corto y ya estaba en Christchurch, la ciudad más grande de la isla Sur. Nada más salir, una pared enorme con montañas nevadas impresas y el nombre del aeropuerto. Como para dejar claro qué viene ahora.</p>
{foto("2018-03-21-aeropuerto-christchurch", "Letras de Christchurch Airport sobre un mural de montañas nevadas y un jardín vertical", "La isla Sur me da la bienvenida", ancha=True)}
<p>En el mismo aeropuerto he recogido el coche de alquiler. A partir de aquí, conduzco yo. Por la izquierda, claro, que eso ya lo tengo aprendido.</p>

<h2>Primera tarde: museo y Arts Centre</h2>
<p>Con la tarde por delante, me he ido directo al centro. Edificios de piedra gris, torres y tejados de pizarra que parecen sacados de una ciudad universitaria inglesa. En el patio del Arts Centre, unas esferas amarillas gigantes sobre el césped. Y en cada esquina, postes con flechas para no perderse.</p>
{pareja(("2018-03-21-arts-centre", "Sentado en un murete delante de un edificio de piedra con esferas amarillas en el césped", "En el Arts Centre", "50% 55%"), ("2018-03-21-indicadores", "Poste con flechas hacia el museo, los jardines botánicos, la catedral y el Avon", "Por dónde empiezo", "40% 50%"))}
{foto("2018-03-21-edificio-piedra", "Edificio de piedra gris de estilo gótico con coches aparcados delante", "Piedra gris por todas partes", ancha=True)}
<p>El museo de Canterbury ha sido de esas sorpresas que no esperas. Una calle antigua recreada por dentro, con su zapatero y un biciclo de rueda gigante. Una oruga naranja de la Expedición Transantártica, porque desde Christchurch se sale hacia la Antártida. Y la habitación más rara que he visto nunca: la casa de Fred y Myrtle, con las paredes forradas de conchas de paua, ese molusco neozelandés que brilla en verde y azul.</p>
{pareja(("2018-03-21-museo-biciclo", "Un biciclo antiguo de rueda gigante en una calle recreada dentro del museo", "Una calle de otra época"), ("2018-03-21-museo-antartida", "Vehículo oruga naranja con el rótulo Trans-Antarctic Expedition", "Rumbo a la Antártida"))}
{foto("2018-03-21-casa-paua", "Una habitación con las paredes cubiertas de cientos de conchas de paua brillantes y adornos", "Cientos de conchas de paua, una por una", ancha=True)}

<h2>Cena con Anais</h2>
<p>Y por la noche, una cara conocida. Anais, mi compañera de piso en Auckland, la de las fajitas en Paihia, se vino a Christchurch hace un tiempo y ya trabaja aquí, siguiendo su propia aventura. Hemos cenado juntos y nos hemos puesto al día de todo. Encontrarte con alguien de tu historia en otra isla tiene algo de mágico.</p>

<h2>Veintidós de marzo: la ciudad, a mi aire</h2>
<p>Esta mañana he recorrido Christchurch por mi cuenta, sin prisa y sin plan. Empecé por los jardines botánicos: rosales enormes en flor, un templete blanco con el techo de madera y el sol de marzo, que aquí ya es otoño.</p>
{pareja(("2018-03-21-rosaleda", "Sentado en el césped con gafas de sol delante de rosales en flor", "Entre rosas", "50% 50%"), ("2018-03-21-templete", "De pie en un templete blanco con columnas y techo de madera, rodeado de árboles", "Bandsmens Memorial", "50% 60%"))}
<p>Y luego, el río Avon cruzando la ciudad entre sauces llorones y césped recién cortado. Es de esos sitios donde te sientas un rato y se te olvida mirar el reloj.</p>
{foto("2018-03-21-rio-avon", "El río Avon entre césped, hierba alta y un sauce llorón, con un puente al fondo", "El Avon, tranquilo", ancha=True)}

<h2>Una ciudad que se está levantando</h2>
<p>Lo que más me ha impactado ha sido la catedral. En 2011 un terremoto destrozó buena parte del centro, y la catedral sigue ahí, rota, sujeta por estructuras de acero, con la fachada derrumbada y la hierba creciendo entre las piedras. Alrededor, vallas pintadas de colores, grúas y edificios nuevos que van ocupando los huecos.</p>
{foto("2018-03-21-catedral", "La catedral de Christchurch con una parte derrumbada, estructuras metálicas y una cruz con esculturas", "La catedral, todavía herida", ancha=True)}
{pareja(("2018-03-21-catedral-andamio", "La catedral sostenida por estructuras de acero detrás de una valla pintada con dibujos de colores", "Sostenida a la espera"), ("2018-03-21-heritage", "Edificio histórico de ladrillo y piedra con columnas y un coche antiguo aparcado delante", "Lo que sí resistió"))}
<p>Christchurch no se ha quedado quieta. Ha llenado las vallas de murales, ha puesto pianos en la calle para quien quiera tocarlos y ha vuelto a hacer circular su tranvía antiguo. Yo no he podido resistirme al piano.</p>
{pareja(("2018-03-21-piano", "Tocando un piano antiguo de madera instalado en la calle", "Un piano para cualquiera", "40% 50%"), ("2018-03-21-mural-banco", "Sentado en un banco a rayas delante de un mural de labios rojos gigantes", "Murales en cada esquina", "45% 55%"))}
{foto("2018-03-21-tranvia", "Un tranvía antiguo verde y crema de Christchurch Tramways circulando bajo los árboles", "El tranvía de siempre", ancha=True)}
{pareja(("2018-03-21-torre-reloj", "Torre del reloj victoriana de piedra y hierro con la inscripción Diamond Jubilee 1837-1897", "Diamond Jubilee, 1837-1897"), ("2018-03-21-reina-victoria", "Estatua de la reina Victoria sobre un pedestal rodeado de flores rojas", "La reina, vigilando"))}
<p>Después de comer, arranco el coche y pongo rumbo al sur. Primera parada: Oamaru.</p>
<p class="remate">He venido a recorrer el país. Y la primera ciudad que me encuentro me enseña cómo se vuelve a empezar.</p>
"""



def cuerpo_capitulo_17():
    return f"""
<p>Primer día de verdad en la carretera. Sin cocina, sin horarios, sin nadie esperándome en ningún sitio. Solo yo, el coche y la costa este de la isla Sur bajando hacia el sur.</p>

{trayecto(["Christchurch", "Timaru", "Oamaru"], 2, estoy=True)}

<h2>Un faro en Timaru</h2>
<p>A mitad de camino he parado en Timaru para estirar las piernas. Un faro blanco de madera, con la cúpula roja, entre cipreses oscuros y con el mar de color jade detrás. El cielo, gris. Hacía frío de otoño y no he tenido ninguna prisa por volver al coche.</p>
{foto("2018-03-22-timaru-faro", "De pie con chaqueta junto a un faro blanco de madera con la cúpula roja, entre árboles oscuros y el mar detrás", "Primera parada: Timaru", ancha=True, pos="50% 45%")}

<h2>Llegar a Oamaru</h2>
<p>A media tarde he llegado a Oamaru. He dejado la mochila en el hostal: literas de madera con cortinas llenas de nombres de lugares de Nueva Zelanda y un salón con un ventanal, un sillón rojo y un telescopio apuntando al puerto. Me ha parecido una buena señal.</p>
{pareja(("2018-03-22-hostal-literas", "Literas de madera oscura con cortinas estampadas con nombres de lugares", "Mi cama esta noche"), ("2018-03-22-hostal-salon", "Salón con sofá gris, sillón rojo y un telescopio junto al ventanal con vistas al puerto", "Un telescopio mirando al mar"))}
<p>Y luego, a caminar. El pueblo baja hasta una bahía con barcos de pesca y veleros fondeados, un parque de césped junto al agua y una colina verde cerrando el puerto.</p>
{foto("2018-03-22-puerto-parque", "Parque de césped junto a la bahía de Oamaru con barcos fondeados y una colina al fondo", "La bahía de Oamaru", ancha=True)}

<h2>El mar revuelto</h2>
<p>Al otro lado del espigón el mar estaba bravo. Olas rompiendo contra las rocas, arena oscura y la orilla cubierta de algas rojas. Me he apoyado en una barandilla y me he quedado mirando un buen rato. Hasta las gaviotas parecían estar haciendo lo mismo, en fila, quietas, mirando al agua.</p>
{foto("2018-03-22-costa-olas", "Olas rompiendo en una playa de arena oscura con algas rojas y rocas, bajo un cielo de tormenta", "Mar del sur", ancha=True)}
{pareja(("2018-03-22-barandilla", "Apoyado en una barandilla de madera mirando las olas en la playa", "Mirando el mar", "20% 50%"), ("2018-03-22-gaviotas", "Cinco gaviotas en fila sobre una barandilla de madera frente al mar revuelto", "Compañeras de barandilla"))}

<h2>Paz</h2>
<p>Y entonces ha pasado algo que no sé muy bien cómo contar. Me he sentado en una roca, frente a las olas, y he sentido paz. Una tranquilidad que no recordaba. Ni prisa, ni turnos, ni cuentas pendientes. Solo el ruido del mar y la sensación de estar exactamente donde tenía que estar.</p>
{foto("2018-03-22-rocas-sentado", "Sentado en una roca mirando el mar revuelto, con algas rojas en la orilla y la costa al fondo", "Aquí, sin más", ancha=True)}
<p>Después he bajado a la bahía, donde el agua estaba en calma y los barcos ni se movían. El contraste entre un lado y otro del espigón me ha parecido una metáfora de estos meses.</p>
{foto("2018-03-22-bahia-barcos", "Barcos fondeados en el agua tranquila de la bahía con la espuma de una ola pequeña en la orilla", "El otro lado: calma", ancha=True)}
{pareja(("2018-03-22-bahia-espalda", "De espaldas con chaqueta mirando los barcos de la bahía", "Mirando los barcos", "25% 50%"), ("2018-03-22-bahia-jersey", "De espaldas con un jersey blanco mirando la bahía y la colina", "Sin querer irme", "25% 50%"))}

<h2>Piedra blanca y máquinas de vapor</h2>
<p>Oamaru es famoso por sus edificios victorianos de piedra blanca, una caliza de la zona que le da a todo un tono claro y elegante. En el barrio antiguo, almacenes con letreros de otra época y vías oxidadas. Y de repente, el Steampunk HQ: una locomotora retorcida llena de tubos, engranajes y chatarra, como sacada de una novela de ciencia ficción del siglo XIX.</p>
{pareja(("2018-03-22-whitestone", "Posando junto a unas ruedas de tren oxidadas delante de un almacén de piedra con el rótulo Whitestone City", "Whitestone City", "30% 50%"), ("2018-03-22-steampunk", "Locomotora steampunk de chatarra y tubos delante de un edificio victoriano de piedra con el rótulo Steampunk HQ", "Steampunk HQ"))}
<p>Ya con la luz de la tarde, he subido hasta una iglesia de piedra con una aguja altísima y me he sentado en un banco curvo, también de piedra, rodeado de flores.</p>
{pareja(("2018-03-22-iglesia-banco", "Sentado en un banco curvo de piedra con una iglesia de aguja alta detrás", "Bajo la aguja", "50% 55%"), ("2018-03-22-iglesia-perfil", "Sentado de perfil junto al remate tallado de un banco de piedra, con la iglesia y flores", "Un rato más", "40% 50%"))}
<p>Escribo esto en el salón del hostal, al lado del telescopio. Llevo casi cinco meses en este país y hoy, por primera vez, he sentido algo distinto. No es solo que me guste. Es que empiezo a quererlo.</p>
<p class="remate">Hoy, en un pueblo de piedra blanca, he empezado a enamorarme de Nueva Zelanda.</p>
"""



def cuerpo_capitulo_18():
    return f"""
<p>El plan era otro. Después de Oamaru tenía pensado seguir la costa sin prisa. Pero ha salido una plaza en la Kepler Track, uno de los grandes treks de Nueva Zelanda, y esas plazas no se dejan escapar. Así que he cambiado el rumbo y he conducido directo hacia Fiordland.</p>

{trayecto(["Oamaru", "Te Anau", "Lago", "Bosque", "Refugio"], 4, estoy=True)}

<h2>La víspera en Te Anau</h2>
<p>Ayer dormí en Te Anau, el pueblo junto al lago desde donde sale la ruta. Tarde de compras a contrarreloj: comida para cuatro días y una mochila de trekking de verdad. Me ha costado bastante cara, lo admito. Pero algo me dice que me va a acompañar mucho tiempo.</p>

<h2>Primeros pasos</h2>
<p>Esta mañana, con la mochila cargada y la gorra puesta, me he hecho la foto de rigor junto al cartel de salida. Cuatro días y tres noches por delante, durmiendo en refugios de montaña. Nunca había hecho nada parecido.</p>
{foto("2018-03-24-kepler-cartel-inicio", "Con mochila y gorra junto al cartel de la Kepler Track, con el lago detrás", "Kilómetro cero", ancha=True, pos="50% 55%")}
<p>El camino empieza tranquilo, bordeando el lago Te Anau entre bosque, hasta una playa de arena dorada con el agua quieta y montañas con las cumbres entre nubes. Me he sentado un rato. No había nadie más.</p>
{foto("2018-03-24-kepler-playa-lago", "Playa de arena dorada a orillas de un lago en calma con montañas cubiertas de bosque y nubes", "La primera playa del camino", ancha=True)}
{pareja(("2018-03-24-kepler-playa-sentado", "Sentado en la arena de la playa mirando el lago y las montañas", "Un rato de calma", "35% 50%"), ("2018-03-24-kepler-descanso-mochila", "Sentado en el sendero apoyado en la mochila con el saco rojo, con montañas detrás", "Descanso con vistas", "45% 50%"))}

<h2>Por encima del bosque</h2>
<p>Después llega la subida. Larga, constante, en zigzag entre árboles cubiertos de musgo. Las piernas se quejan, la mochila pesa más con cada paso. Y de repente el bosque se acaba y aparece todo: hierba dorada, el cielo enorme y, allá abajo, el lago Te Anau con el pueblo pequeñito en la orilla y una cordillera nevada en el horizonte.</p>
{foto("2018-03-24-kepler-mirador-te-anau", "De espaldas con mochila sobre la hierba dorada mirando el lago Te Anau, el pueblo y las montañas nevadas", "Todo lo que he subido", ancha=True)}
<p>Hasta los postes naranjas que marcan el camino parecen pensar lo mismo que yo.</p>
{foto("2018-03-24-kepler-poste-nz", "Poste naranja de señalización con un corazón blanco y las letras NZ, con montañas y lago desenfocados", "Yo también", ancha=True, pos="70% 50%")}

<h2>Los fiordos</h2>
<p>Desde arriba se entiende el nombre de esta región. El lago se mete entre montañas como un brazo de mar, con laderas de bosque cayendo directas al agua y nubes que pasan rozando las cumbres. Es inmenso. Es silencioso. Es de esos sitios que te hacen sentir muy pequeño y muy afortunado a la vez.</p>
{foto("2018-03-24-kepler-fiordo-sur", "Brazo del lago entre montañas cubiertas de bosque, con cordilleras nevadas al fondo", "Fiordland", ancha=True)}
{foto("2018-03-24-kepler-montanas-lago", "Montañas con laderas de bosque cayendo a un lago oscuro y una cumbre nevada a la izquierda", "Montañas que caen al agua", ancha=True)}

<h2>Primera noche en la montaña</h2>
<p>Al final de la tarde ha aparecido el refugio, solo en mitad de la ladera, con una terraza de madera mirando a las montañas. Dentro, literas, una cocina compartida y gente de medio mundo contando su día. Fuera, la luz atravesando las nubes sobre las cumbres nevadas.</p>
{foto("2018-03-24-kepler-refugio", "Refugio de montaña en una ladera de hierba dorada frente a montañas nevadas y un lago", "Mi casa esta noche", ancha=True)}
<p>Hace una semana estaba fregando platos en Auckland. Hoy duermo en un refugio en mitad de Fiordland, con las piernas rotas y una sonrisa que no se me quita.</p>
<p class="remate">Los mejores planes son los que no estaban en el plan.</p>
"""



def cuerpo_capitulo_19():
    return f"""
<p>Me he despertado en el refugio con el cuerpo dolorido y una ventana llena de montañas. El café ha sabido a gloria. Mochila a la espalda otra vez: hoy toca la etapa más alta de la ruta y, después, una bajada larga hasta el siguiente refugio.</p>

{trayecto(["Refugio 1", "Cresta", "Valle", "Bosque", "Refugio 2"], 4, estoy=True)}

<h2>Por encima de las nubes</h2>
<p>La mañana ha sido de las que no se olvidan. El camino va por la cresta, entre hierba dorada que se mueve con el viento, y a los dos lados las montañas caen hacia valles llenos de nubes. A veces las tienes por debajo. A veces te pasan por encima. Y a ratos te envuelven y no ves nada más que blanco.</p>
{foto("2018-03-25-kepler-cresta-punos", "Con los puños en alto y una gran sonrisa en lo alto de la cresta, con montañas y nubes detrás", "En lo más alto", ancha=True, pos="50% 55%")}
<p>No he podido evitarlo: puños arriba, sonrisa de oreja a oreja. Un año antes no me habría imaginado aquí ni en sueños.</p>
{pareja(("2018-03-25-kepler-valle-dorado", "Valle de laderas doradas que baja hacia una montaña de bosque con la cima entre nubes", "El camino sigue por ahí"), ("2018-03-25-kepler-valle-nubes", "Valle en V entre montañas con nubes bajas sobre el bosque", "Nubes por debajo"))}

<h2>Bajando al bosque</h2>
<p>Y entonces empieza la bajada. Muchos zigzags, rodillas que protestan y, poco a poco, el paisaje cambia por completo. La hierba dorada se queda arriba y entras en un bosque que parece sacado de un cuento: troncos cubiertos de musgo, helechos por todas partes, ramas que cuelgan como barbas verdes.</p>
{foto("2018-03-25-kepler-bosque-musgo", "Con mochila y saco rojo en un sendero entre árboles cubiertos de musgo y helechos", "Entrando en otro mundo", ancha=True, pos="55% 50%")}
<p>Hay arroyos que bajan saltando entre piedras y árboles caídos, tan cubiertos de musgo que parecen de terciopelo. Me he agachado a tocarlos. Están blandos, húmedos, vivos.</p>
{pareja(("2018-03-25-kepler-troncos-agachado", "Agachado junto a troncos caídos cubiertos de musgo junto a un arroyo", "Terciopelo verde", "35% 50%"), ("2018-03-25-kepler-troncos-arroyo", "Troncos caídos con musgo cruzando un arroyo de agua clara entre piedras", "Puentes de musgo"))}

<h2>Agua transparente</h2>
<p>El camino acompaña al río durante un buen rato. El agua es tan clara que se ven todas las piedras del fondo, de colores. He parado más veces de las necesarias, solo para mirar.</p>
{foto("2018-03-25-kepler-rio-espalda", "De espaldas con mochila mirando un río de piedras entre árboles con musgo", "Siguiendo al río", ancha=True, pos="40% 50%")}
{foto("2018-03-25-kepler-rio-rama", "Río de agua transparente con el fondo de piedras visible bajo una rama cubierta de musgo", "Se ven todas las piedras", ancha=True)}
{pareja(("2018-03-25-kepler-rio-agachado", "Agachado sobre un tronco con musgo mirando el río entre helechos", "Mirando el agua", "35% 50%"), ("2018-03-25-kepler-rio-tronco", "Sentado en un tronco caído a la orilla del río", "Un descanso más", "55% 50%"))}

<h2>Árboles de siglos</h2>
<p>Por el camino hay árboles caídos que los guardas han cortado para dejar paso. En uno de ellos me he sentado a descansar. Y en otro me he quedado mirando los anillos: cientos, uno pegado al otro. Este árbol ya estaba aquí mucho antes de que existiera el pueblo de Te Anau.</p>
{pareja(("2018-03-25-kepler-tronco-sentado", "Sentado sobre un tronco cortado con musgo en un sendero del bosque", "Un asiento con historia", "60% 50%"), ("2018-03-25-kepler-anillos", "Sección de un tronco cortado con los anillos rojizos a la vista", "Cientos de años en un corte"))}

<h2>La cascada</h2>
<p>Y casi al final, el premio: una cascada blanca cayendo con fuerza entre rocas a una poza verde. El ruido del agua, la bruma, el frío. Me he subido a una roca con musgo y he vuelto a levantar los puños, como esta mañana en la cresta. Mismo gesto, mismo día, dos mundos distintos.</p>
{foto("2018-03-25-kepler-cascada", "Con los puños en alto sobre rocas con musgo delante de una cascada que cae a un río", "El premio del día", ancha=True, pos="55% 50%")}
<p>El segundo refugio estaba muy cerca. Esta noche, otra vez cocina compartida, literas y las piernas pidiendo descanso. Mañana, más.</p>
<p class="remate">Por la mañana caminé entre nubes. Por la tarde, entre musgo. No sé qué me ha gustado más.</p>
"""



def cuerpo_capitulo_20():
    return f"""
<p>Tercer día. Las piernas ya no protestan tanto, o yo he dejado de escucharlas. Hoy el camino no sube: va casi llano, dentro del bosque, rumbo al último refugio de la ruta, a la orilla de un lago.</p>

{trayecto(["Refugio 2", "Bosque", "Setas", "Lago", "Refugio 3"], 4, estoy=True)}

<h2>Un suelo de musgo</h2>
<p>Si ayer el bosque me pareció de cuento, hoy ha sido directamente otro planeta. El suelo entero está cubierto de musgo, montículos verdes y blandos que tapan raíces, piedras y troncos caídos. No se oye nada. Solo pájaros y mis pasos.</p>
{foto("2018-03-26-kepler-bosque-alfombra", "Suelo del bosque cubierto de musgo verde intenso con troncos caídos y árboles altos", "Una alfombra verde", ancha=True)}
{pareja(("2018-03-26-kepler-bosque-espalda", "De espaldas con mochila apoyado en un tronco con musgo en mitad del bosque", "Abriéndome paso", "70% 50%"), ("2018-03-26-kepler-copas", "Las copas de los árboles vistas desde abajo, con ramas entrelazadas y el cielo blanco", "Mirando hacia arriba"))}
{foto("2018-03-26-kepler-bosque-frente", "Caminando con gorra y mochila entre troncos cubiertos de musgo", "Dentro del bosque", ancha=True, pos="50% 45%")}

<h2>Setas de cuento</h2>
<p>Y entonces han empezado a aparecer. Setas por todas partes, de colores que no parecen reales: naranjas brillantes, doradas, rojas por dentro y amarillas por fuera, como las de los dibujos animados. Me he pasado más tiempo agachado haciéndoles fotos que caminando.</p>
{pareja(("2018-03-26-kepler-seta-naranja", "Seta naranja brillante saliendo de la tierra con granos de arena encima", "Naranja"), ("2018-03-26-kepler-seta-roja", "Seta abierta con el centro rojo y el borde amarillo entre hojas", "Roja y amarilla"))}
{pareja(("2018-03-26-kepler-seta-dorada", "Seta grande de sombrero dorado con pie blanco sobre hojarasca", "Dorada"), ("2018-03-26-kepler-seta-palida", "Seta de sombrero pálido sobre la arena con otra volcada al fondo", "Pálida"))}
<p>Por bonitas que sean, de las que se miran y no se tocan. Las fotos son el único recuerdo que me llevo de ellas.</p>

<h2>La orilla del lago</h2>
<p>A media tarde el bosque se abre y aparece el lago Manapouri: una playa de arena clara, troncos blanqueados por el agua y montañas oscuras al otro lado, con el cielo cargado de tormenta. He dejado la mochila en el refugio, me he cambiado de ropa y he vuelto a la playa sin ninguna intención de moverme.</p>
{foto("2018-03-26-kepler-playa-nubes", "Playa de arena con troncos a la orilla del lago y montañas cubiertas de nubes de tormenta", "El lago, al llegar", ancha=True)}
{pareja(("2018-03-26-kepler-tronco-lago", "Sentado en un tronco de la playa mirando el lago y las montañas", "Sin prisa", "40% 50%"), ("2018-03-26-kepler-roca-perfil", "Sentado de perfil en una roca junto al lago", "Mirando el agua", "45% 50%"))}
{pareja(("2018-03-26-kepler-raiz-playa", "Raíz blanqueada sobre la arena de la playa con el lago y el bosque detrás", "Troncos que trae el agua"), ("2018-03-26-kepler-playa-setas", "Playa con troncos y setas de colores creciendo en la arena", "Setas hasta en la arena"))}

<h2>Luz entre las nubes</h2>
<p>Y entonces, como si alguien lo hubiera preparado, las nubes se han abierto y han caído unos rayos de sol sobre las montañas. El agua se ha puesto a brillar. Me he sentado en un tronco, de espaldas al mundo, y me he quedado mirando hasta que se ha ido la luz.</p>
{foto("2018-03-26-kepler-rayos-espalda", "De espaldas en un tronco a la orilla del lago con rayos de sol atravesando las nubes sobre las montañas", "El momento del día", ancha=True)}
{foto("2018-03-26-kepler-playa-ramas", "La playa y el lago vistos entre ramas de árboles, con montañas al fondo", "Entre las ramas", ancha=True)}
{pareja(("2018-03-26-kepler-montanas-sol", "Montañas iluminadas por el sol al otro lado del lago, con nubes y cielo azul", "La última luz"), ("2018-03-26-kepler-tronco-perfil", "Sentado en un tronco con el lago y las montañas con nubes detrás", "Hasta que se fue el sol", "60% 50%"))}
<p>Última noche en un refugio. Mañana, el tramo final. Me da pena que se acabe.</p>
<p class="remate">Tres días caminando para llegar a una playa en la que no había nada que hacer. Y no he querido estar en ningún otro sitio.</p>
"""



def cuerpo_capitulo_21():
    return f"""
<p>Ayer terminé la Kepler Track. Último tramo, últimos pasos, y otra vez en Te Anau, donde empezó todo hace cuatro días. Dormí allí con las piernas destrozadas y la cabeza todavía en el lago.</p>
<p>Hoy tocaba volver a la carretera. Rumbo al sur, hacia la costa, sin más plan que llegar a Riverton antes de que anocheciera.</p>

{trayecto(["Te Anau", "Te Waewae Bay", "Monkey Island", "Riverton"], 3, estoy=True)}

<h2>Carretera y viento</h2>
<p>Pantalón corto, camisa de cuadros y gafas de sol. Las montañas de Fiordland se iban quedando atrás y el paisaje se abría en praderas doradas, vallas de alambre y un viento que doblaba la hierba. He parado en mitad de la nada solo por el gusto de estar ahí.</p>
{foto("2018-03-28-carretera", "De pie en una carretera vacía con praderas doradas, un bosque de pinos y montañas detrás", "En mitad de la nada", ancha=True, pos="45% 55%")}

<h2>Te Waewae Bay</h2>
<p>Y de repente, el mar. Un mirador sobre Te Waewae Bay, con un poste amarillo lleno de pegatinas de viajeros y flechas hacia Invercargill, Tuatapere y Stewart Island, a 52 kilómetros. El mar del sur, verde y blanco de espuma, rompiendo sin parar en una playa de piedras oscuras.</p>
{pareja(("2018-03-28-mccrackens-letrero", "Poste amarillo con flechas a Invercargill, Stewart Island y Tuatapere frente al mar revuelto", "McCrackens Rest"), ("2018-03-28-waewae-costa", "Playa larga de piedras oscuras con olas blancas y un cerro verde al fondo", "La bahía, entera"))}
<p>Más al sur que esto ya casi no queda nada. La siguiente parada, la Antártida.</p>

<h2>Monkey Island</h2>
<p>Un poco más adelante, una playa enorme de arena gris y, a pocos metros de la orilla, Monkey Island: un islote pequeño cubierto de vegetación, rodeado de rocas, al que se puede llegar andando cuando baja la marea. El cielo estaba gris y la arena mojada lo reflejaba todo.</p>
{foto("2018-03-28-monkey-island-yo", "En la playa de arena mojada con Monkey Island y sus rocas detrás bajo un cielo gris", "Monkey Island, a un paso", ancha=True, pos="35% 50%")}
{pareja(("2018-03-28-monkey-island", "El islote cubierto de vegetación reflejado en la arena mojada", "Reflejos"), ("2018-03-28-gaviotas", "Decenas de gaviotas descansando sobre la arena con acantilados al fondo", "Las dueñas de la playa"))}

<h2>Otra bahía</h2>
<p>Antes de llegar a Riverton, otra bahía de agua turquesa, con una escollera de rocas anaranjadas y colinas verdes con casas desperdigadas. Me he sentado en las rocas a no hacer nada. Se me da cada vez mejor.</p>
{pareja(("2018-03-28-bahia-rocas", "Bahía de agua turquesa con una escollera de rocas anaranjadas y colinas verdes", "Agua turquesa"), ("2018-03-28-bahia-sentado", "Sentado en las rocas de la escollera con jersey blanco y gafas de sol, con la bahía detrás", "Practicando no hacer nada", "30% 50%"))}

<h2>Riverton</h2>
<p>Riverton es un pueblo de pescadores tranquilo, con la desembocadura de un río, barcas amarradas a muelles de madera viejos y un puente largo cruzando el agua. Un barco rojo con la bandera de Nueva Zelanda, cuerdas, boyas, gaviotas. Poco más. Y no hace falta más.</p>
{foto("2018-03-28-riverton-barco", "Barco de pesca rojo y blanco con la bandera de Nueva Zelanda amarrado a un muelle de madera, con un puente detrás", "Pueblo de pescadores", ancha=True)}
{pareja(("2018-03-28-riverton-muelle-yo", "De pie en el muelle de madera apoyado en un poste junto al barco rojo", "En el muelle", "50% 50%"), ("2018-03-28-riverton-pantalan", "Pantalán de madera con musgo hacia la bahía, con barcos y casas al fondo", "El pantalán"))}
<p>Al final de un pantalán cubierto de musgo me he sentado con los pies colgando. Barcos al fondo, casas de colores en la colina y patos nadando entre los postes.</p>
{foto("2018-03-28-riverton-pantalan-yo", "Sentado al final del pantalán mirando la bahía de Riverton con barcos y casas en la colina", "Al final del pantalán", ancha=True)}

<h2>Una cena de las buenas</h2>
<p>Y para cerrar el día, una cena de verdad en un restaurante del pueblo: pollo con verduras salteadas, judías verdes, zanahoria, un hilo de reducción de balsámico. Después de cuatro días de comida de refugio, me ha parecido un banquete.</p>
{foto("2018-03-28-cena", "Plato de pollo con judías verdes, zanahoria, patata asada y brotes morados con un hilo de balsámico", "El premio después de la Kepler")}
<p class="remate">Cuatro días de montaña y uno de costa. Esta isla no deja de cambiar de cara.</p>
"""



def cuerpo_capitulo_22():
    return f"""
<p>Hoy el día ha empezado con sol y cielo azul, después de unos días grises. Pantalón corto rojo, camisa de cuadros y carretera hacia el punto más al sur al que se puede llegar en coche en esta isla.</p>

{trayecto(["Riverton", "Invercargill", "Bluff", "Waipapa Point", "Curio Bay"], 4, estoy=True)}

<h2>Una torre en Invercargill</h2>
<p>Primera parada, Invercargill, la ciudad más al sur de Nueva Zelanda. No me he quedado mucho, pero sí lo suficiente para encontrarme con una torre de ladrillo rojo enorme, con una cúpula plateada arriba, en mitad de un parque. Es un depósito de agua. Aquí hasta los depósitos de agua parecen palacios.</p>
{foto("2018-03-29-invercargill-torre", "De espaldas mirando hacia arriba una torre de ladrillo rojo con cúpula plateada bajo un cielo azul intenso", "Mirando hacia arriba", vertical=True)}

<h2>Bluff: el final de la carretera</h2>
<p>Un poco más al sur, Bluff. Aquí se acaba la carretera. Un faro pequeño, blanco con la linterna roja, sobre unas rocas donde rompe el mar. Y el famoso poste amarillo con flechas hacia medio mundo.</p>
{foto("2018-03-29-bluff-faro", "Con camisa de cuadros y gafas de sol delante de un faro blanco octogonal con la linterna roja sobre las rocas", "El faro de Bluff", ancha=True, pos="35% 50%")}
<p>Me he puesto a leer las flechas una a una: el ecuador, a 5.133 kilómetros. Tokio, a 9.567. Wellington, a 784. Y Cape Reinga, a 1.401.</p>
<p>Cape Reinga. Hace cuatro meses estaba allí, en la otra punta del país, delante de otro poste amarillo igual que este, con Anais. El primer viaje de verdad que hice aquí. Y hoy estoy en el otro extremo. De punta a punta.</p>
{pareja(("2018-03-29-bluff-letrero", "Poste amarillo de Bluff con flechas al ecuador, Tokio, Cape Reinga, Wellington y Dog Island", "De aquí a todas partes"), ("2018-03-29-bluff-letrero-yo", "Junto al poste amarillo de Bluff con la costa verde y el mar detrás", "Del norte al sur", "45% 50%"))}

<h2>Waipapa Point</h2>
<p>Siguiendo la costa hacia el este, Waipapa Point: rocas oscuras, mar azul y un faro blanco de madera con la puerta roja, solo en lo alto, entre matas de hierba que el viento no deja en paz.</p>
{foto("2018-03-29-waipapa-rocas", "Rocas oscuras y pulidas en una cala de cantos negros con el mar azul rompiendo", "La costa de Waipapa", ancha=True)}
{pareja(("2018-03-29-waipapa-faro", "El faro blanco de Waipapa Point con la puerta roja al final de unas escaleras entre hierbas", "Subiendo al faro"), ("2018-03-29-waipapa-faro-yo", "De pie delante del faro blanco con la puerta y la base rojas", "Faro y yo", "50% 60%"))}
<p>Por esta zona hay árboles que el viento ha doblado tanto que crecen casi tumbados, retorcidos, con el tronco formando una cueva. Me he metido debajo de uno. Si el viento es capaz de hacer esto con un árbol, mejor no imaginar lo que sopla aquí en invierno.</p>
{foto("2018-03-29-arbol-viento", "Agachado bajo un árbol retorcido y doblado por el viento que forma una especie de cueva", "Esculpido por el viento", ancha=True, pos="60% 50%")}

<h2>Pingüinos en Curio Bay</h2>
<p>Y al caer la tarde, Curio Bay. Me he sentado en las rocas a esperar, en silencio. Y aparecieron: pingüinos saliendo del mar, uno a uno, subiendo despacio por las rocas hacia sus nidos. Pingüinos. En libertad. A unos metros de mí. No tengo fotos que les hagan justicia, así que los guardo aquí, en la memoria.</p>

<h2>Una cama con ruedas</h2>
<p>Entre faro y faro, pingüinos y carretera, se me ha hecho tardísimo. Tenía un hostal reservado, ya ni sé dónde, pero no llegaba. Así que en Curio Bay he alquilado una plaza en una especie de camping, he echado los asientos para atrás y he montado la cama dentro del coche.</p>
<p>Es mi primera noche durmiendo así. No será la última. No es la mejor forma de dormir, eso está claro: frío, poco espacio, las piernas que no se estiran. Pero forma parte de la aventura. Y lo llevo muy bien, de verdad.</p>
<p>Porque, ahora mismo, no hay nada en el mundo que me haga más feliz que este viaje.</p>
<p class="remate">Hoy he dormido en un coche. Y nunca he estado tan a gusto en ningún sitio.</p>
"""



def cuerpo_capitulo_23():
    return f"""
<p>Me he despertado en el coche, con la espalda pidiendo explicaciones y el sol entrando por el parabrisas. Un café, estirar las piernas y en marcha. Hoy toca cruzar los Catlins, la costa salvaje entre Curio Bay y Dunedin, sin prisa y parando donde me dé la gana.</p>

{trayecto(["Curio Bay", "Florence Hill", "Papatowai", "Kaka Point", "Nugget Point", "Waihola"], 5, estoy=True)}

<h2>Una media luna perfecta</h2>
<p>La primera parada ha sido un mirador en Florence Hill. Abajo, una bahía enorme en forma de media luna, arena dorada, olas entrando en filas perfectas y un bosque oscuro pegado a la playa. Ni un edificio. Solo dos puntitos caminando por la orilla.</p>
{foto("2018-03-30-florence-bahia", "Bahía en forma de media luna con arena dorada, olas blancas y bosque oscuro, vista desde lo alto", "Desde Florence Hill", ancha=True)}
{foto("2018-03-30-florence-yo", "De perfil con jersey de rayas mirando la bahía en forma de media luna desde el mirador", "Mirando la media luna", ancha=True, pos="30% 50%")}

<h2>La caravana de los inventos</h2>
<p>Un poco más adelante, junto a la carretera, un maniquí con gorra y espumillón sostiene un cartel que pone <em>Curios</em>. Imposible no parar. Detrás hay una caravana verde que se llama The Lost Gypsy, con un letrero de entrada gratuita, y alrededor un jardín lleno de cosas que no deberían existir: bicicletas convertidas en molinos, ruedas con cristales de colores, un futbolín cuyos jugadores son cabezas de peluches.</p>
{pareja(("2018-03-30-gypsy-curios", "Maniquí con gorra y espumillón sosteniendo un cartel que pone Curios", "Imposible no parar"), ("2018-03-30-gypsy-futbolin", "Futbolín de madera con cabezas de peluches como jugadores", "El futbolín más raro del mundo"))}
{pareja(("2018-03-30-gypsy-caravana", "Caravana verde con el letrero The Lost Gypsy, entrada gratuita, entre plantas", "The Lost Gypsy"), ("2018-03-30-gypsy-entrada", "Entrada de madera de la caravana con cráneos de vaca en la barandilla y escaparates llenos de objetos", "Pasen y vean"))}
{pareja(("2018-03-30-gypsy-rueda", "Rueda llena de cristales de colores y una bicicleta con madera seca junto a un muro verde", "Arte con lo que sobra"), ("2018-03-30-gypsy-esculturas", "Escultura de bicicletas, ruedas y chatarra con un cartel de 30 oxidado", "Bicicletas que ya no ruedan"))}
<p>Alguien ha dedicado años a convertir chatarra en algo que te hace sonreír. Me ha parecido una de las cosas más bonitas de la ruta.</p>

<h2>Un vecino en la playa</h2>
<p>En Kaka Point he bajado a una playa de arena con algas, y ahí estaba: un león marino enorme, tumbado al sol, levantando la cabeza de vez en cuando como si posara. Al rato se ha levantado y ha empezado a andar por la arena, tranquilo, como el dueño de la playa. Me he quedado a una distancia prudente. Él no tenía ninguna prisa. Yo tampoco.</p>
{foto("2018-03-30-kaka-leon-faro", "León marino tumbado en la playa con la cabeza levantada y el cabo de Nugget Point con su faro al fondo", "Con el faro al fondo", ancha=True)}
{foto("2018-03-30-kaka-leon", "León marino caminando por la arena junto a la orilla", "Paseo de la tarde", ancha=True)}

<h2>Nugget Point</h2>
<p>Y luego, Nugget Point. Un sendero estrecho sube por la cresta de un cabo hasta un faro blanco, y desde arriba se ven los famosos <em>nuggets</em>: islotes de roca que salen del mar como pepitas, rodeados de un agua entre azul y turquesa. Debajo, el bosque de algas se mueve con las olas.</p>
{foto("2018-03-30-nugget-faro", "El sendero que sube al faro blanco de Nugget Point con islotes de roca en el mar", "El camino al faro", ancha=True)}
{pareja(("2018-03-30-nugget-faro-yo", "Caminando por el sendero con jersey de rayas y gafas de sol, con el faro detrás", "Subiendo", "30% 50%"), ("2018-03-30-nugget-rocas-arriba", "Dos grandes rocas en el mar turquesa vistas desde lo alto del acantilado", "Desde arriba"))}
{foto("2018-03-30-nugget-islotes", "Islotes de roca en el mar azul vistos desde el faro, con la punta verde del cabo", "Las pepitas de Nugget Point", ancha=True)}
{pareja(("2018-03-30-nugget-costa", "Acantilado verde cayendo al mar plateado con la costa y colinas al fondo", "La costa hacia el norte"), ("2018-03-30-nugget-horizonte", "Mar inmenso brillando al sol con una franja de tierra en el horizonte", "Solo mar"))}

<h2>Un lago para terminar</h2>
<p>Ya de camino a Dunedin, una última parada en el lago Waihola. Césped verde, gaviotas paseando por la orilla, unos niños remando en una barca hinchable y colinas suaves al otro lado. Me he sentado junto al agua a ver caer la tarde.</p>
{foto("2018-03-30-waihola-yo", "De espaldas con camiseta de rayas sentado a la orilla del lago con colinas y árboles", "Última parada del día", ancha=True, pos="60% 50%")}
{pareja(("2018-03-30-waihola-gaviotas", "Gaviotas sobre el césped a la orilla del lago con patos en el agua", "Las gaviotas del lago"), ("2018-03-30-waihola-barca", "Barca hinchable con dos personas remando en el lago y colinas verdes detrás", "Tarde de remo"))}
<p class="remate">Un día entero sin un plan claro, y todo lo que me ha pasado ha sido bueno.</p>
"""



def cuerpo_capitulo_24():
    return f"""
<p>Hoy, por fin, un día sin carretera larga. Dunedin entera para mí, y por la tarde, la costa. Pero antes de nada, un desayuno de los de verdad.</p>

{trayecto(["Desayuno", "Estación", "Baldwin Street", "Tunnel Beach", "Península"], 4, estoy=True)}

<h2>Empezar bien el día</h2>
<p>Una cafetería con mesas de madera, botellas de agua de cristal y libros viejos apilados como decoración. Huevos fritos, beicon, pan tostado y un café con leche con su dibujito en la espuma. Después de varias noches en el coche, esto ha sido un lujo.</p>
{foto("2018-03-31-desayuno", "Plato con dos huevos fritos, beicon y pan tostado junto a un café con leche en una mesa de madera", "Desayuno de campeones")}

<h2>Una estación que parece un palacio</h2>
<p>Dunedin la fundaron colonos escoceses, y su nombre viene de Edimburgo en gaélico. Se nota en todo: piedra oscura, torres, tejados de pizarra. Y la estación de tren es el mejor ejemplo. Por fuera parece un palacio, con piedra negra y blanca, cúpulas verdes y torres. Por dentro, andenes de hierro y cristal con un reloj enorme colgando.</p>
{foto("2018-03-31-estacion-yo", "De pie en el césped delante de la estación de tren de Dunedin, de piedra oscura y blanca con torres y tejados rojos", "La estación de Dunedin", ancha=True, pos="30% 60%")}
{pareja(("2018-03-31-anden", "Andén con estructura de hierro y cristal, un reloj grande y el cartel de Dunedin", "Andén 1"), ("2018-03-31-catedral-yo", "Sentado con los brazos cruzados con la fachada gótica de la catedral detrás y flores naranjas", "Junto a la catedral", "35% 50%"))}

<h2>La calle más empinada</h2>
<p>En Dunedin está Baldwin Street, que presume de ser la calle más empinada del mundo. Subirla andando es un ejercicio de humildad. Y sentarse en mitad de ella, como he hecho yo, da la sensación de que te vas a ir rodando cuesta abajo en cualquier momento.</p>
{foto("2018-03-31-baldwin", "Sentado en mitad de una calle muy empinada con casas y palmeras a los lados y el cielo azul intenso", "Baldwin Street, sin trampas", ancha=True, pos="40% 50%")}
{foto("2018-03-31-banco-mural", "Sentado en un banco de madera pintado delante de un mural en blanco y negro de casas en una ladera", "Un descanso después de la cuesta", ancha=True, pos="65% 50%")}

<h2>Tunnel Beach</h2>
<p>Por la tarde he cogido el coche hacia la costa, a las afueras. Tunnel Beach es un sitio de esos que no parecen reales: acantilados de arenisca de color crema, cortados en vertical sobre un mar turquesa que hoy estaba revuelto por el viento, y un cabo que se mete en el agua con un arco enorme por debajo.</p>
{foto("2018-03-31-tunnel-cabo", "El cabo de arenisca de Tunnel Beach visto desde arriba, con gente paseando y un hueco en la roca sobre el mar revuelto", "El cabo de Tunnel Beach", ancha=True)}
{pareja(("2018-03-31-tunnel-costa", "Acantilados de arenisca con olas blancas en un mar turquesa y colinas verdes", "Arenisca y turquesa"), ("2018-03-31-tunnel-acantilado", "Pared de acantilado de arenisca sobre el mar turquesa con un islote", "Paredes cortadas a cuchillo"))}
<p>El viento soplaba tan fuerte que me he puesto al borde, con los brazos abiertos, a dejarme empujar. Esa sensación de estar en el fin del mundo, con el mar rugiendo abajo, no se me va a olvidar.</p>
{foto("2018-03-31-tunnel-brazos", "Con los brazos abiertos y la cabeza hacia atrás al borde del acantilado, con el mar turquesa detrás", "Contra el viento", ancha=True, pos="45% 40%")}
{pareja(("2018-03-31-tunnel-roca-gente", "Un grupo de personas en lo alto de una roca de arenisca sobre el mar azul oscuro", "Gente en lo alto"), ("2018-03-31-tunnel-arenisca", "Acantilado de arenisca con capas de colores sobre el mar revuelto", "Capas de roca"))}
{foto("2018-03-31-tunnel-arco", "El cabo de arenisca con un gran arco sobre el mar turquesa, visto desde la ladera", "El arco", ancha=True)}

<h2>Focas al sol</h2>
<p>Para terminar, la península de Otago, al otro lado del puerto. Calas de agua turquesa, colinas doradas y, junto a la orilla, un grupo de focas tumbadas en la hierba al sol, completamente indiferentes a los que pasábamos por allí.</p>
{pareja(("2018-03-31-peninsula-focas", "Varias focas tumbadas al sol sobre la hierba junto a una orilla de piedras y el mar turquesa", "Siesta de focas"), ("2018-03-31-peninsula-cala", "Cala de arena con agua turquesa y colinas doradas y verdes", "La península"))}
<p class="remate">Una ciudad escocesa en las antípodas, una calle imposible y el viento más fuerte que he sentido. Dunedin no se parece a nada.</p>
"""



def cuerpo_capitulo_25():
    return f"""
<p>Ayer, después de un día entero en Dunedin, conduje hasta Queenstown. Tenía reservadas dos noches en un hostel, pero a partir de hoy. Llegaba un día antes, y pensé que no sería problema encontrar algo para esa primera noche.</p>
<p>Me equivoqué.</p>

{trayecto(["Dunedin", "Queenstown", "El camping", "El lago", "El mirador"], 4, estoy=True)}

<h2>Completo</h2>
<p>Queenstown estaba llena. Hostales, hoteles, moteles: completo, completo, completo. Fui de uno a otro con el móvil en la mano y la noche cayendo encima. Al final encontré el único hueco libre de toda la ciudad: una parcela para caravanas, con toma de electricidad, en un camping del centro.</p>
<p>Era cara, mucho más de lo que vale dormir en un coche. Pero era eso o nada. La pagué, aparqué en mi parcela de caravana sin caravana, eché el asiento hacia atrás y dormí allí, rodeado de autocaravanas enormes. Una parcela con enchufe para un coche que no tenía nada que enchufar.</p>
<p>A estas alturas del viaje ya me lo tomo con humor. Forma parte de esto.</p>

<h2>El lago Wakatipu</h2>
<p>Y esta mañana, como compensación, Queenstown me ha enseñado su mejor cara. El pueblo se asoma a un lago enorme de agua turquesa, con una playa de piedrecitas, sauces junto a la orilla y montañas que suben casi en vertical detrás de las casas. Barcos, muelles de madera y mucha gente paseando.</p>
{foto("2018-04-01-queenstown-bahia", "La orilla del lago con agua turquesa, el pueblo de Queenstown con muelles y barcos y montañas cubiertas de bosque", "Queenstown desde la orilla", ancha=True)}
<p>Me he apoyado en un árbol junto al agua y me he quedado ahí un rato largo. Las noches en el coche se olvidan rápido con vistas así.</p>
{foto("2018-04-01-queenstown-arbol-lago", "Apoyado en el tronco de un árbol a la orilla del lago, con el agua turquesa y el pueblo detrás", "Un rato de calma", ancha=True, pos="65% 50%")}

<h2>Un vapor de otra época</h2>
<p>De repente, por el lago apareció un barco de vapor antiguo, blanco, con la chimenea roja echando humo. Avanzaba despacio, con las montañas al fondo, como si el tiempo se hubiera parado cien años atrás.</p>
{foto("2018-04-01-queenstown-vapor", "Un barco de vapor antiguo con chimenea roja navegando por el lago con montañas al fondo", "El vapor del lago", ancha=True)}

<h2>Desde arriba</h2>
<p>Y para terminar, la vista desde lo alto. Desde allí se entiende todo: el lago con forma de rayo, una península verde metida en el agua, el pueblo pegado a la orilla y, enfrente, la cordillera de los Remarkables, una pared de picos dentados que parece dibujada.</p>
{foto("2018-04-01-queenstown-mirador", "Vista desde lo alto del lago con una península verde, el pueblo en la orilla y una cordillera de picos dentados detrás", "Queenstown, a vista de pájaro", ancha=True)}
<p>Esta noche, por fin, cama de verdad en el hostel. Nunca una litera me había hecho tanta ilusión.</p>
<p class="remate">Anoche pagué por un enchufe que no necesitaba. Hoy me han regalado todo esto.</p>
"""



def video_diario(src, poster, pie, vertical=False):
    clase = "video-diario vertical" if vertical else "video-diario"
    return (f'<figure class="{clase} aparece"><video controls preload="none" playsinline poster="{poster}">'
            f'<source src="{src}" type="video/mp4">Tu navegador no puede reproducir este vídeo.</video>'
            f'<figcaption>{pie}</figcaption></figure>')


def cuerpo_capitulo_26():
    return f"""
<p>Hay cosas que, si las piensas mucho, no las haces. Así que no lo he pensado demasiado. Queenstown es la capital mundial de la aventura, y aquí cerca, a unos minutos en coche, está el puente donde empezó todo esto del puenting.</p>

{trayecto(["Queenstown", "Kawarau Bridge", "El salto", "El río"], 3, estoy=True)}

<h2>El puente</h2>
<p>El Kawarau Bridge es un puente colgante antiguo, de hierro y piedra, sobre un cañón con el río de un turquesa imposible. Aquí se hizo el primer salto de puenting comercial del mundo, a finales de los ochenta. Desde entonces, miles de personas se han tirado por la misma barandilla.</p>
{foto("2018-04-02-bungy-puente", "El puente colgante de hierro sobre el cañón, con la plataforma de salto y gente asomada", "El Kawarau Bridge", ancha=True)}
<p>En el borde de la plataforma, un cartel pequeño lo deja claro: 43 metros. Y ahí, encima, mis zapatillas. Con los tobillos atados.</p>
{foto("2018-04-02-bungy-cartel-43m", "Pies con zapatillas y los tobillos atados al borde de la plataforma, junto al cartel Kawarau Bridge Bungy 43M", "43 metros. Mis pies, en el borde", ancha=True, pos="50% 50%")}

<h2>Tres, dos, uno</h2>
<p>Te sientan, te atan, te revisan dos veces. Luego te levantan y te acercan al borde dando pasitos cortos, porque con los pies atados no se puede andar de otra forma. Abajo, el río. Delante, el vacío. Detrás, el chico del equipo contando.</p>
{foto("2018-04-02-bungy-plataforma", "En el borde de la plataforma con los brazos abiertos, atado, con el río turquesa abajo", "El momento antes", ancha=True, pos="55% 50%")}
<p>Brazos abiertos. Tres, dos, uno. Y te dejas caer.</p>

<h2>Tres segundos</h2>
<p>No hay forma de explicarlo bien. El estómago se queda arriba, el río viene hacia ti a toda velocidad y, durante unos segundos, no existe nada más. Ni el pasado, ni lo que viene después. Solo el aire y el agua acercándose.</p>
{pareja(("2018-04-02-bungy-caida", "Cayendo cabeza abajo atado a la cuerda sobre el río turquesa", "Cayendo", "50% 45%"), ("2018-04-02-bungy-rio", "Colgando de la cuerda justo sobre la superficie del río", "Rozando el río", "45% 55%"))}
<p>Y luego, el tirón de la cuerda, el rebote, otra vez arriba, otra vez abajo. Hasta que te quedas colgando, cabeza abajo, balanceándote sobre el río y riéndote sin saber muy bien de qué.</p>
{foto("2018-04-02-bungy-balsa", "Tumbado en una balsa amarilla en el río tras el salto, con dos personas del equipo", "Rescatado por la balsa", ancha=True)}
<p>Una balsa amarilla te recoge abajo. Te tumban, te desatan y te devuelven a tierra firme con una sonrisa que no se va en todo el día.</p>

<h2>El vídeo</h2>
<p>Aquí está, entero. Por si alguien no se lo cree.</p>
{video_diario("/assets/video/2018-04-02-kawarau-bungy.mp4", "/assets/video/2018-04-02-bungy-poster.jpg", "El salto, de principio a fin")}
<p class="remate">Hace un año no me habría imaginado aquí. Hoy me he tirado de un puente.</p>
"""



def cuerpo_capitulo_27():
    return f"""
<p>Hoy tocaba Wanaka, un pueblo tranquilo a la orilla de otro lago enorme. Y junto a él, una montaña que todo el mundo sube por la misma razón: la vista que hay arriba. El Roys Peak.</p>

{trayecto(["Aparcamiento", "Praderas", "Mirador", "Cumbre"], 3, estoy=True)}

<h2>Zigzag entre ovejas</h2>
<p>El camino empieza junto a la carretera y sube sin descanso por la ladera, en zigzag, cruzando praderas donde pastan las ovejas, completamente indiferentes a los que pasamos resoplando. No hay árboles, no hay sombra. Solo cuesta arriba, sol y, cada vez que te giras, un poco más de lago.</p>
{foto("2018-04-03-roys-subida-yo", "De espaldas con gorra mirando el lago y las praderas desde la ladera, con la carretera y el aparcamiento abajo", "Mirando lo que ya he subido", ancha=True, pos="55% 50%")}
<p>Al principio se ve el pueblo de Wanaka, pequeño, al otro lado del agua. Luego las colinas verdes se quedan abajo, el lago se abre entero y empiezan a aparecer brazos de agua, islas y montañas por todas partes.</p>
{pareja(("2018-04-03-roys-subida-pueblo", "El lago Wanaka con el pueblo en la otra orilla y praderas verdes en primer plano", "Wanaka, al otro lado"), ("2018-04-03-roys-subida-lago", "El lago azul entre montañas con colinas verdes y ovejas en primer plano", "Cada vez más lago"))}
{foto("2018-04-03-roys-subida-brillo", "El lago brillando al sol entre montañas, con colinas verdes y arbustos abajo", "El sol sobre el agua", ancha=True)}
{pareja(("2018-04-03-roys-subida-colina", "Una colina verde que se mete en el lago con una montaña oscura detrás", "Colinas y lago"), ("2018-04-03-roys-subida-arbustos", "El lago con islas y montañas, visto entre arbustos secos", "Ya muy arriba"))}

<h2>El mirador</h2>
<p>Después de horas de subida, el camino llega a un collado desde donde se ve la foto que todo el mundo viene a buscar: una cresta afilada que baja hacia el lago, el agua turquesa llena de penínsulas e islas y, al fondo, montañas y más montañas hasta perderse. Ahora entiendo por qué todo el mundo sube.</p>
{foto("2018-04-03-roys-cumbre-cresta", "La cresta afilada del Roys Peak bajando hacia el lago Wanaka con islas y penínsulas", "La vista que todos vienen a buscar", ancha=True)}
{pareja(("2018-04-03-roys-cumbre-sentado", "Sentado de perfil en el borde del camino con el lago, las penínsulas y montañas nevadas detrás", "Sin palabras", "70% 50%"), ("2018-04-03-roys-cumbre-yo", "Agachado con gafas de sol y camiseta de New Zealand con el lago y la cresta detrás", "Camiseta adecuada", "65% 50%"))}

<h2>La cumbre</h2>
<p>Desde el mirador queda todavía un último tramo por un sendero estrecho hasta la cumbre, donde hay una antena plantada contra un cielo de un azul que no había visto nunca. Desde arriba, por un lado, la bahía y los valles con ríos trenzados bajando de los Alpes del Sur, con picos nevados al fondo. Por el otro, el pueblo de Wanaka y llanuras hasta el horizonte.</p>
{pareja(("2018-04-03-roys-sendero-antena", "Sendero estrecho por la cresta hasta la cumbre con una antena en lo alto bajo un cielo azul intenso", "El último tramo"), ("2018-04-03-roys-antena-sol", "La antena de la cumbre vista desde abajo con el sol brillando y la estela de un avión", "Aquí arriba"))}
{foto("2018-04-03-roys-cumbre-bahia", "Una bahía del lago con una península, ríos trenzados y montañas nevadas al fondo", "Hacia los Alpes del Sur", ancha=True)}
{foto("2018-04-03-roys-cumbre-panoramica", "Panorámica del lago con penínsulas, ríos y montañas, con el agua brillando al sol", "Todo esto", ancha=True)}
{foto("2018-04-03-roys-cumbre-pueblo", "El pueblo de Wanaka a la orilla del lago visto desde la cumbre, con llanuras y montañas al fondo", "Wanaka, desde arriba", ancha=True)}
<p>La bajada ha sido larga y las rodillas no me lo van a perdonar en unos días. Pero da igual. Hay vistas que se ganan con las piernas, y por eso se quedan para siempre.</p>
<p class="remate">Subí despacio, bajé cansado y me llevo la mejor vista de todo el viaje.</p>
"""



def cuerpo_capitulo_28():
    return f"""
<p>Hoy tocaba cruzar las montañas. Dejar atrás Wanaka y sus lagos y pasar al otro lado de los Alpes del Sur, a la costa oeste, donde todo es más verde, más húmedo y más salvaje. Y, en mitad de esa selva, un glaciar.</p>

{trayecto(["Wanaka", "Lago Hawea", "Franz Josef", "El valle", "Termas"], 4, estoy=True)}

<h2>Lago Hawea</h2>
<p>La primera parada ha sido junto al lago Hawea, con el sol de frente sobre las montañas y el agua brillando como si fuera de plata. Un último lago antes de meterme entre montañas.</p>
{foto("2018-04-04-fj-lago-hawea", "El lago Hawea brillando con el sol de frente sobre una montaña oscura y nubes", "Lago Hawea, de camino", ancha=True)}

<h2>El valle del glaciar</h2>
<p>Al otro lado de las montañas, el paisaje cambia de golpe. Bosque denso, helechos y lluvia en el aire. Y desde el pueblo de Franz Josef sale un camino por el fondo de un valle enorme, un pedregal gris entre paredes de roca negra por las que caen decenas de cascadas finas, como hilos de agua.</p>
{foto("2018-04-04-fj-glaciar-valle", "El valle de piedras entre paredes de roca con el glaciar al fondo bajo un cielo nublado", "Camino del glaciar", ancha=True)}
<p>Y al fondo, él. El glaciar Franz Josef, una lengua de hielo azul y blanco que baja de las montañas, llena de grietas, metida entre las rocas. De su base sale un río de agua gris, cargada de roca molida, que baja con fuerza por el valle.</p>
{foto("2018-04-04-fj-glaciar-amplio", "El glaciar azul y blanco con grietas al fondo del valle y el río saliendo de su base", "El glaciar Franz Josef", ancha=True)}
<p>No se puede llegar hasta el hielo: unas cuerdas marcan hasta dónde es seguro acercarse. Pero incluso desde ahí impresiona. Lo más curioso es que el valle entero por el que acababa de caminar estaba antes cubierto por este glaciar. Ha ido retrocediendo con los años, y las piedras que pisas son lo que ha dejado atrás.</p>
{pareja(("2018-04-04-fj-glaciar-yo", "Sonriendo con chaqueta negra delante del glaciar en el valle de piedras", "Hasta aquí se puede", "45% 40%"), ("2018-04-04-fj-glaciar-cuerda", "Agarrando la cuerda que marca el límite con el glaciar detrás", "El límite, con cuerda", "45% 40%"))}
{foto("2018-04-04-fj-glaciar-mirando", "De perfil mirando el glaciar y el río gris que baja por el valle", "Mirando el hielo", ancha=True)}

<h2>Ríos grises y piedras con musgo</h2>
<p>De vuelta, el camino sigue el río por el lecho del valle: agua lechosa, gris, corriendo entre piedras redondas, montañas cubiertas de bosque y nubes enganchadas a las cumbres. Y piedras cubiertas de musgo verde y líquenes naranjas, como si alguien las hubiera pintado.</p>
{foto("2018-04-04-fj-rio", "Río glaciar de agua gris corriendo por un lecho de piedras junto a una ladera de roca y bosque", "El río del glaciar", ancha=True)}
{foto("2018-04-04-fj-piedras-musgo", "Piedras cubiertas de musgo verde y líquenes naranjas en el lecho seco del valle", "Piedras pintadas", ancha=True)}
{pareja(("2018-04-04-fj-roca-sentado", "Sentado en una roca con musgo junto al río con montañas y niebla detrás", "Un descanso junto al río", "55% 50%"), ("2018-04-04-fj-rio-espalda", "De espaldas sentado a la orilla del río mirando el valle entre montañas", "Mirando el valle", "35% 50%"))}
<p>Por el camino, cascadas cayendo directamente de la roca, con el agua golpeando las piedras y una bruma fina que te moja la cara.</p>
{foto("2018-04-04-fj-cascada", "Una cascada cayendo por una pared de roca gris con vegetación a los lados", "Una de tantas cascadas", ancha=True)}

<h2>Agua caliente</h2>
<p>Y para terminar el día, el mejor plan posible después de tantos días de caminatas: unas piscinas de agua caliente en mitad del bosque, rodeadas de helechos gigantes, con toldos blancos por encima. Me he metido hasta el cuello y no he querido salir.</p>
{foto("2018-04-04-fj-termas", "Selfie dentro de una piscina de agua caliente con helechos gigantes y árboles detrás", "Recompensa merecida", pos="50% 40%")}
<p class="remate">Por la mañana, hielo. Por la tarde, agua caliente. Este país no deja de sorprenderme.</p>
"""



def cuerpo_capitulo_29():
    return f"""
<p>Después de glaciares, montañas y caminatas, hoy el cuerpo pedía un día más tranquilo. Carretera hacia el norte por la costa oeste, sin prisa, hasta Greymouth. Y a las afueras, un sitio que no esperaba: las ruinas de una antigua mina de carbón.</p>

{trayecto(["Franz Josef", "Brunner", "Greymouth"], 2, estoy=True)}

<h2>Lo que queda de la mina</h2>
<p>Brunner fue una de las primeras minas de carbón importantes de Nueva Zelanda. Hoy es un paseo entre ruinas: filas de hornos de ladrillo donde se convertía el carbón en coque, protegidos bajo una cubierta enorme, y muros de piedra con arcos que el bosque va reclamando poco a poco.</p>
{foto("2018-04-05-greymouth-hornos", "Filas de hornos de ladrillo en ruinas bajo una cubierta de madera y metal, con el bosque detrás", "Los hornos de coque", ancha=True)}
{foto("2018-04-05-greymouth-muro-piedra", "Apoyado en una barandilla de madera delante de un muro de piedra con arcos bajo un tejadillo", "Piedra con historia", ancha=True, pos="40% 50%")}
<p>Aquí, a finales del siglo XIX, ocurrió una explosión en la mina que costó la vida a decenas de mineros. Paseando entre estos muros, con el silencio del bosque alrededor, cuesta imaginar el ruido, el humo y el trabajo que hubo aquí.</p>

<h2>Raíles oxidados</h2>
<p>Las vías por donde salía el carbón siguen ahí, oxidadas, llegando hasta una pequeña caseta de madera con el nombre de Brunner. A los lados, ruedas dentadas, ejes y piezas de maquinaria abandonadas en la hierba, como esculturas de óxido.</p>
{pareja(("2018-04-05-greymouth-vias-espalda", "De espaldas caminando por las vías oxidadas hacia la caseta de madera de Brunner", "Por las vías", "50% 55%"), ("2018-04-05-greymouth-vias-yo", "Caminando por las vías oxidadas con la caseta de Brunner y la ladera de bosque detrás", "Paseo con historia", "60% 45%"))}
{foto("2018-04-05-greymouth-maquinaria", "Maquinaria oxidada, ruedas dentadas y ejes sobre la hierba, con cables de acero y muros de ladrillo al fondo", "Óxido sobre la hierba", ancha=True)}
<p>Y un vagón de carbón antiguo, restaurado, de madera y hierro negro, parado sobre los raíles. Imposible no sentarse en él. Con la camiseta del puenting, por cierto: todavía me dura la emoción.</p>
{foto("2018-04-05-greymouth-vagon", "Sentado en el borde de un vagón antiguo de carbón sobre raíles, con el bosque verde detrás", "Mi vagón", ancha=True, pos="40% 50%")}

<h2>Un hostal con el mundo dentro</h2>
<p>Por la noche, en Greymouth, un hostal con uno de los salones más curiosos que he visto: banderas de países africanos colgadas del techo, máscaras, cuadros, una estantería llena de libros, una estufa de leña y un mapamundi enorme cubriendo una pared entera. Me he quedado un rato mirándolo, buscando España, buscando Nueva Zelanda. Qué lejos están una de otra en ese mapa. Y qué cerca me parecen ya.</p>
{foto("2018-04-05-greymouth-hostal-salon", "Salón de un hostal con banderas en el techo, sofás, una estantería de libros, cuadros y un gran mapamundi en la pared", "El salón del hostal", ancha=True)}
<p class="remate">Un día sin grandes vistas. Pero con historias en cada piedra.</p>
"""



def cuerpo_capitulo_30():
    return f"""
<p>Hoy ha sido día de carretera. Dejar atrás la costa oeste y subir hacia el norte de la isla Sur, hasta Marahau. Muchas horas al volante, pocas paradas y la música puesta. Pero de las paradas que he hecho, ninguna ha sobrado.</p>

{trayecto(["Greymouth", "El río", "Praderas", "Marahau"], 3, estoy=True)}

<h2>Un río entre montañas</h2>
<p>Durante un buen rato la carretera va pegada a un río ancho y tranquilo, metido en un valle con las laderas cubiertas de bosque denso hasta arriba. El sol de la mañana hacía brillar el agua como si estuviera llena de espejos. He parado en un trozo de hierba junto a la orilla y me he quedado ahí, agachado, mirando el río pasar.</p>
{foto("2018-04-06-marahau-rio", "Río ancho brillando al sol en un valle entre montañas cubiertas de bosque, con la carretera a la derecha", "El río, acompañándome", ancha=True)}
{foto("2018-04-06-marahau-rio-yo", "Agachado con gafas de sol en la hierba junto al río, con montañas de bosque detrás", "Una parada sin prisa", ancha=True, pos="55% 50%")}

<h2>Praderas y cielo azul</h2>
<p>Luego el valle se abre y aparecen las praderas: vallas de madera, ovejas pastando, filas de árboles junto a la carretera y montañas azules al fondo. Ni una nube. Una carretera recta, vacía, de esas que parecen hechas para viajar sin pensar en nada.</p>
{foto("2018-04-06-marahau-carretera", "Carretera recta entre praderas con ovejas, vallas y árboles, con montañas al fondo y cielo azul", "Carretera hacia el norte", ancha=True)}

<h2>Arena dorada</h2>
<p>Y al final del día, el mar otra vez. Pero un mar distinto al de la costa oeste: tranquilo, azul, sin olas. Una playa de arena dorada, islotes cubiertos de árboles, veleros fondeados y alguna lancha cruzando despacio la bahía. Después de tantos días de lagos, glaciares y montañas, ha sido como llegar a otro país.</p>
{foto("2018-04-06-marahau-playa", "Playa de arena dorada con agua azul en calma, una lancha, veleros fondeados e islotes con árboles", "El mar, otra vez", ancha=True)}
<p class="remate">Hoy apenas he hecho nada. Solo conducir hacia el norte. Y aun así, ha sido un buen día.</p>
"""



def cuerpo_capitulo_31():
    return f"""
<p>Hoy he llegado a Nelson con una idea clara: parar. Llevo semanas encadenando kilómetros, caminatas, glaciares, cumbres y noches en el coche. Y el cuerpo, que es sabio, me ha pedido un respiro. Así que aquí me quedo.</p>

{trayecto(["Marahau", "Nelson", "La playa"], 2, estoy=True)}

<h2>Una noche en Nelson</h2>
<p>Nelson es una ciudad pequeña, soleada y tranquila, de esas en las que se nota que la gente vive sin prisa. Esta noche, cama de verdad. Y mañana, ningún plan.</p>

<h2>Ocho de abril: mañana de playa</h2>
<p>Me he despertado sin alarma por primera vez en mucho tiempo. Desayuno tranquilo y a la playa. Una playa enorme, de arena clara y fina, con la marea baja dejando metros y metros de orilla, gente paseando a lo lejos y, al otro lado de la bahía, una cordillera azul bajo unas nubes gigantes.</p>
{foto("2018-04-07-nelson-playa-nubes", "Playa de arena clara con figuras pequeñas en la orilla, mar verde y montañas azules bajo grandes nubes blancas", "Nubes enormes sobre la bahía", ancha=True)}
<p>He caminado, me he tumbado en la arena y he vuelto a caminar. Nada más. Casas blancas asomando entre los árboles de la colina, el ruido del agua y el sol de otoño, que aquí todavía calienta.</p>
{foto("2018-04-07-nelson-playa-casas", "Playa larga de arena fina con gente paseando por la orilla y casas blancas en una colina verde", "Sin prisa", ancha=True)}
<p>A veces viajar también es esto: no ver nada nuevo, no subir a ningún sitio, no hacer ninguna foto increíble. Solo descansar para poder seguir disfrutando de lo que queda.</p>
<p class="remate">Una mañana sin hacer nada. Y lo necesitaba muchísimo.</p>
"""



def cuerpo_capitulo_32():
    return f"""
<p>Después de la mañana de playa en Nelson, por la tarde he cogido el coche hacia el este, hasta Blenheim. Aquí empieza Marlborough, la región del vino de Nueva Zelanda. Hoy no había montañas que subir: había copas que probar.</p>

{trayecto(["Nelson", "Blenheim", "Bodegas", "Viñedos"], 3, estoy=True)}

<h2>Tierra de viñas</h2>
<p>Alrededor de Blenheim todo son viñedos. Filas y filas de viñas perfectamente alineadas, con sus postes de madera y sus alambres, entre carreteras tranquilas con setos altísimos, árboles que empiezan a ponerse rojos y montañas suaves al fondo. Aquí el otoño se nota en los colores.</p>
{foto("2018-04-08-blenheim-camino", "Carretera tranquila entre setos verdes y árboles de hojas rojas, con viñedos y montañas al fondo", "Carreteras entre viñedos", ancha=True)}

<h2>Una bodega cubierta de otoño</h2>
<p>He parado en varias bodegas. Una de ellas, Wither Hills, tiene la entrada cubierta por una enredadera que en esta época se vuelve roja, naranja y verde a la vez, con barricas de madera en la puerta y una escalera que sube hacia la sala de catas.</p>
{foto("2018-04-08-blenheim-wither-hills", "Junto a una barrica con una copa de vino rosado delante del cartel de Wither Hills rodeado de hojas rojas y verdes", "Una copa en Wither Hills", ancha=True, pos="55% 50%")}
<p>Catas pequeñas, una copa detrás de otra, intentando entender las diferencias entre unos vinos y otros. No soy ningún experto, pero he disfrutado como si lo fuera. Al otro lado del mundo, rodeado de viñas, casi me he sentido en casa.</p>

<h2>Paseo entre las viñas</h2>
<p>Después, un paseo entre las filas de viñas, con el césped recién cortado, carteles en cada poste con el nombre de la variedad y racimos que se han quedado atrás en la vendimia, ya arrugados, sobre la madera de los postes.</p>
{pareja(("2018-04-08-blenheim-vinedo-yo", "Caminando con jersey de rayas junto a una fila de viñas con carteles en los postes", "Paseo entre viñas", "30% 50%"), ("2018-04-08-blenheim-uvas", "Racimo de uvas tintas algo arrugadas sobre un poste de madera del viñedo", "Lo que dejó la vendimia"))}
<p class="remate">Semanas subiendo montañas y hoy he descubierto que el vino también es una buena forma de conocer un país.</p>
"""



def cuerpo_capitulo_33():
    return f"""
<p>Hoy se acaba mi recorrido por la isla Sur. He vuelto a Christchurch a devolver el coche de alquiler que me ha acompañado desde el primer día. Despedirme de él me ha dado hasta pena: ha sido casa, dormitorio y compañero de viaje.</p>
<p>Pero tenía un truco preparado. Aquí existe algo que se llama <em>transfer car</em>: empresas que necesitan mover sus vehículos de una ciudad a otra y te los dejan gratis si los llevas tú. Así que he salido de Christchurch al volante de una monovolumen enorme, sin pagar nada, rumbo a Picton, el puerto desde donde salen los ferris hacia la isla Norte.</p>

{trayecto(["Christchurch", "Picton", "La espera", "El ferry", "Wellington"], 4)}

<h2>El plan</h2>
<p>El plan era sencillo: dejar la monovolumen en Picton, dormir allí y coger el ferry a Wellington al día siguiente. Cruzar el estrecho de Cook y volver a la isla Norte, donde empezó todo.</p>
<p>El plan no ha salido.</p>

<h2>El temporal</h2>
<p>Esa noche llegó un temporal. Viento, lluvia y un mar tan revuelto que suspendieron los ferris. Al día siguiente, igual. Y al otro, también. Picton se llenó de viajeros como yo, con la mochila hecha y la mirada fija en el móvil, esperando un aviso que no llegaba.</p>
<p>Fueron días raros. Un pueblo pequeño, sin mucho que hacer, y la incertidumbre de no saber cuándo podría salir de allí. Pero también tuvieron su encanto: conversaciones con gente que estaba en la misma situación, cafés largos y la sensación de que, a veces, viajar también es aprender a esperar.</p>

{posdata("13 de abril", f"""
<p>Por fin. Hoy han retomado los ferris y he podido cruzar.</p>
<p>La salida de Picton ha sido preciosa. El ferry va despacio por los Marlborough Sounds, brazos de mar en calma entre colinas cubiertas de bosque, con el agua de un azul turquesa y el sol de la mañana brillando en la superficie. Pequeñas barcas cruzando, otro ferry a lo lejos y yo en cubierta, con la gorra puesta, sin querer perderme nada.</p>
{foto("2018-04-13-ferry-cubierta-yo", "En la cubierta del ferry apoyado en la barandilla junto a un salvavidas naranja, con colinas verdes y el mar azul detrás", "Por fin, en el ferry", ancha=True, pos="40% 50%")}
{pareja(("2018-04-13-ferry-sounds-barca", "Una barca blanca cruzando un brazo de mar azul en calma entre colinas de bosque", "Los Marlborough Sounds"), ("2018-04-13-ferry-sol-cubierta", "El sol brillando sobre el mar desde la cubierta del ferry, con colinas en sombra", "Sol de mañana"))}
{pareja(("2018-04-13-ferry-ladera-ferry", "Ladera de bosque sobre el agua azul con otro ferry asomando a la izquierda", "Otro ferry, a lo lejos"), ("2018-04-13-ferry-ladera-turquesa", "Colinas cubiertas de bosque sobre un agua turquesa en calma", "Agua turquesa"))}
<p>Y luego salimos a mar abierto. El estrecho de Cook todavía no se había calmado del todo y el barco empezó a moverse. Mucho. Arriba, abajo, de lado. Lo que empezó como un paseo precioso acabó conmigo sentado, sin mirar a ningún sitio y deseando ver tierra.</p>
<p>Al final apareció: Wellington, la capital, con sus edificios pegados al agua y las casas subiendo por las colinas. Nunca me había alegrado tanto de ver una ciudad.</p>
{foto("2018-04-13-ferry-wellington-lejos", "Wellington vista desde el mar, con edificios junto al puerto y casas en las colinas", "Tierra a la vista", ancha=True)}
{foto("2018-04-13-ferry-wellington-cerca", "El frente marítimo de Wellington con edificios y colinas bajo un cielo con nubes altas", "Wellington, de cerca", ancha=True)}
<p>De vuelta en la isla Norte. Mareado, pero de vuelta.</p>
""")}
<p class="remate">Cuatro días esperando al mar. Y cuando por fin me dejó cruzar, me lo hizo pagar.</p>
"""



def cuerpo_capitulo_34():
    return f"""
<p>Esta mañana bajé del ferry con el estómago todavía dando vueltas. Pero tenía la tarde libre en Wellington y una cuenta pendiente con este país: en casi cinco meses aquí, nunca había visto un kiwi. El pájaro que da nombre a los neozelandeses, el símbolo de todo. Y ni rastro.</p>
<p>Así que, en cuanto el suelo dejó de moverse, me fui al zoo.</p>

{trayecto(["El ferry", "El zoo", "El kiwi"], 2, estoy=True)}

<h2>El kiwi, al fin</h2>
<p>Los kiwis son nocturnos, tímidos y muy difíciles de ver en libertad. En el zoo viven en una sala en penumbra que imita la noche, para que estén activos mientras los visitantes los buscan con los ojos entrecerrados. Me he quedado quieto un buen rato, esperando a que la vista se acostumbrara a la oscuridad.</p>
<p>Y de repente se ha movido algo junto a la pared: una bola de plumas marrones, del tamaño de una gallina, con un pico larguísimo y fino rebuscando entre la tierra. Sin alas a la vista, sin cola, caminando con prisa y torpeza a la vez. Un kiwi.</p>
{foto("2018-04-13-zoo-kiwi", "Un kiwi marrón con su pico largo rebuscando en la tierra en una sala en penumbra", "Mi primer kiwi, en la penumbra", ancha=True, pos="45% 40%")}
<p>La foto ha salido oscura y algo movida, porque no se puede usar flash. Me da igual. Es el kiwi, y lo he visto con mis propios ojos.</p>

<h2>Más pájaros de aquí</h2>
<p>También he visto un kea, el loro de montaña de Nueva Zelanda, verde oliva y con el pico curvo, bebiendo entre las rocas. Dicen que es listísimo y muy curioso, capaz de desmontar el limpiaparabrisas de un coche por puro entretenimiento.</p>
{foto("2018-04-13-zoo-kea", "Un kea de plumas verdes bebiendo agua entre rocas grises y troncos", "Un kea, el loro de las montañas", ancha=True, pos="45% 60%")}

<h2>Medio mundo en una tarde</h2>
<p>El resto de la tarde ha sido un paseo por medio planeta. Nutrias pequeñas jugando y revolcándose junto al agua, un panda rojo paseando como si fuera el dueño del lugar y un mono ardilla con la cara pintada de negro y blanco.</p>
{foto("2018-04-13-zoo-nutrias", "Cinco nutrias pequeñas jugando y descansando junto a un tronco y un estanque", "Nutrias en plena fiesta", ancha=True)}
{pareja(("2018-04-13-zoo-panda-rojo", "Un panda rojo caminando sobre la hierba", "El panda rojo"), ("2018-04-13-zoo-mono-ardilla", "Un mono ardilla amarillo y negro agarrado a un tronco con musgo", "Mono ardilla"))}
<p>Un oso malayo, negro con una mancha naranja en el pecho, encaramado a las ramas. Jirafas que se acercaban a curiosear. Y un león tumbado sobre una roca, mirándome a través del cristal con toda la calma del mundo.</p>
{pareja(("2018-04-13-zoo-oso-malayo", "Un oso malayo negro con la mancha naranja del pecho subido a unas ramas", "Oso malayo, de escalada"), ("2018-04-13-zoo-jirafas", "Dos jirafas, una al fondo mirando a cámara y otra en primer plano", "Jirafas curiosas"))}
{foto("2018-04-13-zoo-leon", "Un león macho tumbado sobre una roca, visto a través de un cristal", "Me miró. Lo prometo.", ancha=True)}
{pareja(("2018-04-13-zoo-caracal", "Un caracal de orejas negras puntiagudas caminando por la hierba", "Caracal"), ("2018-04-13-zoo-suricata", "Una suricata de pie vigilando desde lo alto de una roca", "La suricata de guardia"))}
{pareja(("2018-04-13-zoo-nyalas", "Varios antílopes nyala de rayas blancas junto a una valla de ramas", "Nyalas"), ("2018-04-13-zoo-kunekune", "Cerdos de manchas negras hozando en el barro delante de un granero rojo", "Los cerdos de la granja"))}
<p>Y un rincón de Australia, aquí al lado: un dingo, un emú picoteando entre las plantas y un ualabí suelto en mitad del camino, como si se hubiera escapado.</p>
{pareja(("2018-04-13-zoo-dingo", "Un dingo de pelo anaranjado de perfil detrás de un cristal", "Dingo"), ("2018-04-13-zoo-emu", "Un emú de plumas grises picoteando junto a unas rocas", "Emú"))}
{pareja(("2018-04-13-zoo-ualabi", "Un ualabí sentado en mitad de un camino asfaltado junto a una valla blanca", "Un ualabí, a su aire"), ("2018-04-13-zoo-aguti", "Un agutí de pelo dorado entre la hierba", "Agutí"))}
<p class="remate">Cinco meses buscándolo por bosques y montañas. Y al final lo he encontrado en la ciudad.</p>
"""



def cuerpo_capitulo_35():
    return f"""
<p>Hoy, ya con los pies en tierra firme y el estómago en su sitio, Wellington entera para mí. La capital de Nueva Zelanda es pequeña, ventosa y se recorre andando: una bahía enorme, el centro pegado al agua y casas de colores trepando por las colinas.</p>
{foto("2018-04-14-wellington-bahia", "La bahía de Wellington con casas y edificios en la orilla y colinas verdes, bajo nubes altas", "Wellington desde el agua", ancha=True)}

{trayecto(["Wellington", "Rotorua", "Auckland"], 0, estoy=True)}

<h2>Paseo por el puerto</h2>
<p>He empezado por el frente marítimo: muelles de madera, una grúa antigua sobre un barco viejo, gente corriendo, carritos de bebé y un mercado de productores con puestos de verduras, mermeladas y calabazas bajo carpas negras. Desde lo alto de un mirador, todo el puerto a mis pies.</p>
{foto("2018-04-14-wellington-puerto", "El puerto de Wellington desde lo alto, con muelles, una grúa antigua sobre un barco y edificios junto a una colina", "El puerto, desde arriba", ancha=True)}
{pareja(("2018-04-14-wellington-mirador-yo", "Apoyado en un muro con chaqueta negra y los edificios del puerto detrás", "Con la ciudad a la espalda", "70% 40%"), ("2018-04-14-wellington-mercado", "Puesto de un mercado de productores con verduras, cestas y carteles de precios bajo una carpa negra", "Mercado de sábado"))}
{foto("2018-04-14-wellington-frente-maritimo", "El paseo marítimo con agua en calma, puentes de madera y edificios de oficinas", "El frente marítimo", ancha=True)}

<h2>El Parlamento por dentro</h2>
<p>Luego, el Parlamento. El edificio más famoso es el Beehive, la colmena: redondo, escalonado, con lamas en el tejado, rodeado de banderas. Junto a él, el edificio clásico de piedra gris y la estatua de Richard John Seddon, uno de sus primeros ministros. Se puede entrar con visita guiada y ver por dentro las salas donde se decide el país. Me ha sorprendido lo cerca que te dejan llegar.</p>
{foto("2018-04-14-wellington-beehive", "Apoyado en el pedestal de la estatua de Seddon con el Beehive circular y banderas detrás", "Frente al Beehive", ancha=True, pos="50% 55%")}

<h2>Te Papa y Gallipoli</h2>
<p>Y después, Te Papa, el museo nacional. Gratis, enorme, y con una exposición que se me ha quedado dentro: <em>Gallipoli: The Scale of Our War</em>. Cuenta la campaña de Gallipoli, en la Primera Guerra Mundial, a través de ocho personas reales. Y lo hace con esculturas gigantes, dos veces y media más grandes que una persona, tan detalladas que se ven los poros, el sudor, las moscas, las lágrimas.</p>
{foto("2018-04-14-wellington-gallipoli-cola", "Gente haciendo cola ante la entrada de la exposición Gallipoli: The Scale of Our War", "Cola para entrar", ancha=True)}
<p>Un médico arrodillado junto a un soldado caído, con la chapa de identificación en la mano. Un soldado comiendo de una lata, sucio y agotado. Dos soldados disparando una ametralladora mientras un compañero yace a su lado. Y una enfermera llorando con una carta abierta en la mano.</p>
{pareja(("2018-04-14-wellington-gallipoli-medico", "Escultura gigante de un médico militar arrodillado junto a un soldado caído", "El médico"), ("2018-04-14-wellington-gallipoli-soldado", "Escultura gigante de un soldado sentado comiendo de una lata", "Comer en la trinchera"))}
{foto("2018-04-14-wellington-gallipoli-ametralladora", "Escultura gigante de soldados con una ametralladora y un compañero caído en primer plano", "El horror, a escala gigante", ancha=True)}
{pareja(("2018-04-14-wellington-gallipoli-raciones", "Recreación de una trinchera con cajas de comida, sacos terreros y carteles sobre las raciones", "Dos litros de agua al día"), ("2018-04-14-wellington-gallipoli-enfermera", "Escultura gigante de una enfermera llorando con una carta en la mano", "La carta"))}
<p>Al salir, una amapola de papel para cada visitante, con un cartel que dice <em>Please take one</em>. Me la he llevado. Ha sido de esas visitas de las que sales callado.</p>
{foto("2018-04-14-wellington-gallipoli-amapolas", "Un cuenco con forma de amapola lleno de amapolas de papel y un cartel que dice Please take one", "Una amapola para recordar", vertical=True)}

<h2>La alarma de medianoche</h2>
<p>Y para cerrar el día, un final que no esperaba. Segunda noche en el hostel, todo el mundo dormido, y de repente: la alarma de incendios. Un pitido que no se puede ignorar. Todos fuera, en pijama, en chanclas, medio dormidos, en mitad de la calle a medianoche, esperando a que alguien nos dijera que podíamos volver. No pasó nada. Pero la imagen de decenas de mochileros de medio mundo en la acera, envueltos en mantas, se me va a quedar.</p>

{posdata("15 y 16 de abril", f"""
<p>Al día siguiente me tocaba volver al norte. En Wellington cogí otro coche de <em>transfer car</em>, esa web que tanto me está ayudando: empresas de alquiler que necesitan mover sus coches de una ciudad a otra y te los dejan gratis. Destino, Auckland.</p>
<p>Paré a dormir en Rotorua, la ciudad de los carritos y la góndola de aquel primer fin de semana con los amigos, cuando todo esto acababa de empezar. Y al día siguiente, la última etapa: devolver el coche y llegar a Auckland.</p>
<p>He vuelto al YMCA. Al mismo hostel donde dormí mis primeras noches en este país, hace cinco meses, cuando no conocía a nadie, no tenía casa ni trabajo y todo me daba un poco de miedo.</p>
<p>Ahora es distinto. Toca volver a buscar casa, buscar trabajo y recuperar a los amigos que dejé aquí. Pero ya no llego perdido. Llego con una isla entera recorrida, un puenting, un glaciar, noches en el coche, un kiwi y una mochila llena de historias.</p>
""")}
<p class="remate">Vuelvo al punto de partida. Pero ya no soy el mismo que salió de aquí.</p>
"""



def cuerpo_capitulo_36():
    return f"""
<p>Hace tres semanas que volví a Auckland y ya no duermo en el YMCA. Tengo habitación, tengo trabajo y tengo coche. Dicho así parece que todo va sobre ruedas. No es exactamente así, pero hoy es domingo, vengo de la playa y me apetece contarlo todo.</p>

<h2>Una casa perfecta, un casero raro</h2>
<p>Encontré una habitación en una casa compartida. Vive el dueño y dos chicas más. La casa está genial: limpia, ordenada, con buen ambiente. Los primeros días estaba feliz, de verdad. Después de un mes durmiendo en hostels y en un maletero, tener mi cuarto era un lujo.</p>
<p>Pero el dueño es muy raro. No me deja cocinar mucho porque dice que dejo olores. Así que vivo en una casa preciosa en la que tengo que pensarme dos veces si hacerme la cena. Poco a poco el ambiente ha dejado de gustarme, y empiezo a sentir que no es mi sitio.</p>

<h2>Yard hand en un concesionario</h2>
<p>El trabajo también ha llegado: ayudante en un concesionario Mazda, de <em>yard hand</em>, en el departamento de coches de kilómetro cero. Mover coches, prepararlos, tenerlos listos, estar pendiente de mil cosas a la vez. No está mal, pero tampoco es mi mejor momento.</p>
<p>He metido la pata unas cuantas veces, casi siempre por el inglés. Cuando te dan tanta información de golpe, con matrículas, modelos, nombres y prisas, hay cosas que se pierden por el camino. Algunas meteduras de pata ya me hacen gracia. Otras todavía no.</p>
<p>Vivo en un barrio lejos del concesionario, así que he alquilado un coche para tenerlo aquí: echando cuentas, me sale rentable. Cada día, una hora de trayecto y atasco. Madrugo muchísimo. Pero hay una cosa buena: los fines de semana no trabajo. Y los fines de semana son para hacer planes.</p>

<h2>Domingo en Piha</h2>
{trayecto(["Auckland", "Piha"], 1, estoy=True)}
<p>El plan de hoy: Piha, en la costa oeste, al otro lado de los montes Waitakere. Arena negra, como en Bethells, acantilados, olas que rompen con ganas y fama de playa seria, de las que hay que respetar.</p>
<p>Me he comprado un traje de neopreno en Auckland. Negro, con detalles verde fosforito. Algo me dice que me va a durar años. La tabla la he alquilado allí mismo. Porque esta es la noticia del día: nunca me había subido a una tabla de surf.</p>

<h2>Primero, en la arena</h2>
<p>Antes de tocar el agua, clase en seco. Tumbarse en la tabla, remar en el aire, y de un salto, ponerse de pie. Una vez. Y otra. Y otra. Visto desde fuera debe de ser bastante ridículo, pero ahí estábamos, muy concentrados, en mitad de la arena negra.</p>
{pareja(("2018-05-06-piha-arena-tumbado", "Uno tumbado sobre una tabla en la arena practicando y otro de pie mirando, con las olas detrás", "Clase en seco"), ("2018-05-06-piha-arena-explicacion", "Uno de pie explicando con las manos y otro de rodillas sobre la tabla sonriendo, con dunas detrás", "Atento a la explicación", "70% 50%"))}

<h2>Y luego, al agua</h2>
<p>El agua estaba fría y las olas, desde dentro, son mucho más grandes que desde la orilla. Remar contra la espuma cansa como nada que haya hecho antes. Te tumbas, esperas, ves venir la ola, remas como si te fuera la vida… y la ola te pasa por encima.</p>
{foto("2018-05-06-piha-remando", "Remando tumbado sobre la tabla entre la espuma, con una ola rompiendo detrás", "Remar, remar y remar", ancha=True)}
<p>Hasta que una te coge. Y entonces sientes que la tabla se mueve sola, que te empuja, que vas. Y ahí intentas levantarte.</p>
{pareja(("2018-05-06-piha-primer-intento", "Intentando incorporarse sobre la tabla en la espuma mientras otro surfista mira desde el agua", "Primer intento"), ("2018-05-06-piha-en-cuclillas", "En cuclillas sobre la tabla en la espuma, con otro surfista tapándose la cara al fondo", "Casi…"))}
<p>De pie, lo que se dice de pie, poco. De rodillas y en cuclillas, varias veces. Y cada una de esas veces se me ha escapado un grito.</p>
{foto("2018-05-06-piha-espuma", "En cuclillas sobre la tabla deslizándose por la espuma, solo en el agua", "Mi primera ola. Bueno, mi primera espuma.", ancha=True)}
{pareja(("2018-05-06-piha-en-el-agua", "Dos surfistas con el agua por la cintura charlando junto a una tabla", "Entre ola y ola"), ("2018-05-06-piha-de-rodillas", "De rodillas sobre la tabla en mitad de la espuma", "Otra vez de rodillas"))}

<h2>Salir con la sonrisa puesta</h2>
<p>He salido del agua agotado, con sal hasta en las orejas y una sonrisa que no me quitaba nadie. Después de tres semanas de madrugones, atascos y meteduras de pata, me hacía falta un día así. Un día en el que lo único importante era la siguiente ola.</p>
{foto("2018-05-06-piha-saliendo", "Saliendo del agua sonriendo con una tabla blanca bajo el brazo y las olas rompiendo detrás", "Volviendo a la orilla", ancha=True)}
{foto("2018-05-06-piha-con-la-tabla", "Sonriendo con la tabla bajo el brazo delante de un acantilado y el mar", "Primer día de surf", ancha=True, pos="60% 40%")}
<p class="remate">Mañana vuelvo al atasco. Pero hoy he cogido mi primera ola.</p>
"""



def cuerpo_capitulo_37():
    return f"""
<p>En abril me tiré de un puente en Queenstown. Desde entonces tenía una idea rondándome la cabeza: si he sido capaz de eso, ¿por qué no de un avión? Hoy, sábado, toca comprobarlo.</p>
<p>El sitio: Taupo, en el centro de la isla Norte. Ya estuve aquí en febrero, con la tienda de campaña recién comprada, mirando el lago desde la orilla. Hoy lo voy a ver desde arriba. Desde muy arriba.</p>

{trayecto(["Hangar", "Avioneta", "La puerta", "Caída libre", "Tierra"], 3, estoy=True)}

<h2>Traje rojo y sonrisa nerviosa</h2>
<p>Todo empieza en el hangar de Taupo Tandem Skydiving. Te dan un mono rojo, un arnés lleno de correas y hebillas, un gorro y unas gafas. Te explican cuatro cosas: cómo colocarte en la puerta, cómo arquear el cuerpo, dónde poner las manos. Saltas en tándem, enganchado a un instructor que lo ha hecho miles de veces. Eso tranquiliza. Un poco.</p>
{pareja(("2018-05-26-taupo-traje", "En el hangar con el mono rojo y el arnés puesto, levantando el pulgar", "Listo. O eso creo."), ("2018-05-26-taupo-pista", "Caminando por la pista hacia la avioneta junto al instructor de traje amarillo", "Camino de la avioneta", "40% 50%"))}
{foto("2018-05-26-taupo-avioneta", "Avioneta amarilla y blanca en la pista con la puerta lateral abierta y montañas al fondo", "Nuestro taxi hasta las nubes", ancha=True)}

<h2>Subiendo</h2>
<p>La avioneta sube despacio, dando vueltas. Por la ventanilla, el lago Taupo se va haciendo enorme: un lago del tamaño de un mar, nacido dentro de un volcán, con el pueblo pegado a la orilla y las montañas al fondo. El instructor me enseña el altímetro en la muñeca. La aguja no para de girar.</p>
{foto("2018-05-26-taupo-lago-desde-el-aire", "El lago Taupo y la costa vistos desde la ventanilla de la avioneta, con el ala en primer plano", "El lago, desde la ventanilla", ancha=True)}
<p>Dentro, risas y caras de circunstancias. Selfie con el instructor, pulgar arriba, todo bajo control. Hasta que alguien abre la puerta.</p>
{pareja(("2018-05-26-taupo-selfie-avioneta", "Selfie dentro de la avioneta con el instructor, ambos con casco y sonriendo", "Todo bajo control"), ("2018-05-26-taupo-puerta", "Sentado en el borde de la puerta abierta de la avioneta con el cielo azul fuera", "La puerta. Y el vacío."))}

<h2>La caída</h2>
<p>El aire entra de golpe, frío, con un ruido ensordecedor. Te sientas en el borde, con las piernas fuera, el cuerpo hacia atrás. Y antes de que te dé tiempo a pensar, ya no hay avión.</p>
<p>La caída libre no se parece a nada. No sientes el estómago en la garganta como en el puenting: sientes viento, muchísimo viento, y un paisaje que da vueltas bajo tus pies. Nubes, lago, campos verdes. Abres los brazos y gritas, aunque no te oigas.</p>
{foto("2018-05-26-taupo-caida-libre", "En caída libre en tándem, con los brazos abiertos y las nubes y el lago debajo", "Caída libre", ancha=True)}
{pareja(("2018-05-26-taupo-brazos", "En caída libre con el campo verde inclinado al fondo y el instructor detrás", "Sin suelo"), ("2018-05-26-taupo-saludo", "Saludando a la cámara en caída libre con el cielo azul y montañas detrás", "Hola desde arriba"))}

<p>Aquí está el salto entero, desde el hangar hasta el aterrizaje:</p>
{video_diario("/assets/video/2018-05-26-taupo-skydive.mp4", "/assets/video/2018-05-26-skydive-poster.jpg", "El salto, de principio a fin")}

<h2>Silencio bajo la vela</h2>
<p>Un tirón fuerte, y de repente, silencio. El paracaídas se abre y todo se para. Ya no caes: flotas. Y es ahí cuando de verdad ves dónde estás. El lago entero a un lado, el pueblo de Taupo como una maqueta, los campos dibujados con regla.</p>
{foto("2018-05-26-taupo-paracaidas-lago", "Colgando del paracaídas sobre el lago Taupo, con la costa y el pueblo debajo y el sol detrás", "Flotando sobre el lago", ancha=True)}
<p>El instructor me deja hacer algún giro. Bajamos dando vueltas, poco a poco, acercándonos a una pradera verde junto a la pista.</p>
{foto("2018-05-26-taupo-aproximacion", "Bajando en paracaídas hacia los campos y las casas de Taupo", "Llegando a tierra", ancha=True)}

<h2>Otra vez en el suelo</h2>
<p>Piernas arriba, culo en la hierba, y ya está. Me levanto con las piernas temblando y una sonrisa que no me cabe en la cara. Pulgar arriba para la cámara. No me lo creo.</p>
{foto("2018-05-26-taupo-aterrizaje", "En la pradera tras aterrizar, con el instructor y el pulgar arriba", "En tierra. Y entero.", ancha=True)}
<p>Hace un mes estaba en el YMCA empezando de cero. Entre semana sigo con mis madrugones, mis atascos y mis meteduras de pata en inglés. Pero los fines de semana me recuerdan por qué vine hasta aquí.</p>
<p class="remate">Primero un puente, ahora un avión. A ver qué se me ocurre después.</p>
"""



def cuerpo_capitulo_38():
    return f"""
<p>En este país el rugby no es un deporte. Es otra cosa. Lo ves en los niños jugando en cualquier parque, en las camisetas negras por la calle, en cómo se habla de los All Blacks en el trabajo, como si fueran de la familia. Y yo, después de siete meses aquí, no podía irme sin vivirlo desde dentro.</p>
<p>Hoy, sábado, primer partido del año de los All Blacks. Rival: Francia. Escenario: Eden Park, el estadio nacional, en Auckland. Puertas a las cinco, saque a las siete y treinta y cinco. Nuestras entradas, arriba del todo, en la grada este.</p>

{trayecto(["Puertas", "La haka", "Primera parte", "Segunda parte", "La estatua"], 4, estoy=True)}

<h2>Helechos en la cara</h2>
<p>Lo primero, prepararse. Gorra negra con el helecho plateado, chaqueta negra y el helecho pintado en las mejillas. Aquí todo es negro. Hasta el frío: junio en Auckland es pleno invierno, y en lo alto de la grada se nota.</p>
{foto("2018-06-09-allblacks-grada", "Con una amiga en la grada, los dos con el helecho pintado en la cara y el estadio detrás", "Pintados para la ocasión", ancha=True, pos="50% 35%")}
<p>Hemos llegado pronto, con el estadio todavía medio vacío y los jugadores calentando. Desde arriba, el césped parece una alfombra, los focos iluminan todo como si fuera de día y en la grada del fondo se lee EDEN PARK escrito con los asientos.</p>
{foto("2018-06-09-allblacks-estadio", "En la grada de Eden Park de noche, con el césped iluminado y los jugadores calentando", "Antes de que se llene", ancha=True, pos="50% 60%")}

<h2>La haka</h2>
<p>Y entonces llega el momento por el que medio mundo ve los partidos de los All Blacks. Los quince de negro se colocan frente a los franceses, se agachan, golpean los muslos y empiezan a gritar. Y el estadio, con más de 45.000 personas, se queda en silencio.</p>
<p>Lo había visto cien veces en la tele. En directo es otra cosa: se te eriza la piel aunque no entiendas ni una palabra. Es un desafío, una ceremonia y un aviso a la vez. Los franceses, enfrente, aguantando la mirada.</p>

<h2>Francia se adelanta</h2>
<p>Y a los seis minutos, sorpresa: ensayo de Francia. Eden Park, callado. Francia fue el último equipo que ganó a los All Blacks en este estadio, en 1994. Desde entonces aquí no ha perdido nadie de negro, y durante un rato pareció que la racha se podía romper. Al descanso, Francia por delante: 8 a 11.</p>
<p>Yo, que había venido a ver a los mejores del mundo, empezaba a pensar que iba a presenciar algo histórico. Y no precisamente a su favor.</p>

<h2>Una segunda parte en negro</h2>
<p>Pero la segunda parte ha sido otra película. Los All Blacks han empezado a correr, a pasarse el balón como si fuera fácil, y los ensayos han empezado a caer uno detrás de otro. Siete ensayos en la segunda parte. Cada uno, la grada entera de pie.</p>
<p>Resultado final: 52 a 11. Una paliza. Y yo, que llegué a Nueva Zelanda sin saber casi nada de rugby, gritando cada ensayo como uno más.</p>

<h2>Un salto para la foto</h2>
<p>A la salida, de noche, parada obligatoria: la estatua de Michael Jones a la entrada del estadio. Un jugador de bronce volando en horizontal para posar el balón. Es el primer ensayo de la historia de la Copa del Mundo, en 1987, aquí mismo, contra Italia.</p>
<p>Por supuesto, había que imitarlo.</p>
{foto("2018-06-09-allblacks-estatua", "Con el puño en alto imitando la estatua de bronce de Michael Jones lanzándose a por el balón, sobre el cartel de Eden Park", "Placaje a una leyenda", ancha=True, pos="50% 45%")}
{foto("2018-06-09-allblacks-grupo", "Cuatro amigos sentados en el muro de Eden Park de noche, bajo la estatua de bronce", "La cuadrilla, bajo la estatua", vertical=True)}
<p>Siete meses aquí y cada vez me siento menos turista. Hoy he gritado los ensayos de los All Blacks como si fueran de mi equipo. Puede que ya lo sean un poco.</p>
<p class="remate">Esta noche, el negro me queda bien.</p>
"""



def cuerpo_capitulo_39():
    return f"""
<p>Hoy me he levantado antes que nadie. Todavía era de noche cuando he cerrado la mochila, he bajado las escaleras sin hacer ruido y he dejado una carta encima de la mesa.</p>
<p>No había avisado de que me iba. Después de estas semanas en esa casa, con el casero raro y los olores que no podía dejar, no he encontrado el momento, o no he querido encontrarlo. Así que lo he dicho por escrito: gracias, adiós, me voy. Y he salido con el cielo todavía oscuro.</p>

{trayecto(["Auckland", "Waitomo", "Australia"], 1, estoy=True)}

<h2>Cerrando etapas</h2>
<p>También he dejado el concesionario. Se acabaron los madrugones para mover coches de kilómetro cero, los atascos de una hora y las meteduras de pata en inglés. Ha sido una etapa rara, de las que no echas de menos pero que te dejan anécdotas para años.</p>
<p>Lo que viene ahora es otra cosa: Australia. Pero antes de cruzar el mar quiero despedirme de este país como se merece. Un último viaje por Nueva Zelanda, sin horarios y sin jefe. Y he elegido empezarlo bajo tierra.</p>

<h2>Waitomo</h2>
<p>Waitomo está a unas tres horas en coche al sur de Auckland, entre colinas verdes llenas de ovejas. Por fuera no parece gran cosa. Por dentro esconden una red de cuevas de piedra caliza, y en una de ellas vive algo que solo existe aquí: las luciérnagas de Nueva Zelanda, que en realidad son larvas que brillan para cazar.</p>
{foto("2018-07-07-waitomo-centro-visitantes", "Delante del centro de visitantes de Waitomo, con el techo de arcos de madera y un poste tallado maorí", "La entrada a las cuevas", ancha=True)}
<p>La visita empieza a pie, bajando por pasarelas entre formaciones que han tardado miles de años en crecer. Estalactitas que cuelgan como cortinas, columnas que parecen derretidas, paredes que brillan con la luz. La guía va contando cómo se formó todo y te pide que no toques nada.</p>
{pareja(("2018-07-07-waitomo-pasarela", "En una pasarela con barandilla dentro de una cueva de piedra caliza iluminada en tonos dorados", "Bajando a la cueva", "65% 50%"), ("2018-07-07-waitomo-estalactitas", "Delante de una gran formación de estalactitas en la cueva", "Miles de años goteando", "55% 50%"))}
<p>Una de las salas la llaman la Catedral: alta, enorme y con una acústica famosa en el mundo entero. Cualquier susurro rebota en las paredes.</p>

<h2>Un cielo bajo tierra</h2>
<p>Y después, la barca. Te subes en silencio, apagan las luces y la barca empieza a deslizarse por un río subterráneo, completamente a oscuras. Nadie habla. Nadie se mueve.</p>
<p>Y entonces miras hacia arriba.</p>
<p>Miles de puntitos de luz azul en el techo. Como un cielo estrellado, pero más cerca, casi al alcance de la mano. Y reflejados en el agua negra, debajo de la barca. Durante unos minutos no sabes si estás bajo tierra o flotando en mitad de la noche.</p>
{foto("2018-07-07-waitomo-luciernagas", "Mirando hacia arriba bajo un techo lleno de puntitos de luz azul en la cueva", "Así me sentía, mirando hacia arriba", ancha=True, pos="50% 40%")}
<p>Ahí dentro está prohibido hacer fotos, así que estas son las de recuerdo que te hacen a la entrada, con fondo de cueva. Lo de dentro no está en ninguna foto. Solo me lo puedo llevar en la memoria.</p>
<p>Quizá sea lo mejor. Hay cosas que no caben en una cámara: una barca a oscuras, un techo de estrellas que no son estrellas y la sensación de estar empezando a despedirme de este país.</p>
<p class="remate">Primer día del último viaje. Y ya me ha brillado el techo.</p>
"""



def cuerpo_capitulo_40():
    return f"""
<p>Vuelvo a Rotorua. Es la tercera vez: la primera, en noviembre, con los amigos, la góndola y los carritos, cuando acababa de llegar al país. La segunda, de paso, en abril, volviendo hacia Auckland. Y ahora, en el último viaje. Esta ciudad huele a huevo podrido, y ya casi me da hasta cariño.</p>
<p>Pero hoy el plan estaba un poco más al sur. A unos treinta kilómetros, en Wai-O-Tapu, que en maorí significa «aguas sagradas». Dicen que es la zona geotermal más colorida del país. Después de hoy, no lo dudo.</p>

{trayecto(["Waitomo", "Rotorua", "Wai-O-Tapu"], 2, estoy=True)}

<h2>Un géiser puntual</h2>
<p>El día empieza con el géiser Lady Knox, que tiene una particularidad: entra en erupción todos los días a las diez y cuarto. Ni un minuto antes ni uno después. El truco es que alguien del parque echa un poco de jabón en la boca del géiser, el agua cambia y, de repente, empieza a escupir un chorro de vapor y agua hirviendo hacia el cielo.</p>
<p>Un poco de teatro, sí. Pero cuando lo tienes delante, con todo el público en las gradas y el vapor subiendo entre los árboles, impresiona igual.</p>
{foto("2018-07-08-waiotapu-geiser", "Selfie con gorra hacia atrás delante del géiser Lady Knox echando un chorro de vapor, con gente mirando desde la pasarela", "A las diez y cuarto en punto", ancha=True, pos="50% 40%")}

<h2>Cráteres que respiran</h2>
<p>Después, el parque. Un camino de pasarelas de madera entre cráteres que echan vapor sin parar. Agujeros enormes en el suelo con agua gris hirviendo en el fondo, paredes blancas y amarillas manchadas de azufre, cuevas con el techo de un amarillo chillón. Todo burbujea, todo humea, todo huele.</p>
{pareja(("2018-07-08-waiotapu-crater-vapor", "Un cráter con agua gris en el fondo y vapor saliendo entre las paredes de roca", "El suelo respira"), ("2018-07-08-waiotapu-crater-pasarela", "Cráter humeante con la pasarela de madera al fondo", "Pasarelas entre vapor"))}
{foto("2018-07-08-waiotapu-crater", "Gran cráter de roca blanca y naranja rodeado de arbustos, con una columna de vapor al fondo", "Cráteres por todas partes", ancha=True)}
{pareja(("2018-07-08-waiotapu-cueva", "Una cavidad en la roca blanca con agua en el fondo", "Agujeros en la tierra"), ("2018-07-08-waiotapu-cueva-azufre", "La Sulphur Cave, una cueva con el techo amarillo de azufre y un cartel de madera", "La cueva de azufre"))}
<p>Lo increíble es pensar que esto no es un decorado. La tierra aquí está tan cerca del calor de dentro que se escapa por cualquier grieta. Caminas por encima de algo que está vivo.</p>

<h2>Una piscina de champán</h2>
<p>Y entonces llega la estrella del parque: la Champagne Pool. Una poza enorme, redonda, de un azul verdoso, envuelta en vapor, con un borde naranja intenso que parece pintado a mano. La llaman así por las burbujitas de gas que suben a la superficie, como en una copa.</p>
{foto("2018-07-08-waiotapu-champagne", "La Champagne Pool humeante con su borde naranja y un bosque de pinos detrás", "La Champagne Pool", ancha=True)}
{foto("2018-07-08-waiotapu-champagne-orilla", "Orilla de la Champagne Pool con el agua verdosa, el borde naranja y el vapor", "Ese naranja no es de este mundo", ancha=True)}
<p>Me he quedado un buen rato mirándola, agachado en la pasarela, con el vapor pasándome por la cara. Es uno de esos sitios que en foto parecen retocados, pero en persona son así.</p>

<h2>La paleta del artista</h2>
<p>Más adelante, una explanada blanca salpicada de pozas de todos los colores: turquesa, amarillo azufre, verde, naranja. Desde un mirador se ve todo de golpe, como si alguien hubiera dejado una paleta de pintor tirada en mitad del bosque.</p>
{pareja(("2018-07-08-waiotapu-poza-turquesa", "Una poza turquesa sobre suelo blanco, con vapor saliendo de los arbustos detrás", "Turquesa"), ("2018-07-08-waiotapu-paleta", "Suelo blanco con manchas de amarillo azufre y pozas verdes", "Amarillo azufre"))}
{foto("2018-07-08-waiotapu-mirador", "Apoyado en la barandilla de un mirador mirando hacia una explanada de pozas de colores entre el bosque", "Desde el mirador", ancha=True, pos="30% 50%")}
{foto("2018-07-08-waiotapu-lago-verde", "Un lago de agua verde pálido rodeado de árboles y arbustos", "Un lago verde entre el bosque", ancha=True)}

<h2>El baño del diablo</h2>
<p>Y para el final, lo más loco: el Devil's Bath, el baño del diablo. Una poza en el fondo de un cráter con el agua de un verde fosforito, casi neón, que no parece real. Parece que alguien ha vaciado un bote de pintura fluorescente. Los minerales y el azufre son los culpables del color.</p>
{foto("2018-07-08-waiotapu-devils-bath", "El Devil's Bath, una poza de agua verde fluorescente en el fondo de un cráter de roca", "El Devil's Bath. Sin filtros.", ancha=True)}
{pareja(("2018-07-08-waiotapu-devils-bath-yo", "Selfie junto a la barandilla con el Devil's Bath verde detrás", "Prueba de que estuve", "70% 50%"), ("2018-07-08-waiotapu-barro", "Una gran poza de barro marrón rodeada de suelo blanco y arbustos", "Barro caliente"))}

<h2>A remojo en Rotorua</h2>
<p>Por la noche, de vuelta en Rotorua, he ido a un balneario de aguas termales en el centro. Después de todo el día viendo cómo hierve la tierra, tocaba meterse dentro. Agua caliente, aire frío de invierno, vapor saliendo de las piscinas y el cielo negro encima.</p>
<p>Ahí metido, con el cuerpo flotando, he pensado en todo lo que me queda por ver antes de irme. Y en lo poco que queda para irme.</p>
<p class="remate">Hoy la tierra hervía. Y yo, por fin, he descansado.</p>
"""



def cuerpo_capitulo_41():
    return f"""
<p>De Rotorua al norte, hacia la península de Coromandel. Es invierno, es entre semana y se nota: las playas están vacías. Kilómetros de arena con troncos que ha ido dejando el mar, viento, olas y nadie. Ni una sola persona hasta donde alcanza la vista.</p>

{trayecto(["Rotorua", "Coromandel", "Cathedral Cove"], 2, estoy=True)}

<h2>Playas para mí solo</h2>
<p>He parado en una de esas playas inmensas y me he sentado en un tronco a mirar el mar. Sin prisa. Sin nada que hacer. Es raro, pero cuanto más se acerca el final, más ganas tengo de estar quieto en sitios así, solo mirando.</p>
{foto("2018-07-09-coromandel-tronco", "Sentado en un tronco sobre la arena mirando el mar con olas y el cielo azul", "Un tronco, el mar y yo", ancha=True, pos="60% 50%")}
{pareja(("2018-07-09-coromandel-tronco-colina", "Sentado en un tronco a contraluz con una colina de bosque detrás", "Viento y calma"), ("2018-07-09-coromandel-paseo", "Caminando solo por la orilla de una playa enorme bajo un cielo azul", "Kilómetros de arena"))}

<h2>El mirador</h2>
<p>Después, hacia Cathedral Cove. Antes de bajar a la playa hay un mirador desde donde se ve toda la bahía: el mar plateado por el sol, islotes de roca sueltos por todas partes y las montañas de la península al fondo.</p>
{foto("2018-07-09-coromandel-mirador", "Vista desde un mirador de una bahía con islotes de roca y montañas al fondo, con el sol bajo", "La bahía desde arriba", ancha=True)}

<h2>Cathedral Cove</h2>
<p>Se baja andando por un sendero entre árboles hasta la playa. Y ahí está: un arco enorme de roca blanca que atraviesa el acantilado de lado a lado, como la nave de una catedral. Por eso el nombre. Al otro lado del arco, otra playa, y en el agua, una roca altísima en forma de proa, con arbolitos encima.</p>
{pareja(("2018-07-09-coromandel-arco", "El gran arco de roca de Cathedral Cove con el mar al otro lado", "La catedral"), ("2018-07-09-coromandel-arco-vertical", "El arco de roca visto de frente con la arena y un tronco en primer plano", "Por dentro"))}
<p>He llegado con el sol ya bajando, casi sin gente, y me he quedado ahí hasta que la luz se ha puesto rosa. Desde dentro del arco, la roca del mar se recorta contra el cielo como en una postal.</p>
{foto("2018-07-09-coromandel-te-hoho", "Silueta del arco de roca enmarcando una gran roca en el mar al atardecer", "El marco perfecto", ancha=True)}
{foto("2018-07-09-coromandel-yo-arco", "Silueta de pie bajo el arco, con la roca en el mar y el cielo claro detrás", "Bajo el arco", ancha=True, pos="40% 60%")}
{pareja(("2018-07-09-coromandel-orilla", "Caminando descalzo por la orilla junto a un acantilado con árboles al atardecer", "Paseo al atardecer"), ("2018-07-09-coromandel-roca", "Sentado en una roca de espaldas mirando el mar y una isla al atardecer", "Mirando al horizonte"))}
{pareja(("2018-07-09-coromandel-ramas", "Ramas retorcidas de un árbol sobre rocas y el mar", "Árboles sobre el agua"), ("2018-07-09-coromandel-acantilado", "Acantilado blanco visto entre las ramas de un árbol junto al agua", "Último rato de luz"))}

<h2>Un banco frente al mar</h2>
<p>A la vuelta, ya casi de noche, un banco de madera en lo alto con vistas a los islotes. Me he sentado y no me he movido en un buen rato. Tres días para irme. Y yo aquí, despidiéndome de este país como quien se despide de alguien a quien quiere.</p>
{foto("2018-07-09-coromandel-banco", "Sentado en un banco de madera en lo alto mirando el mar y los islotes al atardecer", "Despidiéndome", ancha=True, pos="30% 50%")}
<p class="remate">Hay sitios que parecen hechos para decir adiós. Este es uno.</p>
"""


def cuerpo_capitulo_42():
    return f"""
<p>Hoy tocaba una de esas cosas que solo pasan en Nueva Zelanda. A pocos kilómetros de Cathedral Cove hay una playa que se llama, literalmente, Hot Water Beach. Playa de agua caliente. Y el nombre no engaña.</p>

{trayecto(["Cathedral Cove", "Hot Water Beach", "Pinnacles"], 1, estoy=True)}

<h2>Cavar para bañarse</h2>
<p>El truco es este: bajo la arena hay agua caliente que sube del subsuelo. Si vas cuando la marea está baja y cavas un agujero en el sitio correcto, se llena de agua caliente. A veces tan caliente que quema. Te haces tu propia piscina, te metes dentro y te quedas a remojo con el mar rompiendo a unos metros.</p>
<p>Cuando he llegado, la playa estaba llena de gente con palas, cavando como locos. Familias, mochileros, niños. Todos en la misma franja de arena, buscando el punto caliente.</p>
{foto("2018-07-10-hotwater-cavando", "Gente cavando agujeros en la arena de la playa con palas, con el mar y una isla al fondo", "Todo el mundo con su pala", ancha=True)}

<h2>Mi piscina</h2>
<p>Con la pala en la mano he cavado mi propio agujero. Primero sale agua templada, luego más caliente. Y de repente estás sentado en una bañera de arena, en invierno, en bañador, con el agua caliente hasta la cintura y el viento frío en la cara. Una sensación rarísima y buenísima.</p>
{foto("2018-07-10-hotwater-poza", "Sentado sonriendo dentro de una poza de agua caliente cavada en la arena", "Mi jacuzzi particular", ancha=True)}

<h2>Paseo por la orilla</h2>
<p>Después, a secarme paseando por la orilla. La playa es larga, con casas en la colina al fondo, acantilados con árboles y un pájaro negro con el pico naranja picoteando la arena mojada.</p>
{pareja(("2018-07-10-hotwater-paseo", "Caminando descalzo por la orilla con camiseta blanca y bañador azul, con la colina y las casas al fondo", "Secándome al sol"), ("2018-07-10-hotwater-pajaro", "Un pájaro negro en la orilla con las olas rompiendo detrás", "Compañía en la orilla"))}
{foto("2018-07-10-hotwater-playa", "La playa larga con la arena mojada, las olas y una colina con casas al fondo", "Hot Water Beach", ancha=True)}
<p>Y otra vez, como ayer, me he sentado a mirar el mar. Cada vez lo hago más. Creo que es mi forma de guardarme estos sitios dentro antes de irme.</p>
{pareja(("2018-07-10-hotwater-sentado", "De espaldas, sentado en la arena mirando el mar y un cielo con nubes", "Mirando el mar"), ("2018-07-10-hotwater-contraluz", "Sentado en la arena a contraluz con el sol detrás de las nubes y una colina al fondo", "Contraluz"))}
<p class="remate">Agua caliente bajo la arena fría. Este país no deja de sorprenderme, ni siquiera al final.</p>
"""


def cuerpo_capitulo_43():
    return f"""
<p>Último día en Nueva Zelanda. Y no se me ocurría mejor forma de despedirme que como empecé a enamorarme de este país: caminando hacia arriba.</p>

{trayecto(["Hot Water Beach", "Pinnacles", "Auckland", "Sídney"], 1, estoy=True)}

<h2>El camino de los leñadores</h2>
<p>El Pinnacles Track sale del valle de Kauaeranga, cerca de Thames. Sigue el antiguo camino por el que subían los caballos con provisiones para los leñadores que talaban los kauris, hace cien años. Puentes colgantes, ríos, bosque cerrado y escalones de piedra que no se acaban nunca.</p>
<p>Lo último es lo mejor: para llegar a la cima hay que subir por escaleras metálicas clavadas en la roca, con caídas a los lados. Y arriba, a 759 metros, las agujas de piedra que dan nombre al sitio.</p>
{foto("2018-07-11-pinnacles-yo", "Subiendo entre rocas con las agujas de piedra y una escalera metálica detrás, y valles verdes al fondo", "Casi arriba", ancha=True, pos="50% 40%")}
{foto("2018-07-11-pinnacles-aguja", "Agujas de roca cubiertas de vegetación sobre un valle verde", "Las agujas", vertical=True)}

<h2>Toda la península a mis pies</h2>
<p>Desde arriba se ve todo: valles cubiertos de bosque hasta donde alcanza la vista, montañas en capas, nubes que se enganchan en las cumbres y, a lo lejos, el mar a ambos lados de la península.</p>
{foto("2018-07-11-pinnacles-valle", "Vista de montañas y valles cubiertos de bosque desde la cima, con una roca en primer plano", "Valles infinitos", ancha=True)}
{foto("2018-07-11-pinnacles-crestas", "Crestas de montaña cubiertas de bosque bajo nubes grises, con el mar al fondo", "Hasta el mar", ancha=True)}
<p>Después de las fotos, he guardado la cámara y me he quedado un buen rato arriba, solo mirando. Pensando en el chico que llegó a Auckland en noviembre sin saber muy bien qué iba a hacer aquí. En los trabajos, las casas, los amigos, los coches, las montañas, los glaciares, las olas. En todo lo que ha pasado en estos ocho meses.</p>

{posdata("11 de julio, por la noche", f"""
<p>Bajada, coche y carretera hasta Auckland. Esta noche duermo en casa de MA y Esther. Una última noche en la ciudad donde empezó todo, con amigos, antes de cerrar la mochila otra vez.</p>
<p>Mañana cojo un avión. Destino: Australia. Primera parada, Sídney.</p>
<p>Nueva Zelanda se acaba aquí. Pero el viaje no.</p>
""")}
<p class="remate">Gracias, Nueva Zelanda. Me voy siendo otro.</p>
"""



def cuerpo_capitulo_44():
    return f"""
<p>Ya estoy en Australia. Hace nada me despedía de Nueva Zelanda en lo alto de los Pinnacles y hoy escribo desde la litera de un hostel en Sídney. Otra vez mochila, otra vez taquilla, otra vez presentarme a gente nueva en la cocina común.</p>
<p>Y otra vez esa sensación de los primeros días en Auckland: no tengo plan. Bueno, tengo uno: mientras decido qué hacer con los próximos meses, voy a patearme la ciudad.</p>

{trayecto(["Auckland", "Sídney", "¿Y ahora?"], 1, estoy=True)}

<h2>El puente y la bahía</h2>
<p>Lo primero, ir a verlo. El Harbour Bridge, el puente de hierro que sale en todas las fotos de Sídney. Es invierno, pero aquí el invierno es cielo azul, sol y gente tirada en el césped en manga larga. Me he subido a una colina con vistas a la bahía y me he sentado un buen rato, como uno más.</p>
{foto("2018-07-15-sidney-colina-puente", "Sentado en el césped de una colina mirando el Harbour Bridge y los rascacielos al otro lado de la bahía", "Primera vista del puente", ancha=True, pos="60% 50%")}
{foto("2018-07-15-sidney-puente-ferry", "El Harbour Bridge a contraluz con el sol brillando y un ferry cruzando la bahía", "Ferries arriba y abajo", ancha=True)}

<h2>La Ópera</h2>
<p>Y luego, la Ópera. La he visto mil veces en fotos y aun así, cuando la tienes delante, impresiona. Las velas blancas son enormes, y de cerca se ve que están cubiertas de miles de azulejos que brillan con el sol. He vuelto varias veces esta semana. A distintas horas, desde distintos lados. No me canso.</p>
{foto("2018-07-15-sidney-opera-saltando", "Con los brazos abiertos y una pierna levantada delante de las velas de la Ópera", "Llegué, la vi y salté", ancha=True)}
{pareja(("2018-07-15-sidney-opera-de-pie", "De pie con camiseta blanca y un jersey al cuello delante de la Ópera", "Otro día, otra visita"), ("2018-07-15-sidney-opera-escaleras", "Sentado en las escaleras de la Ópera con las velas detrás", "En las escaleras"))}
{foto("2018-07-15-sidney-opera-velas", "Las velas de la Ópera de cerca, cubiertas de azulejos, con el cielo azul", "Azulejo a azulejo", ancha=True)}
{foto("2018-07-15-sidney-opera-muro", "Apoyado en un muro junto al agua con gafas de sol y la Ópera detrás", "Con vistas", ancha=True, pos="70% 40%")}

<h2>La postal perfecta</h2>
<p>Bordeando el jardín botánico se llega a unas rocas desde donde se ven juntos la Ópera y el puente, uno delante del otro. Es la postal de Sídney. Me he quedado sentado en las rocas, a contraluz, viendo cómo el sol bajaba sobre los dos.</p>
{foto("2018-07-15-sidney-contraluz-opera", "Silueta a contraluz mirando la Ópera y el Harbour Bridge desde unas rocas, con el sol en lo alto", "La postal", ancha=True)}
{foto("2018-07-15-sidney-skyline", "Los rascacielos del centro de Sídney y la torre de Sídney sobre el jardín botánico y el agua", "El centro, desde el agua", ancha=True)}

<h2>Paseando sin rumbo</h2>
<p>El resto de la semana, a pie. Hyde Park, con su fuente y la catedral de St Mary al fondo, enorme, de piedra color arena, como si la hubieran traído de Europa. Por los parques se pasean unos pájaros blancos con el pico negro y curvo, los ibis, que aquí son tan normales como las palomas en Madrid y se meten hasta en las papeleras.</p>
{foto("2018-07-15-sidney-catedral-parque", "La catedral de St Mary vista desde Hyde Park, con flores, farolas y la fuente", "St Mary, desde Hyde Park", ancha=True)}
{pareja(("2018-07-15-sidney-ibis", "Un ibis blanco con el cuello negro caminando por el césped junto a un parterre", "El vecino más pesado"), ("2018-07-15-sidney-baldosas", "Un pie sobre un suelo de granito con pequeñas baldosas de flores incrustadas", "Mirando al suelo"))}
<p>Y en una callejuela entre oficinas, de repente, cientos de jaulas de pájaros vacías colgando sobre la cabeza. Es una instalación artística y de ella salen cantos de pájaros. Una de esas sorpresas que solo encuentras cuando caminas sin rumbo.</p>
{foto("2018-07-15-sidney-jaulas", "Cientos de jaulas de pájaros colgando sobre una calle estrecha entre edificios", "Jaulas en el cielo", vertical=True)}
{foto("2018-07-15-sidney-darling-harbour", "Un estanque con piedras para cruzar, gaviotas y edificios modernos en Darling Harbour", "Darling Harbour", ancha=True)}

<h2>¿Y ahora qué?</h2>
<p>Por las noches, en el hostel, toca pensar. Esto ya no es empezar de cero como en Auckland: ahora sé lo que es buscar casa, buscar trabajo, equivocarme en inglés y salir adelante. Pero Australia es enorme y tengo que decidir qué hago con los próximos meses. Dónde, cómo, con quién.</p>
<p>Todavía no lo sé. Y, por primera vez, no me agobia no saberlo.</p>
{foto("2018-07-15-sidney-catedral-anochecer", "Sentado en el césped sonriendo delante de la catedral de St Mary al anochecer", "Al anochecer, frente a St Mary", ancha=True)}
<p class="remate">Nuevo país, la misma mochila. Y muchas ganas de ver qué viene.</p>
"""



def cuerpo_capitulo_45():
    return f"""
<p>Al final he decidido no quedarme en Sídney. He cogido un avión hacia el norte, a Brisbane, la capital de Queensland, donde el invierno se parece bastante a la primavera. Y he hecho lo que ya sé hacer: dejar la mochila en un hostel, abrir el portátil y ponerme a buscar casa y trabajo. Volver a empezar de cero. Otra vez.</p>
<p>Lo que no sabía es lo rápido que iba a dejar de estar solo.</p>

{trayecto(["Sídney", "Brisbane", "Lennox Head"], 2, estoy=True)}

<h2>Un grupo nuevo</h2>
<p>En Nueva Zelanda, Growpro fue la puerta a mi primer grupo de amigos: Iñigo, las barbacoas, las excursiones de domingo. Aquí ha vuelto a pasar lo mismo. A través de Growpro he conocido a un montón de gente en mi misma situación: recién llegados, buscando piso, trabajo y un poco de compañía. En pocos días ya teníamos plan para el primer fin de semana.</p>
<p>El plan: bajar a Lennox Head, una playa de surf a un par de horas al sur de Brisbane, ya en Nueva Gales del Sur. Tablas, una guitarra, un ukelele, un balón y nada de alojamiento. Dormir en los coches, aparcados frente al mar.</p>
{foto("2018-07-22-lennox-grupo", "Un grupo de amigos posando con los brazos abiertos sobre el césped, con tablas de surf, una guitarra y una pancarta de Growpro", "La nueva familia", ancha=True)}

<h2>Surf y coches frente al mar</h2>
<p>Hemos pasado el día entre el agua y el césped. Unos surfeando, otros intentándolo, otros tocando la guitarra en la hierba. Yo, con lo poco que aprendí en Piha, cayéndome de la tabla con algo más de estilo que entonces. Por la noche, cena improvisada, risas y cada uno a su coche, con los asientos echados hacia atrás y el ruido de las olas de fondo.</p>
<p>Dormir en un coche no es cómodo. Pero lo que viene después lo compensa todo.</p>

<h2>Despertarse con esto</h2>
<p>Antes de que saliera el sol ya estábamos en la arena. Primero, el cielo se ha puesto rosa, con nubes oscuras pintadas de naranja por debajo y la arena mojada haciendo de espejo.</p>
{pareja(("2018-07-22-lennox-alba-rosa", "Cielo rosa y azul antes del amanecer sobre el mar, reflejado en la arena mojada", "Antes del sol"), ("2018-07-22-lennox-alba-nubes", "Nubes rosas y oscuras sobre el mar al alba", "El cielo, encendiéndose"))}
<p>Y luego, el sol. Saliendo del mar, rompiendo entre las nubes en rayos, dejando una línea de fuego sobre el agua que llegaba hasta nuestros pies. En silencio, envueltos en mantas, con frío y sin ganas de movernos.</p>
{foto("2018-07-22-lennox-amanecer-rayos", "El sol asomando sobre el horizonte del mar con rayos entre las nubes y su reflejo en la arena", "Ahí está", ancha=True)}
{foto("2018-07-22-lennox-amanecer", "El sol saliendo sobre el mar entre nubes naranjas, con las olas y el reflejo en la arena", "Lennox Head, a primera hora", ancha=True)}
{pareja(("2018-07-22-lennox-sol-nubes", "El sol entre nubes sobre el mar, con su reflejo dorado en la orilla", "Oro sobre el agua"), ("2018-07-22-lennox-manta", "Una amiga envuelta en una manta de espaldas mirando el amanecer en la orilla", "Con manta y sin palabras"))}
{foto("2018-07-22-lennox-sol-reflejo", "El sol ya sobre el horizonte, con olas suaves y un reflejo largo en la arena mojada", "Buenos días, Australia", ancha=True)}

<h2>Empezar a hacer comunidad</h2>
<p>Hace una semana estaba solo en una litera de Sídney preguntándome qué hacer con mi vida. Hoy he visto amanecer en una playa con gente a la que conozco desde hace días y que ya se siente como un equipo.</p>
<p>Todavía no tengo casa. Todavía no tengo trabajo. Pero tengo con quién buscarlo. Y eso, aquí lejos, lo cambia todo.</p>
<p class="remate">Brisbane empieza con un amanecer. No se me ocurre mejor señal.</p>
"""



def cuerpo_capitulo_46():
    return f"""
<p>Ya llevo un mes en Brisbane. Ha pasado rápido, como pasan las cosas cuando la vida vuelve a tener rutina: buscar, preguntar, moverse por la ciudad, y por las noches, salir a caminar junto al río.</p>

{trayecto(["Brisbane", "Gold Coast"], 1, estoy=True)}

<h2>Brisbane de noche</h2>
<p>Si algo me gusta de esta ciudad es cómo se pone cuando se hace de noche. El río Brisbane serpentea entre los rascacielos, los edificios se encienden uno a uno y el Story Bridge, el gran puente de hierro, se ilumina entero. A veces de rojo, con todas sus luces reflejadas en el agua.</p>
{foto("2018-08-19-brisbane-story-bridge", "El Story Bridge iluminado con luces rojas y blancas de noche, con los rascacielos detrás y su reflejo en el río", "El Story Bridge, encendido", ancha=True)}
<p>Son paseos sin nada especial, solo caminar, mirar el agua y pensar. Pero son de esos momentos que hacen que una ciudad empiece a sentirse un poco tuya.</p>
{foto("2018-08-19-brisbane-rio-noche", "Los rascacielos del centro de Brisbane iluminados de noche junto al río y un paseo con farolas", "El río, al caer la noche", ancha=True)}

<h2>Escapada a Gold Coast</h2>
<p>Y hoy, domingo, plan con el grupo: Gold Coast. A una hora en coche al sur de Brisbane, una costa larguísima de arena fina con una ciudad de rascacielos plantada encima de la playa. La zona más famosa se llama Surfers Paradise, y el nombre ya lo dice todo.</p>
<p>La imagen es rarísima: estás tumbado en la arena, con las olas a un lado, y al otro, torres de cincuenta, sesenta, casi ochenta pisos. Como si alguien hubiera puesto Manhattan en mitad de una playa.</p>
{foto("2018-08-19-goldcoast-rascacielos", "Rascacielos muy altos junto a la arena de la playa bajo un cielo completamente azul", "Rascacielos sobre la arena", ancha=True)}

<h2>Playa, sol y amigos</h2>
<p>En pleno invierno australiano, veintitantos grados y ni una nube. Así que bañadores, toallas, agua azul turquesa y el día entero en la arena. Fotos en grupo, más fotos en grupo, y un concurso improvisado de saltos que nadie ganó pero todos intentamos.</p>
{foto("2018-08-19-goldcoast-grupo-mar", "Un grupo de amigos en bañador posando en la arena con el mar turquesa detrás", "La cuadrilla de Brisbane", ancha=True)}
{pareja(("2018-08-19-goldcoast-grupo-torre", "Un grupo de amigos posando con los brazos abiertos en la arena con un rascacielos detrás", "Con los rascacielos de fondo"), ("2018-08-19-goldcoast-salto", "Una amiga saltando en la arena con los brazos abiertos mientras yo corro detrás", "El salto"))}
<p>Hace un mes no conocía a ninguna de estas personas. Hoy he pasado con ellas uno de los mejores domingos desde que llegué a Australia.</p>
<p class="remate">Invierno en bañador. Esto de Australia no está nada mal.</p>
"""



def cuerpo_capitulo_47():
    return f"""
<p>Después del domingo de playa en Gold Coast, este domingo tocaba algo distinto. Alguien del grupo propuso escalada y nadie dijo que no. Así que esta tarde hemos acabado en un rocódromo de Brisbane, una nave enorme con paredes de colores hasta el techo.</p>

{trayecto(["Gold Coast", "Rocódromo"], 1, estoy=True)}

<h2>La nave</h2>
<p>Desde la puerta ya impresiona: paredes moradas, azules y grises cubiertas de presas de todos los colores y formas, cuerdas colgando de las vigas del techo y gente subiendo por todas partes. Niños que trepan como si nada, gente que lleva años haciéndolo y gente como nosotros, mirando hacia arriba con cara de «¿de verdad vamos a subir ahí?».</p>
{pareja(("2018-08-26-rocodromo-cartel", "El logotipo de Urban Climb pintado en una pared de ladrillo blanco", "Urban Climb"), ("2018-08-26-rocodromo-sala", "Interior del rocódromo con paredes de colores llenas de presas y gente con arneses", "Paredes hasta el techo"))}
<p>Primero, lo básico: arnés, pies de gato, una explicación rápida de cómo hacer el nudo y cómo asegurar. Porque aquí la cosa va por parejas: uno sube y otro, desde abajo, sujeta la cuerda. Si el de arriba se suelta, el de abajo lo para. Así de simple. Y así de importante.</p>

<h2>Uno sube, otro sujeta</h2>
{foto("2018-08-26-rocodromo-asegurando", "Una amiga asegurando la cuerda desde abajo mientras dos amigos escalan la pared gris", "Uno sube, otro sujeta", vertical=True)}
<p>Hemos ido turnándonos toda la tarde. Subir, bajar, cambiar de pared, volver a probar. Las primeras vías parecen fáciles, hasta que a mitad de pared descubres que los brazos no dan para más y que la siguiente presa está justo un poco más lejos de lo que te llega la mano.</p>
{pareja(("2018-08-26-rocodromo-amiga-pared", "Una amiga escalando la pared gris con presas de colores y arnés rojo", "Paso a paso"), ("2018-08-26-rocodromo-amiga-arriba", "Una amiga ya cerca del techo, colgada de la pared", "Casi arriba"))}
{pareja(("2018-08-26-rocodromo-camiseta-negra", "Un amigo con camiseta negra trepando por la pared con arnés rojo", "Buscando la siguiente presa"), ("2018-08-26-rocodromo-camiseta-amarilla", "Un amigo con camiseta amarilla y el número 9 escalando", "El número 9, en acción"))}

<h2>Y luego, soltarse</h2>
<p>Lo mejor llega al final de cada vía: soltarte de la pared y dejar que la cuerda te sujete. Los primeros segundos da un poco de vértigo. Luego te ríes, te balanceas y bajas despacio mientras el de abajo va soltando cuerda.</p>
{foto("2018-08-26-rocodromo-colgado", "Un amigo con camiseta amarilla colgado de la cuerda, riéndose, con los pies apoyados en la pared", "Colgado y feliz", vertical=True)}
<p>Hemos salido con los antebrazos hinchados, las manos llenas de magnesio y con hambre. Y con la sensación de que este grupo funciona: un mes juntos y ya nos fiamos lo suficiente como para dejar que el otro nos sujete a varios metros del suelo.</p>
<p class="remate">En Australia he aprendido a surfear, a dormir en un coche y ahora a fiarme de una cuerda. Y de quien la sujeta.</p>
"""



def cuerpo_capitulo_48():
    return f"""
<p>Ha costado. Semanas en Brisbane mandando currículums, entrando en bares, restaurantes y tiendas, preguntando si necesitaban a alguien. Respuestas, pocas. Y cada semana sin trabajo se nota en la cuenta y en el ánimo.</p>
<p>Así que hice algo de lo que no estoy especialmente orgulloso, pero que aquí hace mucha gente: me inventé un poco el currículum. Puse que tenía experiencia de camarero. No la tenía. En mi vida había trabajado detrás de una barra.</p>

{trayecto(["Brisbane", "Moreton Island"], 1, estoy=True)}

<h2>La llamada</h2>
<p>Y entonces, estando en Brisbane, me sonó el teléfono. Era René, del Tangalooma Island Resort, para hacerme una entrevista. Todavía recuerdo los nervios: en inglés, por teléfono, intentando sonar como alguien que lleva años sirviendo copas. Creo que dudó mucho. Yo también habría dudado.</p>
<p>Pero unos días después llegó un email: me habían seleccionado.</p>
<p>Dejé todo lo que tenía en Brisbane, que tampoco era mucho, y me mudé a la isla.</p>

<h2>Una isla de arena</h2>
<p>Moreton Island está frente a la costa de Brisbane, a algo más de una hora en ferry. Es casi toda arena, dunas y playas de agua clara, y en la costa oeste está Tangalooma, el resort. Ahí viviré, trabajaré y pasaré los próximos meses.</p>
<h2>El primer día</h2>
<p>El mismo día que llegué, antes de empezar a trabajar, salí a recorrer la playa. Quería saber dónde me había metido.</p>
<p>Lo primero que vi fue una hilera de barcos oxidados en mitad del agua, a pocos metros de la orilla: los naufragios de Tangalooma, barcos que hundieron a propósito hace décadas para hacer de rompeolas. Hoy son casi un arrecife. Me senté en la arena a mirarlos un buen rato, sin creerme que esto fuera a ser mi casa.</p>
{foto("2018-09-11-moreton-sentado-pecios", "Sentado en la arena con camisa blanca y pantalón rojo, mirando el mar con los barcos hundidos al fondo", "Primer día, primera vista", ancha=True)}
{foto("2018-09-11-moreton-pecios", "La hilera de barcos oxidados y hundidos sobre el agua azul", "Los naufragios de Tangalooma", ancha=True)}
<p>Seguí andando. Kilómetros de arena sin nadie, con marcas de ruedas de los todoterrenos que recorren la isla por la playa, una duna enorme cayendo hasta el mar con el bosque coronándola, árboles de tronco blanco y ramas caídas en la orilla.</p>
{foto("2018-09-11-moreton-duna", "Una duna de arena enorme y empinada con árboles en lo alto, junto a la playa con huellas de ruedas", "Una duna que cae al mar", ancha=True)}
{pareja(("2018-09-11-moreton-playa-tronco", "Playa larga y vacía con agua turquesa y un tronco caído en primer plano", "Kilómetros de playa"), ("2018-09-11-moreton-playa-arbol", "Un árbol de tronco blanco junto a la playa, con el agua turquesa y la isla al fondo", "Bosque hasta la arena"))}
{foto("2018-09-11-moreton-tumbado-tronco", "Tumbado sobre un tronco caído con gafas de sol, con la playa y el mar turquesa detrás", "Probando mi nueva casa", ancha=True)}
<p>Y en la orilla, los primeros vecinos: un cormorán caminando entre la espuma como si fuera el dueño de la playa y una estrella de mar naranja y gris esperando a que volviera la ola.</p>
{pareja(("2018-09-11-moreton-cormoran", "Un cormorán blanco y negro caminando por la orilla junto a la espuma", "El primer vecino"), ("2018-09-11-moreton-estrella", "Una estrella de mar con puntos naranjas sobre la arena mojada junto a la espuma", "Una estrella en la orilla"))}
<p>Lo confieso: los primeros días pensé que esto no era para mí. Lejos de todo, rodeado de gente que no conocía, con un trabajo que no sabía hacer y un inglés que todavía cojeaba. No me veía viviendo así seis meses.</p>

<h2>Aprender a ser camarero</h2>
<p>Así que tocó aprender rápido. Cómo tirar una cerveza sin que salga toda espuma. Cómo se llaman las cervezas australianas, que no conocía ni de oídas. Cómo preparar un cóctel sin que se note que es el primero. Cómo entender a un cliente con acento australiano cerrado pidiendo algo que no sabes ni qué es.</p>
{foto("2018-10-01-tangalooma-grifo", "Tirando una cerveza de un grifo de la barra, con camisa blanca y luces moradas", "Mi primera cerveza bien tirada. Bueno, casi.", vertical=True)}
{pareja(("2018-10-01-tangalooma-tiradores", "Sonriendo detrás de los tiradores de cerveza", "Detrás de la barra"), ("2018-10-01-tangalooma-coco", "Sujetando un coco con pajita y una sombrilla rosa", "Cócteles con sombrillita"))}
{pareja(("2018-10-01-tangalooma-removiendo", "Removiendo un cóctel en una copa de vino, con camisa hawaiana", "Concentración máxima"), ("2018-10-01-tangalooma-copa", "Presentando una copa en la barra iluminada de morado", "Servido"))}

<h2>Camisas hawaianas</h2>
<p>Algunos días cambiábamos la camisa blanca por una hawaiana. Los días de crucero la isla se llena de gente que viene a pasar el día, y todo el resort se viste de vacaciones. Flamencos, palmeras, flores, y nosotros corriendo de un lado a otro en carritos de golf.</p>
{pareja(("2018-10-01-tangalooma-carrito", "Selfie en un carrito de golf con Isabelle, los dos con camisas hawaianas", "Con Isabelle, en el carrito"), ("2018-10-01-tangalooma-camisas", "Con Isabelle y un compañero detrás de un mostrador, los tres con camisas hawaianas", "Uniforme de crucero"))}
<p>Poco a poco, sin darme cuenta, el miedo se ha ido convirtiendo en otra cosa. Las caras nuevas ya tienen nombre: Isabelle, Erica, Lochlan, Stephanie, Vano… Los turnos ya no me asustan. Y el inglés, a fuerza de usarlo ocho horas al día, por fin empieza a salir solo.</p>
{foto("2018-10-01-tangalooma-trio", "Con Lochlan y Erica detrás de la barra, los tres con camisa blanca", "Con Lochlan y Erica", ancha=True)}
<p class="remate">Llegué a la isla pensando que no iba a aguantar. Empiezo a pensar que no me voy a querer ir.</p>
"""


def cuerpo_capitulo_52():
    return f"""
<p>Hace justo un año pasaba la Navidad en bañador en Waiheke, en Nueva Zelanda, con comida preparada y el mar delante. Hoy vuelvo a estar en una isla, con el mar delante y en pleno verano. Pero esta vez estoy al otro lado: con camisa blanca y trabajando.</p>

<h2>Navidad a treinta grados</h2>
<p>En Tangalooma la Navidad se celebra a lo grande. Para el buffet han llenado una barca entera de marisco: gambas, ostras, mejillones, cerezas y piñas. Y, presidiéndolo todo, un muñeco de nieve hecho de melón, con cuernos de reno y bufanda de espumillón. Un muñeco de nieve a treinta grados, junto al mar. Solo podía ser aquí.</p>
{foto("2018-12-25-tangalooma-buffet", "Junto a una barca llena de marisco y fruta con un muñeco de nieve de melón y el mar detrás", "Feliz Navidad desde la isla", vertical=True)}

<h2>Mi otra familia</h2>
<p>Lo mejor de estos meses no ha sido la isla, aunque sea preciosa. Ha sido la gente. Australianos y gente de medio mundo, casi todos más jóvenes que yo, que me han enseñado a tirar cervezas, me han corregido el inglés mil veces y se han reído conmigo y de mí a partes iguales.</p>
{pareja(("2018-12-25-tangalooma-equipo", "Con Stephanie y Erica detrás de la barra iluminada de morado", "Con Stephanie y Erica"), ("2018-12-25-tangalooma-barra", "Con Vano y otro compañero detrás de la barra, junto a los tiradores", "Vano, en su mejor pose"))}
<p>Los turnos son largos, pero se pasan rápido cuando trabajas con amigos. Y los mejores momentos muchas veces ni siquiera son en la barra: son en la cámara del almacén, entre cajas, cuando paramos cinco minutos, nos reímos de cualquier cosa y nos hacemos una foto.</p>
{foto("2018-12-25-tangalooma-camara", "Apoyado en unas cajas en el almacén del bar, con camisa blanca y acreditación roja", "Mi rincón del almacén", ancha=True)}
{pareja(("2018-12-25-tangalooma-brindis", "Brindando con dos compañeros en el almacén", "Un brindis rápido"), ("2018-12-25-tangalooma-moet", "Selfie con dos compañeros, uno sujetando una botella de Moët", "Posando con lo caro"))}
{foto("2018-12-25-tangalooma-selfie", "Selfie sonriente con tres compañeros del bar", "La familia de Tangalooma", ancha=True)}

<p>Y luego está Nina, que también trabaja en el resort. Cuando le toca libre se pasa por la barra, se pide algo y acabamos haciéndonos una selfie entre comanda y comanda.</p>
{pareja(("2018-12-25-tangalooma-nina-coctel", "Selfie con Nina en la barra, ella con un cóctel verde", "Con Nina, al otro lado de la barra"), ("2018-12-25-tangalooma-nina-barra", "Selfie de Nina con vestido de cuadros amarillos y yo detrás de la barra", "Visita en mi turno"))}

<h2>Lejos, pero no solo</h2>
<p>Es mi segunda Navidad lejos de casa. Y, aunque se echa de menos a la familia, este año no me he sentido solo. He tenido otra familia, una de camisa blanca y placa con el nombre, que me ha hecho sentir en casa en mitad de una isla de arena.</p>
<p class="remate">El año pasado, Navidad en bañador. Este, Navidad con camisa. Lo que no cambia es lo bien acompañado que estoy.</p>
"""



def cuerpo_capitulo_56():
    return f"""
<p>Ya llevo casi cinco meses en la isla. Y lo que al principio era raro, ahora es rutina. Una rutina que, si me lo llegan a decir antes de venir, no me lo habría creído: vivir en una isla, trabajar con vistas al mar y que los compañeros de trabajo sean, a la vez, los vecinos, los amigos y la familia.</p>

<h2>Empezar el turno</h2>
<p>Camisa blanca, placa con el nombre, acreditación roja colgada al cuello y a la barra. Hay días tranquilos, de colocar vasos, reponer neveras y charlar con quien te toque al lado. Y días de locura, en los que la barra se llena y no levantas la cabeza en horas.</p>
{pareja(("2019-02-01-tangalooma-pasillo", "Selfie en el pasillo detrás de la barra con tres compañeros trabajando al fondo", "Antes de que se llene"), ("2019-02-01-tangalooma-cafe", "Selfie con una compañera junto a la máquina de café, los dos con camisa blanca", "En la cafetería"))}

<h2>El comedor del personal</h2>
<p>A mitad de turno, el comedor del personal. Una sala con una tortuga gigante pintada en la pared, platos de lo que haya ese día y la mejor terapia del mundo: sentarte veinte minutos con los compañeros y reírte de lo que ha pasado en la barra.</p>
{foto("2019-02-01-tangalooma-comedor", "Selfie comiendo en el comedor del personal con dos compañeras, una de ellas Erica, y una tortuga pintada en la pared", "Comida con Erica", ancha=True)}

<h2>Las caras del bar</h2>
<p>Y luego está la gente. Erica, con la que comparto muchísimos turnos. Kristy, Storm, Lochie y tantos otros con los que paso más horas que con nadie. Cada uno de un sitio, cada uno con su historia, y todos en la misma isla.</p>
{pareja(("2019-02-01-tangalooma-erica", "Abrazado a Erica detrás de la barra, los dos con camisa blanca", "Con Erica"), ("2019-02-01-tangalooma-erica-espaldas", "Espalda con espalda con Erica, los dos señalando hacia arriba", "Pose de película"))}
{foto("2019-02-01-tangalooma-kristy", "Con Kristy y dos compañeros más detrás de la barra, todos abrazados y sonriendo", "Con Kristy y el equipo", ancha=True)}
{foto("2019-02-01-tangalooma-storm", "Con Storm detrás de la barra, él serio con camisa hawaiana y yo con el pulgar arriba", "Con Storm", ancha=True)}

<h2>Días de camisa hawaiana</h2>
<p>Y luego están los días de camisa hawaiana, que son mis favoritos. Flamencos, flores, sandías. La barra parece una fiesta, y nosotros, tres camareros disfrazados de vacaciones sirviendo copas a gente que está de vacaciones de verdad.</p>
{foto("2019-02-01-tangalooma-hawaianas", "Sirviendo una copa con camisa hawaiana entre dos compañeros con camisas de flamencos y sandías", "Con Lochie, de flores y sandías", ancha=True)}

<h2>El final del día</h2>
<p>Y cuando acaba el turno, si llego a tiempo, salgo a la terraza a ver el atardecer. El sol bajando sobre el mar, las barcas quietas, gente bañándose en la orilla. Con la camisa todavía puesta y cara de cansado, pero feliz.</p>
{foto("2019-02-01-tangalooma-atardecer", "Selfie en la terraza sobre la playa al atardecer, con el mar en calma y barcas", "Así terminan los días aquí", ancha=True)}
<p class="remate">Un día cualquiera en Tangalooma. Y pensar que al principio no me veía aquí.</p>
"""



def cuerpo_capitulo_58():
    return f"""
<p>En la isla no hay forma de separar el trabajo de la vida. Trabajas con tus compañeros, comes con ellos, vives al lado de ellos y, cuando acaba el turno, te tomas algo con ellos. Al principio me parecía demasiado. Ahora no me imagino otra forma.</p>

<h2>Caras nuevas, caras de siempre</h2>
<p>La gente va y viene. Unos acaban su contrato y se marchan, otros llegan con la misma cara de perdidos que tenía yo en septiembre. Y siempre hay alguien nuevo con quien hacerse una foto entre comanda y comanda.</p>
{pareja(("2019-03-01-tangalooma-charlie", "Selfie con Charlie en la cocina, los dos con camisas de flores", "Con Charlie, en la cocina"), ("2019-03-01-tangalooma-nina", "Con Nina en la cafetería, los dos con camisas hawaianas a juego", "Con Nina, de uniforme"))}
{pareja(("2019-03-01-tangalooma-dominic", "Abrazado a Dominic detrás de un mostrador", "Con Dominic"), ("2019-03-01-tangalooma-jackson", "Con Jackson y una compañera detrás de la barra, de brazos cruzados", "Con Jackson"))}
{pareja(("2019-03-01-tangalooma-companero", "Con un compañero del resort de polo negro en el restaurante", "Compañeros de otros departamentos"), ("2019-03-01-tangalooma-selfie-noche", "Selfie nocturno con un compañero en la terraza", "Al acabar el turno"))}

<h2>El comedor del personal</h2>
<p>El comedor del personal es el centro de todo. Ahí te enteras de quién se va, quién llega y qué ha pasado en cada departamento. Una comida rápida, una jarra de refresco en medio de la mesa y cinco minutos de risas antes de volver.</p>
{foto("2019-03-01-tangalooma-comedor-charlie", "Selfie en el comedor del personal con Charlie y otros tres compañeros alrededor de la mesa", "Sobremesa exprés", ancha=True)}

<h2>Poses de película</h2>
<p>Y cuando la carpa de eventos está vacía, antes de montar una boda o una cena de empresa, a alguien siempre se le ocurre una tontería. Esta vez tocaba posar como agentes secretos. No sé muy bien por qué, pero quedó así.</p>
{foto("2019-03-01-tangalooma-pose", "Cuatro compañeros con las manos en forma de pistola posando en una carpa de eventos con lámparas de cristal", "Los Ángeles de Tangalooma", ancha=True)}

<h2>Cuando se acaba el turno</h2>
<p>Lo mejor llega después. Quitarte la camisa blanca, ponerte un polo y unos vaqueros y pasar al otro lado de la barra. Jarras de cerveza, patatas para compartir y la misma gente con la que has trabajado ocho horas, pero ahora sin prisas.</p>
{foto("2019-03-01-tangalooma-cervezas", "Selfie con cinco amigos alrededor de una mesa llena de jarras de cerveza y patatas", "Ahora nos sirven a nosotros", ancha=True)}
<p>Algunas noches se alargan. Música, risas, alguna cerveza de más y conversaciones en tres o cuatro idiomas mezclados bajo las sombrillas de paja.</p>
{pareja(("2019-03-01-tangalooma-fuera-turno", "Con una amiga con dos vasos de cerveza en la terraza del bar", "Fuera de turno"), ("2019-03-01-tangalooma-noche-fiesta", "Con una amiga de noche bajo las sombrillas de paja, con el pulgar arriba", "Noches de isla"))}
<p>Hace cinco meses llegué pensando que no aguantaría aquí. Ahora lo que me cuesta es imaginarme el día que me vaya.</p>
<p class="remate">En la isla no tienes compañeros de trabajo. Tienes compañeros de vida.</p>
"""



def cuerpo_capitulo_59():
    return f"""
<p>Trabajar en una isla tiene una ventaja que no cambiaría por nada: cuando acabas, estás en una isla. No hay atascos, no hay metro, no hay que ir a ningún sitio. Sales del turno, te cambias, y en cinco minutos tienes los pies en la arena.</p>

<h2>Mi oficina de los días libres</h2>
<p>En la playa, delante del resort, hay unos pufs negros enormes junto a la red de voleibol. Ya los considero míos. Camiseta, bañador, gafas de sol, una lata fría en la mano y el ferry atracado al fondo, en el muelle. Podría pasarme así el día entero. Y algunos días lo hago.</p>
{foto("2019-03-15-tangalooma-puf", "Recostado en un puf en la arena junto a una palmera, con la red de voleibol, el muelle y el ferry al fondo", "Mi sitio en la playa", ancha=True)}
{pareja(("2019-03-15-tangalooma-puf-lata", "Sentado en el puf con una lata en la mano y el mar brillando al fondo", "Sin prisa"), ("2019-03-15-tangalooma-siesta", "Tumbado sin camiseta en el puf, con los ojos cerrados y una cerveza al lado", "Siesta oficial"))}

<h2>Playa con amigos</h2>
<p>Otras veces bajamos en grupo. Toallas en el césped delante del hotel, un cubo de hielo con latas en la arena, una botella de vino blanco y nadie mirando el reloj. Los mismos con los que discuto por quién repone las neveras, ahora tirados al sol sin hacer nada.</p>
{foto("2019-03-15-tangalooma-cesped", "Selfie en el césped con tres amigos en bañador, con el edificio del resort y palmeras detrás", "Toallas en el césped", ancha=True)}
{pareja(("2019-03-15-tangalooma-playa-cubo", "Selfie en la arena con dos amigos, un cubo de hielo y latas bajo una palmera", "Cubo de hielo y arena"), ("2019-03-15-tangalooma-vino", "Una cubitera con una botella de chardonnay y dos copas, con la playa y el mar turquesa detrás", "Vino con vistas"))}
{foto("2019-03-15-tangalooma-comida-mar", "Comiendo con una amiga en una terraza con palmeras y el mar turquesa detrás", "Comida con vistas al mar", ancha=True)}

<h2>Cenas y noches</h2>
<p>Por la noche, el plan casi siempre es el mismo y nunca cansa: cena con los compañeros, jarras de cerveza y sobremesas largas. Un restaurante chino con farolillos donde siempre acabamos pidiendo arroz frito, mesas redondas llenas de vasos y gente de cinco países distintos riéndose de lo mismo.</p>
{foto("2019-03-15-tangalooma-grupo-mesa", "Selfie con un grupo grande de amigos alrededor de una mesa redonda llena de jarras de cerveza", "La mesa grande", ancha=True)}
{pareja(("2019-03-15-tangalooma-chino", "Cenando con dos amigos en un restaurante chino al aire libre, uno de ellos con palillos", "Noche de chino"), ("2019-03-15-tangalooma-terraza", "Con tres amigas en una terraza con cervezas y platos", "Cervezas en la terraza"))}
{pareja(("2019-03-15-tangalooma-restaurante", "Selfie con una amiga con gafas en un restaurante con vigas rojas", "Antes de cenar"), ("2019-03-15-tangalooma-barra-amiga", "Selfie con una compañera con camisa hawaiana que apoya la barbilla en mi hombro", "Visita a la barra en mi día libre"))}
{foto("2019-03-15-tangalooma-noche", "Selfie nocturno con tres amigos en una terraza con luces, brindando con vasos y latas", "Noches que se alargan", ancha=True)}

<h2>Salir de la isla</h2>
<p>De vez en cuando también hay que salir. Coger el ferry, sentarse en la popa con el viento en la cara y ver cómo la isla se va haciendo pequeña: el bosque, la duna de arena blanca, el agua revuelta detrás del barco. Y lo bonito es que siempre sabes que vas a volver.</p>
{foto("2019-03-15-tangalooma-ferry", "Selfie en la popa del ferry con gafas de sol, con la estela blanca y la isla con una duna al fondo", "Rumbo a tierra firme", vertical=True)}

<h2>El momento del día</h2>
<p>Pero si tengo que quedarme con algo, es con la última hora de luz. Cuando la playa se vacía, las nubes se vuelven rosas sobre las palmeras y el agua se queda quieta. Me siento en la toalla, sin hacer nada, y pienso que dentro de unos años voy a echar muchísimo de menos esto.</p>
{pareja(("2019-03-15-tangalooma-atardecer", "Sentado en la toalla al atardecer con gafas de sol, con nubes rosas y palmeras detrás", "Nubes rosas"), ("2019-03-15-tangalooma-sonrisa", "Sonriendo en la arena al atardecer, con el resort y las palmeras al fondo", "Feliz"))}
<p class="remate">Trabajo en una isla. Y en mis días libres, vivo en ella.</p>
"""



def cuerpo_capitulo_60():
    return f"""
<p>Me queda poco en la isla y lo noto en cómo uso los días libres. Ya no me vale con tumbarme en el puf. Quiero hacer todo lo que todavía no he hecho. Así que hoy, kayak.</p>

<h2>Chaleco y remo</h2>
<p>Chaleco salvavidas rojo, un kayak morado y blanco, y la bahía por delante. El agua aquí es tan clara que, remando cerca de la orilla, ves la arena del fondo como si no hubiera agua. Al fondo, el muelle con el ferry, las barcazas que salen a ver los delfines y las motos de agua esperando turistas.</p>
{pareja(("2019-03-30-tangalooma-kayak-pie", "De pie en la arena con chaleco salvavidas y remo junto al kayak", "Listo para salir"), ("2019-03-30-tangalooma-kayak-amiga", "Una amiga con visera y chaleco posando con el remo junto al kayak", "Compañera de remo"))}
{foto("2019-03-30-tangalooma-kayak-agua", "Una amiga con chaleco empujando el kayak en el agua transparente, con una barcaza detrás", "Al agua", ancha=True)}
<p>Remar es más difícil de lo que parece. El kayak gira cuando no quieres, el remo salpica más de la cuenta y, al principio, avanzas más hacia los lados que hacia delante. Pero cuando le coges el truco, te alejas de la orilla y ves la isla entera desde el agua, con la duna de arena asomando entre el bosque.</p>
{foto("2019-03-30-tangalooma-remando", "Remando en el kayak en aguas tranquilas, con la isla y veleros al fondo", "Bahía adentro", vertical=True)}
{pareja(("2019-03-30-tangalooma-kayak-orilla", "En el kayak junto a la orilla, con las cabañas del resort detrás", "Con el resort de fondo"), ("2019-03-30-tangalooma-kayak-sonrisa", "Sonriendo en el kayak con el remo, en mitad del agua turquesa", "Feliz en el agua"))}

<h2>La orilla</h2>
<p>Otros días, solo pasear. Descalzo por la orilla, con las gaviotas abriéndose a mi paso, las barcazas fondeadas y nubes enormes encima del mar. O apoyado en la barandilla de madera, mirando el agua sin pensar en nada.</p>
{pareja(("2019-03-30-tangalooma-baranda", "Apoyado en una barandilla de madera frente a la playa con barcazas en el mar", "Mirando el agua"), ("2019-03-30-tangalooma-gaviotas", "Paseando por la orilla entre gaviotas, con barcazas y la isla al fondo", "Entre gaviotas"))}
{pareja(("2019-03-30-tangalooma-cesped", "Selfie en el césped con dos amigas sobre toallas", "Toallas al sol"), ("2019-03-30-tangalooma-playa-amiga", "Sentado en la arena con una amiga, haciendo el signo de la paz, con el edificio del resort detrás", "Tarde de playa"))}

<h2>Cafés, portátil y cervezas</h2>
<p>Y entre playa y playa, cafés con el portátil abierto, auriculares al cuello y amigos que se asoman a la foto con el taco de billar en la mano. Empiezo a pensar en lo que viene después, en buscar el siguiente paso. Pero sin prisas: todavía estoy aquí.</p>
{pareja(("2019-03-30-tangalooma-cafe-grupo", "Selfie en la cafetería con el portátil y tres amigos detrás, uno con un taco de billar", "Café con público"), ("2019-03-30-tangalooma-cafe", "Selfie de una amiga riéndose conmigo detrás, con gorra y auriculares", "Pausa para el café"))}
{foto("2019-03-30-tangalooma-cervezas-mural", "Selfie con dos amigos y dos pintas delante de un mural de colores", "Cervezas con mural", ancha=True)}
{foto("2019-03-30-tangalooma-amigos-turno", "Con dos amigos, yo con camisa hawaiana y la placa del resort", "Visitas en mi turno", vertical=True)}
<p class="remate">Cuando sabes que algo se acaba, lo disfrutas el doble.</p>
"""


def cuerpo_capitulo_62():
    return f"""
<p>Hoy me voy de Tangalooma.</p>
<p>Llegué el 11 de septiembre con un currículum inventado, sin haber servido una copa en mi vida y con la sensación de que esto no era para mí. Casi seis meses después, me voy con la maleta llena de camisas hawaianas, un inglés que por fin sale solo y la cabeza llena de caras y nombres.</p>

<h2>El último atardecer</h2>
<p>Anoche bajé a la playa por última vez. El sol detrás de las nubes, el agua brillando, un velero a lo lejos y una barca fondeada cerca de la orilla. Me quedé de pie mirando el mar un buen rato, intentando guardármelo todo.</p>
{foto("2019-04-07-tangalooma-silueta", "Silueta de pie en la orilla mirando el mar, con el sol entre las nubes y una barca", "El último atardecer", ancha=True)}

<h2>En el muelle</h2>
<p>Esta mañana, el muelle. El ferry esperando y, en la madera, Isi, Kristy y Nina, que han venido a despedirme. Abrazos, risas y alguna lágrima disimulada detrás de las gafas de sol.</p>
<p>Ya dentro del ferry, con el cristal mojado por el agua, les hice la última foto. Ellas, riéndose al otro lado. Yo, con un nudo en la garganta.</p>
{foto("2019-04-07-tangalooma-despedida", "Isi, Kristy y Nina riéndose en el muelle, vistas a través del cristal mojado del ferry", "Isi, Kristy y Nina, desde el ferry", ancha=True)}

<h2>Lo que me llevo</h2>
<p>Me llevo a René, que se arriesgó con un camarero sin experiencia. Me llevo a Erica, a Lochie, a Isabelle, a Storm, a Charlie, a Dominic, a Jackson. Me llevo a Isi, a Kristy y a Nina en el muelle. Me llevo las comidas en el comedor de la tortuga, las cervezas al acabar el turno, el puf de la playa, el kayak y los atardeceres rosas.</p>
<p>Y me llevo una lección: a veces, lo que al principio parece que no es para ti acaba siendo justo lo que necesitabas.</p>
<p class="remate">Llegué pensando que no aguantaría seis meses. Me voy deseando quedarme seis más.</p>
"""



def cuerpo_capitulo_61():
    return f"""
<p>Quedan pocos días. Y antes de que se me olvide cómo era esto, quiero dejarlo escrito y fotografiado. No la barra, ni los turnos, ni las fiestas. El sitio. La isla en la que me he despertado cada mañana durante casi seis meses.</p>

<h2>Una playa de postal</h2>
<p>Moreton Island es casi toda arena. La playa de Tangalooma es larguísima y blanca, con palmeras, césped junto al paseo, el bosque subiendo por la colina al fondo y el agua de un azul que cambia con cada nube. Delante, el resort, con sus banderas australianas ondeando sobre la arena.</p>
{foto("2019-04-05-moreton-playa-alto", "La playa de Tangalooma vista desde arriba, con palmeras, césped, una carpa morada y la colina de bosque al fondo", "La playa, desde arriba", ancha=True)}
{foto("2019-04-05-moreton-resort", "El edificio del resort frente a la arena, con carpas blancas, banderas australianas y bosque detrás", "Mi lugar de trabajo, visto desde la arena", ancha=True)}

<h2>Los vecinos</h2>
<p>Aquí los vecinos más fieles no son personas. Son los pelícanos. Se plantan en la orilla con sus picos enormes, rodeados de cormoranes blancos y negros, y se quedan ahí como si la playa fuera suya. Que, en realidad, lo es. Algunos días hay unos pocos; otros, decenas, tomando el sol todos juntos.</p>
{foto("2019-04-05-moreton-pelicanos-sol", "Decenas de pelícanos y cormoranes en la arena blanca junto al agua turquesa, con barcos y la isla al fondo", "La playa es suya", ancha=True)}
{foto("2019-04-05-moreton-pelicanos", "Un grupo de pelícanos y cormoranes en la orilla en un día nublado, con la playa curvándose al fondo", "Reunión en la orilla", ancha=True)}
<p>Y a veces, al bajar la marea, aparecen estrellas de mar en la arena mojada. Una detrás de otra, como si alguien hubiera ido dejando un camino.</p>
{foto("2019-04-05-moreton-estrellas", "Varias estrellas de mar sobre la arena mojada, una de ellas roja y blanca en primer plano", "Un camino de estrellas", vertical=True)}

<h2>Los atardeceres</h2>
<p>Pero lo que más voy a echar de menos son los atardeceres. Tangalooma mira hacia tierra firme, así que el sol se pone cada tarde sobre la bahía. Y cada día es distinto: a veces blanco y brillante sobre el agua, a veces rosa, a veces naranja, a veces con nubes de tormenta y un solo rayo de luz colándose entre ellas.</p>
{foto("2019-04-05-moreton-cielo-rosa", "Nubes rosas y naranjas sobre la bahía al atardecer, con siluetas de gente sentada en la orilla", "El cielo, ardiendo", ancha=True)}
{pareja(("2019-04-05-moreton-atardecer-rosa", "El sol rosa tocando el horizonte del mar, con olas suaves y gaviotas en la orilla", "Rosa"), ("2019-04-05-moreton-reflejo", "El sol entre nubes oscuras reflejado en el mar y en la arena mojada", "Reflejos"))}
{pareja(("2019-04-05-moreton-muelle-atardecer", "Barcos fondeados y el muelle con el ferry al atardecer", "El muelle, al caer el sol"), ("2019-04-05-moreton-sol-barca", "El sol brillante sobre el mar con una barca y un velero a lo lejos", "Una barca bajo el sol"))}
{foto("2019-04-05-moreton-nubes-muelle", "Vista desde lo alto de la playa con el muelle, los kayaks y nubes grandes sobre la bahía al atardecer", "Desde la terraza, la última luz", ancha=True)}
<p>Muchas noches, al acabar el turno o en mis días libres, bajaba a la arena solo para ver esto. Gente sentada en la orilla, en silencio, mirando lo mismo. Y yo pensando siempre lo mismo: qué suerte he tenido de vivir aquí.</p>
<p class="remate">Seis meses en el paraíso. Y no me he cansado ni un solo día.</p>
"""


def cuerpo_capitulo_49():
    return f"""
<p>Llevo dos días en Moreton Island y todavía no he empezado a trabajar en serio. Así que hoy he hecho lo que me pide el cuerpo cada vez que llego a un sitio nuevo: buscar el punto más alto y subir.</p>
<p>Aquí ese punto se llama Mount Tempest. En la lengua de los pueblos originarios de la isla, Moogar Bippo. Y no es una montaña de roca: es arena. Una duna gigantesca, de unos 280 metros, cubierta de bosque. Dicen que es la duna costera más alta del mundo.</p>

{trayecto(["Tangalooma", "Middle Road", "Mount Tempest"], 2, estoy=True)}

<h2>Subir por la arena</h2>
<p>He ido solo. Sin grupo, sin guía, con agua, gorra y la mochila pequeña. La isla no tiene carreteras de asfalto: todo son pistas de arena para todoterrenos que cruzan el bosque de lado a lado. El sendero sube por la duna entre eucaliptos y matorral, con escalones de madera en los tramos más empinados.</p>
<p>Subir por arena cansa el doble. Cada paso se hunde un poco y las piernas lo notan. Pero en el silencio del bosque, con el calor apretando y nadie alrededor, he vuelto a sentir esa sensación de las montañas de Nueva Zelanda: el camino, la respiración, y nada más.</p>

<h2>Arriba</h2>
<p>Y arriba, el premio. Un cartel azul de madera con el nombre y, detrás, toda la isla a mis pies. Bosque verde hasta donde alcanza la vista, manchas de arena blanca donde el viento ha dejado la duna desnuda, y el océano Pacífico al otro lado, con las olas rompiendo en una playa infinita.</p>
{foto("2018-09-13-tempest-cartel", "Cartel azul de madera de Mount Tempest (Moogar Bippo) con el bosque y el océano detrás", "Moogar Bippo", ancha=True)}
{foto("2018-09-13-tempest-costa", "El bosque de la isla y la costa este curvándose hacia el horizonte bajo un cielo azul con nubes", "La costa este, hasta el horizonte", ancha=True)}
<p>Desde aquí se entiende lo que es esta isla: una montaña de arena enorme en mitad del mar, cubierta de bosque. A un lado, la bahía tranquila donde está el resort. Al otro, el océano abierto, con olas de verdad.</p>
{foto("2018-09-13-tempest-duna-mar", "Una gran mancha de arena blanca entre el bosque junto a la playa y el océano", "Arena entre el bosque", ancha=True)}
{foto("2018-09-13-tempest-yo", "Sonriendo con gafas de sol en la cima, con el bosque y el océano detrás", "Primera cima en Australia", ancha=True, pos="40% 40%")}
<p>Me he quedado un buen rato arriba, solo, mirando. Dos días antes no sabía ni cómo se tiraba una cerveza. Ahora estaba en lo alto de la duna más alta del mundo, en una isla que iba a ser mi casa durante meses. Algo me decía que esto iba a salir bien.</p>
<p class="remate">Primera cima en Australia. Y la he subido por arena.</p>
"""


def cuerpo_capitulo_50():
    return f"""
<p>Trabajar en el resort tiene sus ventajas. Una de las mejores: los empleados podemos apuntarnos gratis a algunas de las excursiones que hacen los turistas. Y hoy, lunes, tocaba una que tenía muchas ganas de probar: sandboarding en el desierto.</p>
<p>Me he apuntado con Jess, una compañera china del resort. Nos hemos subido a un todoterreno y, tras un rato de pistas de arena por el bosque, el paisaje ha cambiado de golpe: ni un árbol, solo arena blanca hasta el horizonte. Parecía otro planeta. Y estábamos en la misma isla.</p>

{trayecto(["Resort", "Pista de arena", "Las dunas"], 2, estoy=True)}

<h2>Una tabla con cara</h2>
<p>Nos han dado una tabla a cada uno. Nada de tablas de snowboard: un tablón de madera fina, liso por debajo, que alguien había decorado con una cara sonriente. Me ha parecido una buena señal.</p>
{foto("2018-11-05-desierto-jess", "Con Jess en la duna, los dos sujetando tablas de madera con caras sonrientes dibujadas", "Con Jess, listos para tirarnos", vertical=True)}

<h2>Subir, la parte dura</h2>
<p>Para bajar, primero hay que subir. Y subir una duna descalzo, con la tabla bajo el brazo, en fila india con el resto del grupo, cuesta muchísimo más de lo que parece. Cada paso hacia arriba, medio paso hacia abajo. La arena quema y la cima no llega nunca.</p>
{foto("2018-11-05-desierto-subida", "De espaldas subiendo descalzo la duna con la tabla, detrás de una fila de gente que llega a la cima", "En fila hacia arriba", ancha=True)}
{pareja(("2018-11-05-desierto-huellas", "Caminando descalzo por la arena blanca con camiseta de diana, dejando huellas", "Huellas en la arena"), ("2018-11-05-desierto-tabla", "De pie en la duna con la tabla bajo el brazo y el bosque al fondo", "Tabla en mano"))}

<h2>Y bajar en plancha</h2>
<p>Arriba, el guía te explica la técnica, que es muy sencilla: tumbado boca abajo sobre la tabla, la cabeza por delante, los codos arriba y los pies levantados. Te sujeta, te pregunta si estás listo… y te empuja.</p>
<p>Lo demás pasa en unos segundos. La arena te salta a la cara, la tabla coge una velocidad que no esperabas y abajo, muy abajo, el grupo se hace grande de golpe. Llegas al final con la boca llena de arena y una carcajada que no puedes parar.</p>
<p>Aquí está mi bajada:</p>
{video_diario("/assets/video/2018-11-05-sandboarding.mp4", "/assets/video/2018-11-05-sandboarding-poster.jpg", "Bajando la duna en plancha")}
{pareja(("2018-11-05-desierto-abajo", "Sentado al pie de la duna con la tabla, con el rastro de la bajada detrás", "Desde ahí arriba"), ("2018-11-05-desierto-caida", "Sentado en la arena saludando con la tabla clavada al lado", "Llegada con estilo. Más o menos."))}
<p>Hemos subido y bajado varias veces, hasta que las piernas han dicho basta. Dos meses en la isla y cada semana descubro un rincón nuevo. Hoy, un desierto.</p>
<p class="remate">Subir cuesta cinco minutos. Bajar, cinco segundos. Y vale cada paso.</p>
"""


def cuerpo_capitulo_51():
    return f"""
<p>Me estoy acostumbrando a esto de las excursiones gratis. Hoy, viernes, tocaba la del sur de la isla, y otra vez con Jess, mi compañera de aventuras del resort.</p>
<p>El transporte ya merece una foto: un autobús todoterreno enorme, con ruedas de camión y el delfín del resort pintado en el lateral. En Moreton no hay carreteras, así que el autobús va por la playa y por pistas de arena como si nada, botando entre los árboles.</p>
{foto("2018-11-30-safari-bus", "Autobús todoterreno blanco y azul del Tangalooma Island Resort aparcado en la arena de la playa", "Nuestro autobús para la arena", ancha=True)}

{trayecto(["Tangalooma", "Las dunas", "La costa sur"], 2, estoy=True)}

<h2>Dunas sobre el agua</h2>
<p>La primera parada ha sido para quitarse el aliento. Una duna de arena blanquísima que cae directamente sobre una bahía de agua turquesa, con bancos de arena dibujando formas en el fondo, veleros fondeados y la costa de enfrente al horizonte. Descalzos, subiendo por la arena caliente, hasta llegar arriba.</p>
{foto("2018-11-30-safari-subida-arbol", "Gente subiendo una duna blanca hacia un árbol solitario bajo un cielo azul intenso", "Subiendo hacia el árbol", ancha=True)}
{foto("2018-11-30-safari-trio", "Tres amigos posando con los brazos en alto en lo alto de la duna, con la bahía turquesa y veleros detrás", "Con Jess y un compañero de excursión", ancha=True)}
{pareja(("2018-11-30-safari-brazos", "Con los brazos abiertos en la duna, con el mar en calma detrás", "Así de grande"), ("2018-11-30-safari-espaldas", "De espaldas con los brazos en alto mirando la bahía desde la duna", "Esto no se acaba"))}
{foto("2018-11-30-safari-duna-bahia", "La ladera blanca de la duna bajando hacia el bosque y la bahía turquesa con veleros", "Arena, bosque y mar", ancha=True)}
{pareja(("2018-11-30-safari-mirando", "Con las manos en la cintura en la duna, mirando la bahía con un árbol retorcido detrás", "Mirando la bahía"), ("2018-11-30-safari-bancos-arena", "Bancos de arena y agua de distintos azules vistos desde lo alto de la duna", "Bancos de arena"))}

<h2>El fin del mundo</h2>
<p>Después, más al sur. Una laguna de agua tan clara que se veía la arena del fondo, y hemos cruzado andando con el agua por las rodillas. Al otro lado, una playa salvaje llena de árboles muertos, blancos como huesos, que el mar ha ido arrancando y dejando en la arena. Olas fuertes, viento y ni una persona.</p>
{pareja(("2018-11-30-safari-agua", "Cruzando una laguna de agua transparente con la mochila, con una lengua de arena al fondo", "Cruzando a pie"), ("2018-11-30-safari-troncos", "Sentado en un tronco blanco en una playa llena de árboles muertos y olas al fondo", "Playa de huesos blancos"))}
<p>Y de repente, cientos de pájaros. Gaviotas y otras aves posadas en la orilla, que levantaban el vuelo a la vez cuando nos acercábamos, como una nube blanca sobre el mar.</p>
{foto("2018-11-30-safari-pajaros", "De espaldas en la playa mientras cientos de gaviotas levantan el vuelo bajo un cielo de tormenta", "La nube de pájaros", ancha=True)}
{foto("2018-11-30-safari-selfie-playa", "Selfie de cuatro amigos en la playa salvaje con troncos blancos detrás", "La pandilla del safari", vertical=True)}

<h2>Una cerveza en el fin del mundo</h2>
<p>Para terminar, parada en un barecito del sur de la isla, de esos con mantel de flores, piñas colgando del techo y una diana en la pared. Una cerveza fría con Jess y dos compañeros de excursión con los que habíamos pasado el día riéndonos. Sus nombres se me han olvidado. El día, no.</p>
{foto("2018-11-30-safari-bar", "Selfie con Jess y dos compañeros de excursión en un bar con mantel de flores y cervezas", "Cerveza en el sur", vertical=True)}
<p class="remate">Vivo en la isla y todavía me sorprende. Eso dice mucho de la isla.</p>
"""


def cuerpo_capitulo_53():
    return f"""
<p>Hace un año, la Nochevieja la pasé en Auckland: cena con María y fuegos artificiales sobre la ciudad, celebrando el año nuevo doce horas antes que en casa. Este año vuelvo a estar en la otra punta del mundo, pero al otro lado de la barra. Me toca trabajar.</p>

<h2>Sombrero dorado y camisa blanca</h2>
<p>La última noche del año, en el resort, es de las más fuertes. Las cajas de Moët apiladas hasta el techo ya avisaban de lo que venía. A nosotros nos han dado un sombrero dorado de <em>Happy New Year</em> para ponernos con el uniforme, y así, con camisa blanca, placa y sombrero de fiesta, hemos pasado la noche sirviendo copas.</p>
{foto("2018-12-31-nochevieja-barra-equipo", "Con sombrero dorado detrás de la barra con Erica poniendo morritos, Mikki seria y un compañero detrás", "El equipo de la última noche del año", ancha=True)}
{pareja(("2018-12-31-nochevieja-mikki", "Con el sombrero de Happy New Year detrás de la barra con dos compañeras sonriendo y cajas de Moët", "Con Mikki, entre cajas de Moët"), ("2018-12-31-nochevieja-leah", "Con Erica y Leah, sonriendo detrás de la barra", "Con Erica y Leah"))}
<p>Erica, con sus labios rojos de siempre, Mikki con sus gafas, Leah… La barra a tope durante horas, cócteles, cervezas, champán, prisas y risas. De esas noches en las que no paras ni un segundo pero el tiempo vuela.</p>

<h2>Las doce</h2>
<p>Y cuando han dado las doce, la cuenta atrás, los gritos y los abrazos. Con los compañeros, con los huéspedes que llevaban toda la noche pidiéndonos copas, con gente a la que no conocía de nada. Sombreros de cucurucho, collares de flores hawaianas y la pista llena hasta muy tarde.</p>
{foto("2018-12-31-nochevieja-grupo", "Selfie nocturno con un grupo de amigos sonriendo, una con collar de flores y otro con sombrero de cucurucho", "¡Feliz 2019!", ancha=True)}
{pareja(("2018-12-31-nochevieja-chicas", "Selfie con tres amigas en la fiesta, una con un collar de flores de colores", "Collares de flores"), ("2018-12-31-nochevieja-abrazo", "Selfie abrazado a una amiga en la fiesta, con gente con sombreros de cucurucho detrás", "Abrazos de año nuevo"))}
{foto("2018-12-31-nochevieja-baile", "Selfie con una mujer sonriendo en la fiesta, con luces en el techo", "Bailando hasta tarde", ancha=True)}

<h2>2019</h2>
<p>Un año entero fuera de casa. 2018 empezó en Auckland, entre cocinas y turnos dobles. Siguió con la isla sur, los glaciares, el puenting, el paracaídas, el regreso, la despedida de Nueva Zelanda, Sídney, Brisbane… y termina aquí, en una isla de arena, con un sombrero dorado y rodeado de gente que hace cuatro meses no conocía.</p>
<p>No sé qué traerá 2019. Pero si se parece un poco a este, firmo ya.</p>
<p class="remate">Año nuevo, misma barra. Y la misma sonrisa.</p>
"""


def cuerpo_capitulo_54():
    return f"""
<p>Cuando trabajas en un resort ves pasar cada día a los turistas que se van de quads, de snorkel o de segway. Y un día te dices: ¿y por qué no yo? Hoy, día libre, Nina y yo hemos decidido ser turistas en nuestra propia isla.</p>

{trayecto(["Quads", "Snorkel", "Segways"], 0, estoy=True)}

<h2>Quads por las dunas</h2>
<p>Primero, los quads. Cascos plateados, gafas de sol, una explicación rápida y en marcha. Una hilera de quads rojos saliendo del resort, subiendo por pistas de arena entre el bosque hasta lo alto de las dunas.</p>
{pareja(("2019-01-22-dialibre-cascos", "Selfie con Nina con cascos plateados, ella sacando la lengua y haciendo el signo de la paz", "Listos para salir"), ("2019-01-22-dialibre-quads-fila", "Sentado en un quad rojo entre decenas de quads aparcados junto al resort", "Elige quad"))}
<p>Y arriba, la parada que hace que todo merezca la pena: la arena blanca, el bosque y, debajo, la bahía en todos los tonos de azul posibles, con veleros fondeados. Desde un quad. Con el motor todavía caliente.</p>
{foto("2019-01-22-dialibre-quads-mirador", "Con Nina en dos quads rojos en lo alto de la duna, con el mar turquesa y un velero detrás", "Con Nina, en lo alto de la duna", ancha=True)}
{pareja(("2019-01-22-dialibre-quads-selfie", "Selfie en el quad con Nina sonriendo detrás en otro quad, en una pista de arena", "En fila por la arena"), ("2019-01-22-dialibre-quad-yo", "Selfie en el quad con la duna y el mar turquesa detrás", "Vistas desde el manillar"))}

<h2>Snorkel en los naufragios</h2>
<p>Después, a remojo. Gafas, tubo y aletas, y a nadar hacia los barcos hundidos de Tangalooma, los mismos que vi mi primer día en la isla desde la orilla. Ahora, por fin, desde dentro del agua: hierro oxidado lleno de vida, peces de colores entrando y saliendo y el agua tan clara que parece que flotas en el aire.</p>
{pareja(("2019-01-22-dialibre-snorkel-toalla", "Gafas de snorkel amarillas y aletas azules sobre una toalla en la arena, con barcos y los naufragios al fondo", "Equipo listo"), ("2019-01-22-dialibre-snorkel-yo", "De pie en la orilla con gafas de snorkel, tubo y aletas, con barcos detrás", "Modo buzo"))}
{foto("2019-01-22-dialibre-pecios", "Los barcos hundidos de Tangalooma en el agua azul, con lanchas y motos de agua alrededor", "Los naufragios, mi zona de snorkel", ancha=True)}

<h2>Segways por la orilla</h2>
<p>Y para terminar, algo que no había probado nunca: segways. Dos ruedas enormes, un manillar y la sensación de que te vas a caer hacia delante hasta que descubres que basta con inclinarte un poco. Al rato, Nina y yo íbamos por la arena como si lleváramos años haciéndolo.</p>
{pareja(("2019-01-22-dialibre-segway-nina", "Con Nina en dos segways en la playa, con cascos negros, el mar y troncos detrás", "Con Nina, en segway"), ("2019-01-22-dialibre-segway-yo", "De pie en un segway en la playa con camiseta de diana y bañador de hojas, con el resort al fondo", "Dominando la máquina"))}
<p>Ha sido uno de esos días en los que no paras desde por la mañana hasta por la tarde. Y lo mejor: mañana, cuando vuelva a la barra y vea pasar a los turistas en quad, sabré exactamente lo bien que se lo están pasando.</p>
<p class="remate">Trabajo para los turistas. Pero hoy, por un día, el turista he sido yo.</p>
"""


def cuerpo_capitulo_55():
    return f"""
<p>Hace un año cumplía 31 en Auckland, con gorritos de fiesta y amigos que acababa de conocer. Hoy cumplo 32 en una isla de arena, y vuelvo a estar rodeado de gente que hace cinco meses no conocía. Algo me dice que este viaje me está enseñando a hacer familia allá donde llego.</p>

{trayecto(["Tangalooma", "Ferry", "Brisbane"], 0, estoy=True)}

<h2>Una tarta en el resort</h2>
<p>El día empezó, como casi todos, en el resort. Pero al final del turno apareció un plato con mi nombre escrito con sirope, rodeado de estrellas y con una porción de tarta en una esquina. Pequeño, sencillo y de esos detalles que te pillan con la guardia baja.</p>
{foto("2019-01-23-cumple-tarta", "Plato blanco con Happy Birthday Aitor escrito con sirope y una porción de tarta con chocolate", "Happy Birthday, Aitor", vertical=True)}

<h2>La sorpresa</h2>
<p>Y luego, la sorpresa de verdad. Mis amigos del resort habían alquilado un apartamento en Brisbane para celebrarlo todos juntos. Así que al día siguiente, todos al ferry, con gafas de sol verdes, caras de fiesta y ganas de ciudad.</p>
{foto("2019-01-23-cumple-ferry", "Selfie en el ferry con cuatro amigos, una con gafas de sol verdes y otro con la lengua fuera", "Rumbo a Brisbane", ancha=True)}
<p>Primera parada en tierra firme: burritos, nachos, guacamole y una cerveza para brindar. Lo básico.</p>
{foto("2019-01-23-cumple-comida", "Selfie comiendo burritos y nachos con cuatro amigos en una mesa de azulejos", "Comida mexicana para empezar", ancha=True)}

<h2>Un piso en las alturas</h2>
<p>Y luego, el apartamento. Planta altísima, ventanales de suelo a techo, el río Brisbane serpenteando abajo con veleros, el Story Bridge al fondo y la ciudad hasta las montañas. Después de meses en una habitación de personal en la isla, aquello me pareció un palacio. Así que hice lo que haría cualquiera: probar la cama, el sofá del balcón y el sillón con vistas.</p>
<p>Así entramos, con el móvil grabando:</p>
{video_diario("/assets/video/2019-01-24-apartamento.mp4", "/assets/video/2019-01-24-apartamento-poster.jpg", "Llegada al apartamento", vertical=True)}
{foto("2019-01-23-cumple-balcon", "De pie en el balcón con el río, veleros y la ciudad de Brisbane detrás", "Vistas de cumpleaños", ancha=True)}
{pareja(("2019-01-23-cumple-cama", "Tumbado en una cama de matrimonio con las manos detrás de la cabeza", "Comprobando la cama"), ("2019-01-23-cumple-sofa", "Sentado en un sofá del balcón con gafas de sol y las piernas cruzadas", "Y el sofá"))}
{foto("2019-01-23-cumple-ventanal", "Sentado en un sillón junto a un ventanal con el río y el Story Bridge al fondo", "Con el Story Bridge de testigo", ancha=True)}

<h2>Jacuzzi entre rascacielos</h2>
<p>El edificio tenía piscina y jacuzzi en una terraza, rodeados de rascacielos. Así que la tarde fue de burbujas, risas y reflejos dorados en los cristales de los edificios de enfrente. Y después, refrescos en la terraza mientras bajaba el sol.</p>
{pareja(("2019-01-23-cumple-jacuzzi-pie", "De pie junto al jacuzzi con camiseta blanca y bañador de hojas", "Antes de entrar"), ("2019-01-23-cumple-jacuzzi", "Dentro del jacuzzi entre burbujas, sonriendo", "Treinta y dos, en remojo"))}
{foto("2019-01-23-cumple-jacuzzi-amigos", "En el jacuzzi con dos amigos y rascacielos detrás", "Jacuzzi con vistas a los rascacielos", ancha=True)}
{foto("2019-01-23-cumple-terraza", "Selfie en la terraza del apartamento con cuatro amigos alrededor de una mesa con bebidas", "Tarde en la terraza", ancha=True)}

<h2>Y luego, la noche</h2>
<p>Camisa de rayas, zapatillas rojas y, cortesía de mis amigos, una pajarita gigante de lentejuelas y una escarapela de cumpleañero. Imposible pasar desapercibido. Foto de grupo en el sofá, cena y cervezas, y para terminar, una discoteca enorme llena de lámparas de cristal y luces azules.</p>
{foto("2019-01-23-cumple-sofa-grupo", "Cinco amigos riéndose en un sofá gris del apartamento antes de salir", "Antes de salir", ancha=True)}
{foto("2019-01-23-cumple-bar", "Con pajarita de lentejuelas y escarapela, con seis amigos en una mesa de un bar", "El cumpleañero, de etiqueta", ancha=True)}
{foto("2019-01-23-cumple-noche", "Selfie con la pajarita de lentejuelas y tres amigos bajo luz azul", "Ya de madrugada", ancha=True)}
{video_diario("/assets/video/2019-01-24-discoteca.mp4", "/assets/video/2019-01-24-discoteca-poster.jpg", "La discoteca y sus lámparas", vertical=True)}
<p>Hace un año, en Auckland, dije que sería un cumpleaños que no olvidaría. Este tampoco lo voy a olvidar. Lejos de casa, otra vez. Pero, otra vez, nada solo.</p>
<p class="remate">32 años, una pajarita de lentejuelas y una familia nueva. No se puede pedir más.</p>
"""


def cuerpo_capitulo_57():
    return f"""
<p>Desde la barra se ve el helipuerto: un trozo de césped junto al mar donde aterrizan y despegan, varias veces al día, los helicópteros que llevan a los turistas a ver la isla desde arriba. Llevaba meses mirándolos. Hoy, por fin, me ha tocado a mí.</p>

{trayecto(["Helipuerto", "Los naufragios", "Las dunas", "Helipuerto"], 1, estoy=True)}

<h2>Un helicóptero en la mano</h2>
<p>Antes de subir, la foto obligatoria: el helicóptero en el césped, el mar detrás y yo sosteniéndolo en la palma de la mano. Luego, cinturón, cascos con micrófono para hablar con el piloto y el ruido de las aspas cogiendo velocidad.</p>
{foto("2019-02-13-helicoptero-mano", "Selfie con gorra sosteniendo en perspectiva un helicóptero aparcado en el césped junto al mar", "Un helicóptero de bolsillo", vertical=True)}
{pareja(("2019-02-13-helicoptero-grupo-piloto", "Dentro del helicóptero con el piloto y dos amigos, todos con cascos y el pulgar arriba", "Con el piloto, listos"), ("2019-02-13-helicoptero-grupo", "Selfie en la cabina con dos amigos sonrientes con cascos detrás", "La tripulación"))}

<h2>Despegar</h2>
<p>El despegue es suave, casi sin darte cuenta: el césped se aleja, el resort se hace pequeño y, de repente, debajo solo hay agua. Y qué agua. Desde arriba la bahía tiene todos los azules posibles, del turquesa de la orilla al azul oscuro de mar adentro, con los bancos de arena dibujando manchas claras.</p>
{pareja(("2019-02-13-helicoptero-cabina", "Selfie con cascos en la cabina, con una amiga detrás y la costa y el mar turquesa por la ventana", "Ya volando"), ("2019-02-13-helicoptero-paz", "Selfie con cascos haciendo el signo de la paz con el mar turquesa y la isla por la ventana", "Paz desde el aire"))}

<h2>Los naufragios, desde arriba</h2>
<p>Y entonces, el momento que todos esperábamos. Los barcos hundidos de Tangalooma. Los vi el primer día desde la orilla, los recorrí con gafas de snorkel en mi día libre con Nina, y ahora los tenía debajo, enteros, en fila, oxidados, rodeados de arrecife oscuro y de arena clara. Desde el aire se entiende lo que son: una barrera de hierro que protege la playa del resort.</p>
{foto("2019-02-13-helicoptero-pecios-cenital", "Vista cenital de los barcos hundidos en hilera junto a la playa blanca, con autobuses aparcados en la arena", "La hilera de naufragios", ancha=True)}
{pareja(("2019-02-13-helicoptero-pecios-vertical", "Los naufragios y la playa curva vistos desde arriba, con el bosque junto a la arena", "La curva de la playa"), ("2019-02-13-helicoptero-costa", "La costa de la isla con dunas blancas, el bosque y los naufragios en el agua turquesa", "Dunas, bosque y naufragios"))}
<p>Desde arriba también se ve la isla entera: el bosque cubriendo todo, las dunas blancas cayendo hasta la playa y, en una esquina, el resort, tan pequeño que cuesta creer que ahí dentro esté mi barra, mi habitación y mi vida de estos meses.</p>

<h2>El vuelo entero</h2>
<p>Lo grabé casi todo: el helipuerto antes de subir, el despegue sobre la playa, el vuelo por encima de las dunas y el aterrizaje de vuelta en el césped.</p>
{video_diario("/assets/video/2019-02-13-helicoptero.mp4", "/assets/video/2019-02-13-helicoptero-poster.jpg", "Despegue, vuelo y aterrizaje", vertical=True)}
<p>Han sido pocos minutos, pero de esos que se te quedan para siempre. Ahora, cada vez que vea despegar un helicóptero desde la barra, sabré exactamente lo que está viendo esa gente ahí arriba.</p>
<p class="remate">La isla ya me parecía bonita desde la arena. Desde el aire, me ha dejado sin palabras.</p>
"""


def cuerpo_capitulo_63():
    return f"""
<p>Se acabó. El contrato en Tangalooma ha terminado y, con él, una de las mejores etapas de este viaje. Pero no me vuelvo todavía. Ahora toca lo que llevaba meses planeando entre turno y turno: recorrer la costa este de Australia.</p>
<p>Y la primera parada no podía ser otra que Brisbane, la ciudad donde empezó todo esto de Australia en serio.</p>

{trayecto(["Tangalooma", "Brisbane", "Costa este"], 1, estoy=True)}

<h2>Las letras de la ciudad</h2>
<p>Lo primero, un paseo junto al río. En la orilla de South Bank están las letras gigantes de BRISBANE, cada una pintada de una forma distinta, con niños trepando por ellas y los rascacielos del centro detrás, encendiéndose de dorado con el atardecer. Hasta salía la luna entre los edificios.</p>
{foto("2019-03-07-brisbane-letras", "Las letras gigantes de colores de BRISBANE junto al río, con niños trepando y los rascacielos al atardecer", "Brisbane, en letras grandes", ancha=True)}

<h2>Lochie y Mikki</h2>
<p>La isla se queda atrás, pero no todo. Lochie y Mikki, compañeros del resort, también estaban en Brisbane, y nos hemos juntado para una cerveza delante de un mural enorme. Fuera de la barra, sin uniforme y sin placas con el nombre. Como amigos de toda la vida.</p>
{foto("2019-03-07-brisbane-cervezas", "Selfie con dos amigos, uno con gorra y otra con gafas, con pintas de cerveza delante de un mural de colores", "Cervezas fuera de la isla", ancha=True)}
<p>Y por la noche, a una azotea con vistas a toda la ciudad: los rascacielos iluminados, el Story Bridge pintado de morado y las luces de los coches allá abajo.</p>
{foto("2019-03-07-brisbane-azotea", "Con Lochie en una azotea de noche, con los rascacielos iluminados y el Story Bridge en morado", "Con Lochie, Brisbane de noche", ancha=True)}

<h2>Fran y Javi</h2>
<p>Y luego, un reencuentro con acento chileno. Fran y Javi, amigos de Growpro de mis primeros meses en Brisbane, también seguían por aquí. Una mesa redonda en un bar, velas, gin-tonics, risas en tres idiomas y la sensación de que, aunque vas y vienes, la gente que conoces por el camino se queda.</p>
{foto("2019-03-07-brisbane-bar", "Con Fran, Javi y Lochie alrededor de una mesa redonda de madera en un bar, con copas y una vela", "Con Fran, Javi y Lochie", ancha=True)}
{foto("2019-03-07-brisbane-lochie", "Selfie sonriendo con Lochie, que levanta el pulgar, en un bar oscuro", "Última de la noche", ancha=True)}
<p>En un par de días empieza otra cosa: la costa este entera por delante. Pero esta noche era para despedirme de Brisbane como se merece. Con amigos.</p>
<p class="remate">Cierro una isla, abro una costa. Y sigo sin estar solo.</p>
"""


def cuerpo_capitulo_64():
    return f"""
<p>Hoy he cogido un avión hacia el norte. Dejo Brisbane atrás y aterrizo en Cairns, en el Queensland tropical: calor pegajoso, montañas cubiertas de selva y un cielo que no termina de decidir si va a llover o no.</p>

{trayecto(["Tangalooma", "Brisbane", "Cairns", "Costa este"], 2, estoy=True)}

<h2>Al otro lado de la barra</h2>
<p>Me quedo hasta el día 11 en un resort. Y tiene gracia: después de meses sirviendo copas a huéspedes en Tangalooma, ahora el huésped soy yo. Habitación con cama enorme, sábanas blancas recién puestas y una puerta corredera que da a un jardín lleno de plantas tropicales. Dejo la maleta en una esquina y me quedo un rato mirándolo todo.</p>
{foto("2019-03-09-cairns-habitacion", "Habitación de hotel con una cama grande de sábanas blancas, la maleta en una esquina y una puerta corredera abierta al jardín tropical", "Esta vez, la habitación es para mí", ancha=True)}
<p>Y por la mañana, desayuno frente a la piscina: huevos revueltos, beicon, tostada, fruta y zumo. El suelo de la terraza todavía brilla por la lluvia de la noche, y entre las palmeras se ve el agua turquesa de la piscina con las tumbonas vacías. Nadie me pide nada. Nadie me espera en la barra. Solo yo y el café, sin prisa.</p>
{foto("2019-03-09-cairns-desayuno", "Desayuno con huevos revueltos, beicon, tostada, fruta y zumo en una mesa de madera frente a una piscina entre palmeras", "Desayuno con vistas a la piscina", vertical=True)}

<h2>La Esplanade</h2>
<p>Cairns se vive en su paseo marítimo, la Esplanade: césped, palmeras y esculturas frente al mar. Me siento junto a una de ellas, una raya plateada que sale de una ola enorme de acero azul y espejo. Al fondo, las montañas verdes que rodean la ciudad.</p>
{foto("2019-03-09-cairns-escultura", "Sentado junto a una escultura metálica de una raya plateada y una ola azul en la Esplanade de Cairns, con palmeras y montañas al fondo", "La raya y la ola", ancha=True)}

<h2>La bahía, vacía</h2>
<p>Con la marea baja, el mar se retira tanto que la bahía se convierte en una llanura de arena mojada. Camino hasta donde puedo y me quedo de pie, mirando las montañas medio tapadas por las nubes. El cielo, cargado, de un azul casi violeta.</p>
{foto("2019-03-09-cairns-marea", "De espaldas en la arena mojada de la bahía de Cairns con marea baja, frente a montañas verdes bajo nubes cargadas", "Cuando el mar se va", ancha=True)}
<p>No es el Cairns de postal, con sol y agua turquesa. Pero me gusta así. Gris, húmedo y tranquilo, como si la ciudad también se estuviera tomando un descanso.</p>
<p class="remate">Meses sirviendo a los demás. Tres días para que me sirvan a mí.</p>
"""


def cuerpo_capitulo_65():
    return f"""
<p>Por fin. Héctor ya está aquí.</p>
<p>Lo teníamos todo planeado: él venía desde España y empezábamos juntos el viaje por la costa este. Pero el viaje se le complicó y llegó con cinco días de retraso. Cinco días que yo he pasado entre Brisbane y Cairns, haciendo tiempo. Hoy, por fin, lo he visto salir por la puerta del aeropuerto.</p>

{trayecto(["Cairns", "Port Douglas", "Daintree", "Costa este"], 1, estoy=True)}

<h2>Nuestra casa sobre ruedas</h2>
<p>Ni tiempo para deshacer maletas. Del aeropuerto, directos a recoger la furgoneta: una Mercedes que hemos alquilado para recorrer la costa durante semanas. Va a ser nuestra casa, nuestro coche y nuestro salón. Cargamos las mochilas, ajustamos los espejos y, antes de que acabe el día, ya estamos en la carretera rumbo al norte.</p>

<h2>Port Douglas</h2>
<p>La primera parada es Port Douglas, un pueblo pequeño a una hora de Cairns. Y aquí el cielo, por fin, se ha despejado. Agua quieta, palmeras, montañas al otro lado de la bahía y un viejo muelle de madera con una casita blanca encima, como sacada de una postal.</p>
{foto("2019-03-11-portdouglas-muelle", "Un viejo muelle de madera con una casita blanca sobre el agua tranquila, con palmeras a la derecha y montañas al fondo", "El muelle de Port Douglas", ancha=True)}
<p>Me quedo un rato mirándolo. Después de días de nubes en Cairns, este azul sienta de maravilla.</p>
{foto("2019-03-11-portdouglas-yo", "De espaldas en la orilla mirando el muelle de madera con la casita blanca y las palmeras", "Por fin, cielo azul", ancha=True)}

<h2>Primera noche</h2>
<p>Seguimos hacia el norte y paramos a dormir cerca del Daintree Rainforest. Primera noche en la furgoneta, con la selva a un paso y los ruidos de la noche tropical alrededor. Mañana nos metemos dentro.</p>
<p class="remate">Cinco días esperándolo. Y en cinco horas ya estamos en la carretera.</p>
"""

def cuerpo_capitulo_66():
    return f"""
<p>Dicen que el Daintree es la selva tropical más antigua del mundo. Hoy la hemos recorrido, y lo creo.</p>

{trayecto(["Cairns", "Port Douglas", "Daintree", "Cairns"], 2, estoy=True)}

<h2>Dentro de la selva</h2>
<p>Pasarelas de madera que se meten entre árboles altísimos, lianas, helechos del tamaño de una persona y una humedad que se te pega a la piel. Todo es verde. Todo cruje, gotea o se mueve.</p>
{foto("2019-03-12-daintree-pasarela", "De espaldas con mochila y gorra caminando por una pasarela de madera entre árboles altos y helechos gigantes", "Pasarela adentro", ancha=True)}
{foto("2019-03-12-daintree-baranda", "Sentado en una barandilla de madera con gorra granate, mirando hacia la selva", "Un respiro entre los árboles", ancha=True)}

<h2>El río</h2>
<p>Después, un barco por el río Daintree. Agua marrón, orillas cerradas de manglares y la sensación constante de que algo te está mirando desde la orilla. Porque algo te está mirando.</p>
{foto("2019-03-12-daintree-barco", "Sentado en el barco con la gorra en la mano, mirando la orilla de manglares del río", "Atento a la orilla", ancha=True)}
<p>Los manglares forman túneles sobre el agua, con raíces que se clavan en el río como patas.</p>
{foto("2019-03-12-daintree-manglar", "Un canal de agua tranquila entre manglares que forman un túnel verde", "El túnel verde", ancha=True)}

<h2>El primer cocodrilo</h2>
<p>Y entonces, en la orilla, entre ramas y sombra: un cocodrilo. Tumbado en la arena, quieto, con la boca abierta enseñando los dientes. Salvaje. A unos metros del barco. Lo había visto mil veces en documentales, pero no es lo mismo. Nadie habla. Solo se oyen las cámaras.</p>
{foto("2019-03-12-daintree-cocodrilo", "Un cocodrilo con la boca abierta tumbado en la arena entre ramas en la orilla del río", "El rey del río", ancha=True)}
<p>Después de ese, empiezas a buscar en cada orilla. Y aparecen más, y otras sorpresas camufladas. Hay que fijarse bien.</p>
{pareja(("2019-03-12-daintree-cria", "Un cocodrilo pequeño tumbado en la arena entre las raíces de los manglares", "¿Lo ves? Hay un cocodrilo"), ("2019-03-12-daintree-rana", "Una rana verde escondida en una rama entre hojas sobre el río", "¿Y aquí? Una rana verde"))}

<p>Por la tarde volvemos a Cairns a pasar la noche. Mañana madrugo: me espera la Gran Barrera de Coral.</p>
<p class="remate">Ayer, la playa. Hoy, la selva y los cocodrilos. Mañana, el arrecife más grande del mundo.</p>
"""


def cuerpo_capitulo_67():
    return f"""
<p>Hoy tocaba uno de esos días que llevas marcados en la lista desde antes de salir de casa: la Gran Barrera de Coral. El arrecife más grande del mundo, a unas horas en barco de Cairns.</p>

{trayecto(["Cairns", "Gran Barrera de Coral", "Cairns"], 1, estoy=True)}

<h2>Vestido para la ocasión</h2>
<p>En el barco te dan un traje de licra azul de cuerpo entero, con capucha y todo, para protegerte del sol y de las medusas. Elegante no es. Pero aquí vamos todos igual, así que nadie se ríe de nadie. O nos reímos todos.</p>
{pareja(("2019-03-13-barrera-traje", "Selfie con traje de licra azul con capucha dentro del barco, señalando con el pulgar", "Uniforme de arrecife"), ("2019-03-13-barrera-gafas", "Selfie con el traje azul, gafas de buceo amarillas y tubo en la boca, con el pulgar arriba", "Listo para el agua"))}

<h2>El intento</h2>
<p>Mi plan era bucear. Con botella, de verdad, bajar hasta el coral. Las botellas estaban alineadas en la plataforma del barco, la tripulación preparada, el agua transparente.</p>
{foto("2019-03-13-barrera-plataforma", "Vista desde arriba de la plataforma del barco con una fila de botellas de buceo, dos tripulantes y gente haciendo snorkel en el agua turquesa", "La plataforma, desde arriba", ancha=True)}
<p>Pero no tengo experiencia, y una cosa es imaginarlo y otra muy distinta es estar ahí abajo, respirando por un regulador, con el agua apretando y el cuerpo pidiéndote salir. Lo intenté. De verdad que lo intenté. Pero no era fácil, y al final me sacaron.</p>
<p>Durante un momento me sentí un poco ridículo. Venir hasta aquí para no poder bajar.</p>

<h2>Con el tubo, mejor</h2>
<p>Y entonces me puse las gafas, el tubo, y me tiré al agua como todos los demás. Flotando, con la cara dentro del mar y el arrecife ahí debajo. Y ¿sabes qué? Fue suficiente. Más que suficiente.</p>
{foto("2019-03-13-barrera-mar", "Decenas de personas haciendo snorkel en el mar abierto, con el arrecife oscureciendo el agua y una boya amarilla en primer plano", "Mar abierto, arrecife debajo", ancha=True)}
<p>Mar abierto hasta el horizonte, sin tierra a la vista, y debajo, todo un mundo. No bajé hasta el fondo, pero lo vi desde arriba, a mi ritmo, sin miedo.</p>
<p class="remate">No buceé en la Gran Barrera. Pero estuve en ella. Y eso no me lo quita nadie.</p>
"""


def cuerpo_capitulo_68():
    return f"""
<p>Hoy empieza de verdad. Ya sin aeropuertos ni excursiones organizadas: Héctor, yo, una furgoneta y la costa este entera hacia el sur.</p>

{trayecto(["Cairns", "Mission Beach", "Costa este"], 1, estoy=True)}

<h2>Bienvenidos a casa</h2>
<p>Amanecemos en un camping lleno de palmeras, con césped verde y sol de verdad. Y yo no puedo con la emoción: me subo al estribo de la furgoneta y abro los brazos como si acabara de comprarme una mansión.</p>
{foto("2019-03-14-mission-furgoneta", "Subido al estribo de la furgoneta Mercedes blanca con los brazos abiertos, en un camping entre palmeras", "Nuestra mansión", ancha=True)}
<p>Porque eso es lo que es. Una Mercedes blanca con todo lo necesario para vivir: una caja en el techo, una cocina en el maletero con fregadero y grifo, un hornillo y cajones con platos, tazas y vasos. Así que, como buen propietario orgulloso, grabé la visita guiada. Héctor de anfitrión.</p>
{video_diario("/assets/video/2019-03-14-furgoneta.mp4", "/assets/video/2019-03-14-furgoneta-poster.jpg", "Visita guiada a la furgoneta", vertical=True)}

<h2>Una playa para nosotros</h2>
<p>Y luego, Mission Beach. Kilómetros de arena dorada, una fila interminable de cocoteros a un lado y el mar tranquilo al otro. Y casi nadie. Caminas y caminas, y la playa sigue.</p>
{foto("2019-03-14-mission-playa", "Una playa enorme de arena dorada casi vacía, bordeada de cocoteros, con el mar a la derecha y un cabo verde al fondo", "Kilómetros de arena", ancha=True)}
{foto("2019-03-14-mission-yo", "Caminando descalzo por la orilla de una playa desierta, con cocoteros y nubes al fondo", "Y la playa sigue", ancha=True)}
<p>Por fin tengo fotos con Héctor. Después de meses viendo a mis amigos de España solo a través de una pantalla, aquí estamos, paseando descalzos por la orilla como si fuera lo más normal del mundo.</p>
{foto("2019-03-14-mission-hector", "Con Héctor caminando descalzos por la arena mojada, riéndonos, con cocoteros y el mar detrás", "Con Héctor, por fin", ancha=True)}
{foto("2019-03-14-mission-palmeras", "De pie bajo cocoteros altísimos y árboles frondosos, pequeño en comparación", "Bajo los cocoteros", ancha=True)}

<h2>La cerveza del final</h2>
<p>Y para acabar el día, a un bar. Dos botellas de XXXX Gold, cada una en su funda de corcho blanco para que no se caliente, que aquí el calor no perdona. Gafas de sol, la lengua fuera de Héctor y la sensación de que esto acaba de empezar.</p>
{foto("2019-03-14-mission-cervezas", "Selfie con Héctor brindando con dos botellas de cerveza en fundas blancas, los dos con gafas de sol", "Brindis de inicio de ruta", ancha=True)}
<p class="remate">Una furgoneta, un amigo y toda la costa por delante. No se me ocurre mejor plan.</p>
"""


def cuerpo_capitulo_69():
    return f"""
<p>Otra etapa de furgoneta hacia el sur y hoy toca Townsville, la ciudad más grande del norte de Queensland. Y aquí hay una cosa que no se puede dejar de hacer: subir a Castle Hill.</p>

{trayecto(["Cairns", "Mission Beach", "Townsville", "Costa este"], 2, estoy=True)}

<h2>La roca rosa</h2>
<p>Castle Hill es una mole de granito rosado que se levanta justo en medio de la ciudad, como si alguien la hubiera dejado ahí caer. Desde arriba se ve todo: las casas desparramadas entre árboles, la curva de la bahía con el agua turquesa y, enfrente, Magnetic Island, una isla entera de montañas verdes flotando en el mar.</p>
{foto("2019-03-15-townsville-vista", "Vista desde lo alto de Castle Hill: la ciudad de Townsville, una bahía curva de agua turquesa, un cabo verde y montañas al fondo", "Townsville a vista de pájaro", ancha=True)}
<p>Héctor y yo hacemos lo único que se puede hacer en un sitio así: levantar los brazos y gritar.</p>
{foto("2019-03-15-townsville-brazos-bahia", "Con Héctor con los brazos en alto en lo alto de Castle Hill, con la bahía y el cabo verde detrás", "Arriba del todo", ancha=True)}
{foto("2019-03-15-townsville-mirador", "Con Héctor con los brazos en alto en el mirador con barandilla, con la ciudad, el mar y Magnetic Island detrás", "Con Magnetic Island de fondo", ancha=True)}

<h2>Un rato en silencio</h2>
<p>Después de las fotos y el escándalo, me siento en la roca, descalzo, y me quedo un buen rato mirando. El mar, la isla, las nubes enormes moviéndose despacio. Hace una semana estaba sirviendo copas en Tangalooma. Hoy estoy aquí arriba, con un amigo de casa y una furgoneta esperándonos abajo.</p>
{foto("2019-03-15-townsville-roca", "Sentado descalzo en la roca rosa con gafas de sol, mirando la bahía turquesa, la ciudad y Magnetic Island", "Mirando lo que queda por delante", ancha=True)}
<p class="remate">Hay sitios a los que subes por las vistas. Y otros en los que, una vez arriba, te das cuenta de lo lejos que has llegado.</p>
"""


def cuerpo_capitulo_70():
    return f"""
<p>Seguimos hacia el sur y paramos en Airlie Beach, el pueblo desde el que salen los barcos hacia las Whitsundays, un puñado de islas en mitad del mar. Nos quedamos un par de noches. Y aquí me espera una sorpresa de las buenas.</p>

{trayecto(["Townsville", "Airlie Beach", "Whitsundays", "Costa este"], 2, estoy=True)}

<h2>Erica</h2>
<p>Erica, mi amiga canadiense, con la que trabajé en el resort de Tangalooma, también anda por aquí. Y ahora nos reencontramos lejos de la isla, en plena ruta. Así funciona esto: la gente que conoces viajando va apareciendo por el camino.</p>
<p>Así que nos apuntamos los tres a pasar el día en barco por las islas. Traje de neopreno, gafas y tubo, y a ver qué hay debajo del agua.</p>
{foto("2019-03-16-whitsundays-barco", "Selfie en el barco con Héctor y Erica, los tres con trajes de neopreno y gafas de buceo", "Los tres, listos para el agua", ancha=True)}
{foto("2019-03-16-whitsundays-isla", "Islas verdes con rocas en la orilla sobre un mar turquesa transparente, bajo un cielo azul", "El color del agua", ancha=True)}

<h2>Arena blanca</h2>
<p>Y luego, la playa. Una playa de arena tan blanca y tan fina que, descalzo, parece que pisas harina. El agua turquesa, barcos fondeados en la orilla, islas verdes alrededor y unas nubes enormes, de esas que parecen dibujadas.</p>
{foto("2019-03-16-whitsundays-playa", "Una playa de arena muy blanca con el mar turquesa, barcos fondeados, gente en el agua e islas al fondo bajo nubes grandes", "Arena como harina", ancha=True)}
<p>En un sitio así no se puede estar quieto. Así que nos pusimos a saltar. Una vez, otra, otra más, hasta que salió la foto buena.</p>
{foto("2019-03-16-whitsundays-salto", "Saltando con los brazos abiertos en una playa de arena blanca bajo nubes enormes", "Despegando", ancha=True)}
{pareja(("2019-03-16-whitsundays-salto-hector", "Héctor haciendo como que lanza un poder mientras yo salto en el aire", "Héctor y sus poderes"), ("2019-03-16-whitsundays-salto-erica", "Héctor, Erica y yo saltando en la arena blanca", "Ahora, los tres"))}

<h2>Un rato a solas con el mar</h2>
<p>Y después del escándalo, la calma. Sentarse en la orilla, dejar que el agua te llegue a los pies y mirar las islas a lo lejos sin pensar en nada.</p>
{pareja(("2019-03-16-whitsundays-orilla", "Sentado en la orilla mirando el mar y las islas, con nubes encima", "Sin pensar en nada"), ("2019-03-16-whitsundays-rodillas", "De rodillas en la arena blanca con gafas de sol, con el mar turquesa y barcos detrás", "Aquí me quedo"))}
<p class="remate">Un amigo de casa, una amiga del resort y una playa blanca en mitad del mar. Así sabe Australia en ruta.</p>
"""


def cuerpo_capitulo_71():
    return f"""
<p>Segundo día en Airlie Beach. Y el mundo de Tangalooma sigue apareciendo por el camino.</p>

{trayecto(["Townsville", "Airlie Beach", "Costa este"], 1, estoy=True)}

<h2>Kristy</h2>
<p>Kristy, compañera del resort, se ha venido a vivir aquí. La última vez que la vi fue en el muelle de la isla, junto a Isi y Nina, despidiéndome mientras el ferry se alejaba. Hoy nos juntamos otra vez, con Erica también. Abrazos, risas y ese momento raro de ver fuera de la isla, sin uniforme, a gente con la que has compartido turnos durante meses.</p>
{foto("2019-03-17-airlie-kristy-erica", "Selfie sonriendo con Kristy y Erica al sol, delante de una furgoneta", "Con Kristy y Erica", ancha=True)}

<h2>La furgoneta de colores</h2>
<p>Y la foto del día: una furgoneta pintada de arriba abajo con un arrecife de coral, peces y una tortuga enorme en el capó. Héctor asomado por la puerta, yo subido detrás, Erica sentada delante. Parecemos la portada de un disco de los setenta.</p>
{foto("2019-03-17-airlie-furgo-pintada", "Con Héctor y Erica posando en una furgoneta pintada con un arrecife de coral, peces y una tortuga, entre palmeras", "La banda del arrecife", ancha=True)}

<h2>Un baño y nada más</h2>
<p>El resto del día, sin planes. Un baño en la piscina, flotar un rato bajo las palmeras y dejar pasar las horas. Después de varios días seguidos de carretera y excursiones, se agradece.</p>
{foto("2019-03-17-airlie-piscina", "Bañándome solo en una piscina turquesa rodeada de palmeras", "Flotando", vertical=True)}
<p class="remate">Dejé la isla, pero la isla no me ha dejado a mí. Sigue apareciendo, en forma de amigos, en cada parada.</p>
"""


def cuerpo_capitulo_72():
    return f"""
<p>Si has trabajado en un bar en Queensland, conoces esta etiqueta amarilla con el oso polar. En la barra de Tangalooma, el ron Bundaberg era de lo que más se pedía: solo, con cola, en combinados. He perdido la cuenta de cuántas copas he servido.</p>
<p>Así que hoy, cuando la carretera nos ha traído a Bundaberg, no había discusión posible. Teníamos que conocer la fábrica.</p>

{trayecto(["Airlie Beach", "Bundaberg", "Costa este"], 1, estoy=True)}

<h2>La botella</h2>
<p>Lo primero que ves al llegar a la destilería, entre los edificios de ladrillo con el oso pintado en la fachada, es una botella gigante. La misma que yo cogía de la estantería cada noche, pero de varios metros de alto. Imposible no hacerse fotos.</p>
{foto("2019-03-18-bundaberg-yo", "Apoyado con gafas de sol en una botella gigante de ron Bundaberg delante de la destilería de ladrillo", "Por fin nos conocemos", ancha=True)}
{foto("2019-03-18-bundaberg-posando", "Con Héctor apoyados en la botella gigante, los dos con gafas de sol y una pierna doblada", "Pose de anuncio", ancha=True)}
<p>Y, cómo no, la foto absurda: los dos intentando mover la botella. Por si alguien se lo pregunta: no se movió.</p>
{foto("2019-03-18-bundaberg-empujando", "Con Héctor haciendo como que empujamos la botella gigante de ron Bundaberg", "Ni un centímetro", ancha=True)}
<p class="remate">Meses sirviéndolo desde el otro lado de la barra. Hoy, por fin, le he visto la cara a la botella.</p>
"""


def cuerpo_capitulo_73():
    return f"""
<p>Los últimos días se han ido entre carretera y arena. Y el mapa ya empieza a sonarme: estamos otra vez cerca de Brisbane, donde empezó todo esto.</p>

{trayecto(["Bundaberg", "Noosa", "Gold Coast", "Costa este"], 2, estoy=True)}

<h2>Noosa</h2>
<p>El día 18 paramos en Noosa, en la Sunshine Coast. Un pueblo de playa con paseo, césped, pandanos inclinados sobre la arena y agua azul. Sin plan: toalla al hombro, poncho de surfero y a la playa. Hay días de viaje que no necesitan más.</p>
{foto("2019-03-18-noosa-selfie", "Selfie con Héctor en el paseo de Noosa, él con una toalla al cuello y yo con poncho y gorra, con la playa detrás", "Día de playa en Noosa", ancha=True)}

<h2>Gold Coast</h2>
<p>Y luego, Gold Coast. Ya estuve aquí hace unos meses, un domingo con amigos de Brisbane, pero llegar en furgoneta, después de recorrer media costa, se siente distinto. La playa larguísima, los rascacielos asomándose a la arena, y yo saltando delante como si fueran míos.</p>
{foto("2019-03-20-goldcoast-salto", "Saltando en la arena de Gold Coast con los rascacielos y una torre altísima detrás", "Saltando delante de los rascacielos", ancha=True)}
<p>Más allá de los edificios, rocas negras, agua turquesa y surfistas esperando la ola. Me subo a una roca, abro los brazos y me quedo así un rato.</p>
{foto("2019-03-20-goldcoast-rocas", "De espaldas con poncho y los brazos abiertos sobre unas rocas negras frente al mar turquesa con surfistas", "Brazos abiertos", ancha=True)}

<h2>Aroa</h2>
<p>Y el reencuentro del día. Aroa, con la que compartí escapada a <a href="/experiencias/tres-noches-en-new-plymouth/">New Plymouth</a> en Nueva Zelanda, se ha mudado a Gold Coast. Así que, un año después y a miles de kilómetros de aquel viaje, nos sentamos a tomar algo en el camping bajo los eucaliptos, con Héctor. Como si nada.</p>
{foto("2019-03-20-goldcoast-aroa", "Selfie con Aroa y Héctor sentados bajo los eucaliptos en un camping", "Con Aroa y Héctor", ancha=True)}
<p class="remate">Nueva Zelanda, Tangalooma, España. Cada etapa me ha dejado amigos. Y en esta ruta, todos van apareciendo.</p>
"""


def cuerpo_capitulo_74():
    return f"""
<p>Hemos cruzado de Queensland a Nueva Gales del Sur y la primera parada es Byron Bay. Llevaba meses oyendo hablar de este sitio: surf, ambiente relajado, gente de todas partes. Y aquí viven ahora Adam y Rachel, dos compañeros del resort. Así que había plan.</p>

{trayecto(["Gold Coast", "Byron Bay", "Costa este"], 1, estoy=True)}

<h2>De día: el faro</h2>
<p>Subimos a Cape Byron, el punto más oriental de Australia continental. Desde arriba se ve toda la bahía: una playa larguísima curvándose hacia el horizonte, el agua turquesa y las montañas al fondo.</p>
{foto("2019-03-22-byron-bahia", "La bahía de Byron Bay vista desde lo alto: una playa larga y curva, agua turquesa y montañas al fondo bajo nubes", "La bahía desde arriba", ancha=True)}
<p>Abajo, en las rocas, decenas de surfistas esperando su ola. Aquí el surf no es un deporte, es un horario.</p>
{pareja(("2019-03-22-byron-surfistas", "Surfistas en el agua turquesa esperando olas junto a unas rocas", "Esperando la ola"), ("2019-03-22-byron-rocas", "Olas rompiendo con espuma blanca contra rocas oscuras en el mar", "Las rocas del cabo"))}
{foto("2019-03-22-byron-roca-yo", "Sentado de espaldas en una roca con camiseta de rayas, mirando a los bañistas y surfistas de la bahía", "Mirando el agua", ancha=True)}
<p>Y arriba del todo, el faro: blanco, impecable, con almenas como un castillo pequeño y la fecha grabada en la fachada, 1901.</p>
{foto("2019-03-22-byron-faro", "De pie delante del faro blanco de Cape Byron, con la fecha 1901 en la fachada y el cielo azul detrás", "El faro de Cape Byron", ancha=True)}
{foto("2019-03-22-byron-mirador", "Apoyado en una barandilla blanca con la bahía, la playa larga y las montañas detrás", "Asomado a la bahía", ancha=True)}

<h2>De noche: Adam y Rachel</h2>
<p>Al caer la tarde, el reencuentro. Adam y Rachel, del resort, en una terraza llena de gente, con Héctor. Brindis, risas y las anécdotas de la isla, que ya empiezan a sonar a batallitas.</p>
{foto("2019-03-22-byron-terraza", "Selfie en una terraza con Adam brindando con un vaso y Héctor, bajo sombrillas verdes", "Brindis en la terraza", ancha=True)}
{foto("2019-03-22-byron-rachel", "Con Rachel en un bar de noche, con un escenario y gente bailando al fondo", "Con Rachel", ancha=True)}

<h2>La fiesta de pintura</h2>
<p>Y luego, la locura. Una sala con luz negra, cubos de pintura fluorescente y una sola regla: no salir limpio. Te pintan la cara, te salpican la camiseta, tú salpicas a otros y en diez minutos todo el mundo brilla en rosa, verde y naranja.</p>
{foto("2019-03-22-byron-cara-pintada", "Sonriendo con la cara pintada con puntos fluorescentes bajo luz negra, con paredes salpicadas de pintura", "Primera capa", vertical=True)}
{foto("2019-03-22-byron-trio-pintura", "Con Rachel y Adam en la barra, los tres cubiertos de manchas de pintura fluorescente", "Los tres, sin salvación", ancha=True)}
{foto("2019-03-22-byron-sala-pintura", "Una sala con luz negra, paredes cubiertas de plástico pintadas con un arcoíris y gente salpicada de pintura", "La sala de la pintura", ancha=True)}
<p>De vuelta, ya de madrugada, con la camiseta, los vaqueros y hasta las zapatillas hechas un cuadro. Sin ninguna intención de quitármelo.</p>
{pareja(("2019-03-22-byron-calle", "En la calle de noche con la camiseta y los vaqueros llenos de manchas de pintura, con los pulgares arriba", "Obra de arte andante"), ("2019-03-22-byron-baile", "Bailando de noche con la ropa llena de pintura fluorescente", "El último baile"))}
<p class="remate">Byron Bay de día te calma. Byron Bay de noche te pinta. Las dos cosas, a la vez, son difíciles de olvidar.</p>
"""


def cuerpo_capitulo_75():
    return f"""
<p>Dejamos Byron Bay con la pintura todavía en las zapatillas y seguimos hacia el sur. Hoy, dos paradas que no podrían ser más distintas. Y las dos, de las que no se olvidan.</p>

{trayecto(["Byron Bay", "Blue Pools", "Emerald Beach", "Costa este"], 2, estoy=True)}

<h2>Blue Pools</h2>
<p>Las Blue Pools son pozas naturales encajadas entre rocas planas, a un paso del océano. A un lado, las olas rompiendo con fuerza contra las piedras. Al otro, agua quieta, transparente, en la que se ve cada roca del fondo. Como piscinas que el mar ha dejado ahí olvidadas.</p>
{pareja(("2019-03-23-bluepools-poza", "Una poza de agua transparente entre rocas planas, con olas rompiendo al fondo", "El mar, al otro lado"), ("2019-03-23-bluepools-rocas", "Pozas de agua quieta entre losas de roca, con un cabo verde al fondo", "Piscinas de roca"))}
{foto("2019-03-23-bluepools-brazos", "De espaldas con los brazos abiertos de pie en una roca dentro de una poza de agua cristalina, con el mar al fondo", "Agua de cristal", ancha=True)}
{foto("2019-03-23-bluepools-sentado", "Sentado en una roca dentro de la poza, junto a la pared de piedra, mirando el agua", "Sin prisa", ancha=True)}
<p>Y en una de las pozas, la de agua más profunda, el espectáculo: un acantilado de roca desde el que la gente se lanza al agua. Se asoman al borde, se lo piensan un segundo y saltan. El golpe contra el agua se oye desde lejos.</p>
{video_diario("/assets/video/2019-03-23-blue-pools.mp4", "/assets/video/2019-03-23-blue-pools-poster.jpg", "Salto desde el acantilado", vertical=True)}

<h2>Emerald Beach</h2>
<p>Por la tarde llegamos a Emerald Beach. Desde lo alto del cabo, una playa larga con olas suaves y el bosque detrás.</p>
{foto("2019-03-23-emerald-playa", "Una playa larga de arena con olas suaves y colinas de bosque detrás, vista desde un cabo con hierba", "Emerald Beach desde el cabo", ancha=True)}
<p>Pero lo que de verdad nos esperaba estaba en la hierba. Canguros. No uno ni dos: decenas. Salvajes, pastando tranquilamente entre las casas, en la colina, junto a la carretera, con el mar de fondo. Como si fuera lo más normal del mundo.</p>
{foto("2019-03-23-emerald-mar", "Decenas de canguros pastando en la hierba con el mar, una bahía y un cabo de rocas al fondo", "Canguros con vistas al mar", ancha=True)}
{foto("2019-03-23-emerald-colina", "Agachado en la hierba con canguros pastando detrás, en una colina con casas", "Los vecinos", ancha=True)}
{pareja(("2019-03-23-emerald-banderines", "Un grupo de canguros pastando junto a una cuerda con banderines naranjas, con casas detrás", "Entre las casas"), ("2019-03-23-emerald-dos", "Dos canguros de cerca, uno sentado mirando a cámara", "Nos miran"))}
<p>Y de repente, dos se ponen de pie, uno frente al otro, y empiezan a darse manotazos. Boxeo de canguros, en directo, delante de un buzón.</p>
{foto("2019-03-23-emerald-boxeo", "Dos canguros de pie, uno frente al otro, peleando con las patas delanteras junto a una carretera", "Combate en el barrio", ancha=True)}
<p>Me agacho despacio, sin hacer ruido, y uno se queda quieto a mi lado, mirando a la cámara como si posara. La foto más australiana de todo el viaje.</p>
{foto("2019-03-23-emerald-canguro-yo", "Agachado en la hierba junto a un canguro que mira a cámara, al atardecer", "Por fin, la foto", ancha=True)}
{foto("2019-03-23-emerald-acantilado", "De pie en lo alto del cabo con los brazos levantados al cielo, frente al mar al atardecer", "Gracias, Australia", ancha=True)}
<p class="remate">Pozas de cristal por la mañana, canguros al atardecer. Si alguien me pregunta qué es Australia, le enseño este día.</p>
"""


def cuerpo_capitulo_76():
    return f"""
<p>Ayer fueron los canguros. Hoy, por fin, tocaba el otro animal que todo el mundo espera ver en Australia. Y lo hemos visto de la mejor manera posible.</p>

{trayecto(["Emerald Beach", "Port Macquarie", "Diamond Head", "Costa este"], 1, estoy=True)}

<h2>Las piedras pintadas</h2>
<p>Port Macquarie nos recibe con un paseo junto a la desembocadura del río, protegido por un muro de rocas enormes. Y cada roca está pintada: nombres, fechas, banderas, dibujos, mensajes de gente que pasó por aquí y quiso dejar su huella. Un libro de visitas gigante, al aire libre.</p>
{foto("2019-03-24-macquarie-piedras", "Sentado en el muro de rocas pintadas con nombres, banderas y fechas, junto a la desembocadura del río", "El libro de visitas de piedra", vertical=True)}

<h2>El hospital de koalas</h2>
<p>Y luego, la visita que más ganas tenía de hacer: el hospital de koalas. Aquí traen a los que aparecen heridos, atropellados, enfermos o quemados, los curan y, si pueden, los devuelven a la naturaleza. En la entrada te recibe un koala de peluche gigante en silla de ruedas, con vendas en las patas y la cabeza llena de eucalipto. Imposible no sonreír.</p>
{foto("2019-03-24-macquarie-peluche", "Un koala de peluche gigante en silla de ruedas, con vendas en las patas y ramas de eucalipto en la cabeza", "El paciente de la entrada", vertical=True)}
<p>Dentro, los de verdad. Uno, agarrado a su tronco, nos mira con esa cara de no haber roto nunca un plato. Y entonces llega la cuidadora con una jeringa y se la acerca a la boca. Él la coge con la pata y se la bebe sin rechistar, como quien se toma un jarabe.</p>
{pareja(("2019-03-24-macquarie-koala-mira", "Un koala agarrado a un tronco mirando a cámara, entre hojas de eucalipto", "Paciente atento"), ("2019-03-24-macquarie-koala-jeringa", "Un koala tomando algo de una jeringa que le acerca una cuidadora", "Hora de la medicina"))}
<p>Otros simplemente hacen lo que mejor se les da: dormir. Dicen que se pasan así la mayor parte del día. Viéndolos, me lo creo.</p>
{pareja(("2019-03-24-macquarie-koala-rama", "Un koala sentado en una rama, agarrado a un palo, con eucaliptos altos detrás", "En su rama"), ("2019-03-24-macquarie-koala-duerme", "Un koala dormido abrazado a un tronco en su recinto", "Siesta"))}
<p>Y al salir, la sorpresa: mirando hacia arriba, en lo alto de un eucalipto, uno libre. Dormido en una horquilla, sin vallas ni cuidadores. Ojalá alguno de los de dentro acabe así.</p>
{foto("2019-03-24-macquarie-koala-salvaje", "Un koala dormido en la horquilla de un eucalipto alto, visto desde abajo contra el cielo azul", "Uno libre", ancha=True)}

<h2>Diamond Head</h2>
<p>Por la tarde, unos kilómetros al sur, Diamond Head. Un rincón de la costa donde la roca se rompe en paredes verticales y bloques enormes, con cantos rodados a los pies y el mar entrando entre las grietas. Desde dentro de una de esas hendiduras, el océano aparece enmarcado como en una ventana.</p>
{foto("2019-03-24-macquarie-diamond-hueco", "El mar visto entre dos paredes de roca, con cantos rodados y bloques de piedra en primer plano", "La ventana de roca", ancha=True)}
{pareja(("2019-03-24-macquarie-diamond-pared", "Apoyado en una pared de roca de colores, de pie sobre una cornisa", "Contra la pared"), ("2019-03-24-macquarie-diamond-rocas", "Bloques de roca dorada y cantos rodados junto al mar al atardecer", "Piedra y mar"))}
<p>Y para acabar, de pie sobre las rocas, mirando las olas entrar al caer la tarde.</p>
{foto("2019-03-24-macquarie-diamond-yo", "De espaldas sobre las rocas mirando el mar entre bloques de piedra al atardecer", "Mirando el mar entrar", ancha=True)}
<p class="remate">Canguros ayer, koalas hoy. Australia no deja de cumplir lo que promete.</p>
"""


def cuerpo_capitulo_77():
    return f"""
<p>Los kilómetros pasan y el mapa ya empieza a apuntar a Sídney. Pero antes, una parada en Newcastle.</p>

{trayecto(["Diamond Head", "Newcastle", "Sídney"], 1, estoy=True)}

<h2>La piscina de roca</h2>
<p>En la costa de Nueva Gales del Sur hay algo que no había visto en ningún otro sitio: piscinas construidas en la roca, a la orilla del mar. Se llenan con las olas y, cuando baja la marea, se quedan ahí, quietas, como una bañera gigante con vistas al océano.</p>
<p>La de hoy es de esas que te dejan mirando un buen rato. A un lado, el agua transparente, tan clara que se ven las algas y las rocas del fondo. Al otro, el mar abierto, azul oscuro, rompiendo contra el borde y salpicando por encima. Y entre los dos, solo una fila de postes oxidados con una cadena.</p>
{foto("2019-03-26-newcastle-poza", "De pie en el borde de una piscina excavada en la roca, con el agua transparente a un lado y las olas rompiendo en el mar al otro", "Entre la piscina y el océano", ancha=True)}
<p>Me quedo de pie en el borde, entre la calma y las olas, pensando que en pocos días se acaba la furgoneta, se acaba la costa y empieza otra cosa.</p>
<p class="remate">A un lado, el agua quieta. Al otro, el mar que no para. Así está siendo este viaje.</p>
"""


def cuerpo_capitulo_78():
    return f"""
<p>Hace más de ocho meses aterricé en Sídney sin saber qué iba a hacer con mi vida en Australia. Lo conté en <a href="/experiencias/sidney-y-ahora-que/">«Sídney, ¿y ahora qué?»</a>. Hoy vuelvo a la misma ciudad, pero por el otro lado: después de una isla, de un resort, de amigos nuevos y de toda la costa este en furgoneta.</p>
<p>Vamos a pasar aquí un par de días. Y había algo que no me podía ir sin hacer.</p>

{trayecto(["Cairns", "Costa este", "Sídney"], 2, estoy=True)}

<h2>Bondi</h2>
<p>Bondi Beach es probablemente la playa más famosa de Australia. Una media luna de arena con casas de colores colgadas en los acantilados a cada lado, y el agua siempre llena de surfistas esperando su ola.</p>
<p>Mi historia con el surf empezó en <a href="/experiencias/mi-primera-ola-en-piha/">Piha</a>, en Nueva Zelanda, cayéndome más veces de las que me levantaba. Desde entonces he visto surfistas en cada playa de esta costa: en Byron, en las rocas de Gold Coast, en todas partes. Y hoy me tocaba a mí.</p>
<p>Neopreno negro, una tabla blanca ya bastante castigada y un cielo gris que no invitaba mucho. Daba igual. Al agua.</p>
{foto("2019-03-27-bondi-tabla", "Con neopreno y una tabla de surf en la arena de Bondi Beach, con el pulgar arriba y las olas y las casas del acantilado detrás", "Listo para Bondi", ancha=True)}
<p>No voy a decir que pillé muchas olas. Pero las que pillé me supieron a gloria. Y al salir, empapado, la foto obligatoria delante del mural del paseo, con el nombre de la playa y sus coordenadas pintadas encima.</p>
{foto("2019-03-27-bondi-mural", "Con neopreno junto a la tabla delante de un mural de Bondi Beach con sus coordenadas, haciendo el signo de la paz", "Bondi, 33.8950°S", ancha=True)}
<p class="remate">Llegué a Sídney sin saber qué hacer. Vuelvo con una tabla bajo el brazo y toda la costa este a la espalda.</p>
"""


def cuerpo_capitulo_79():
    return f"""
<p>La primera vez que estuve en Sídney, hace ocho meses, recorría la ciudad con la cabeza en otra parte, pensando qué iba a hacer con mi vida. Hoy la recorro con calma, con Héctor y con toda la costa este a la espalda. Es la misma ciudad, pero yo ya no soy el mismo que llegó.</p>

{trayecto(["Costa este", "Bondi", "Sídney"], 2, estoy=True)}

<h2>El puente</h2>
<p>Empezamos por lo obligatorio: la bahía. Desde las escaleras de la Ópera, el Harbour Bridge enorme, con su arco de acero cruzando el agua, y los ferris yendo y viniendo entre barcos de carga y veleros. Es una de esas vistas que has visto mil veces en fotos y que, en persona, sigue impresionando.</p>
{foto("2019-03-28-sidney-puente", "Sentado en la barandilla junto a la Ópera, con el Harbour Bridge, un ferry y la bahía de Sídney detrás", "Con el Harbour Bridge de fondo", ancha=True)}

<h2>Hyde Park</h2>
<p>Después, un descanso en Hyde Park. Nos sentamos en el borde de una fuente con estatuas de bronce, chorros de agua y, al fondo, la catedral de St Mary, con sus torres de piedra que parecen sacadas de Europa.</p>
{foto("2019-03-28-sidney-fuente", "Con Héctor sentados en el borde de una fuente con estatuas de bronce, con la catedral de St Mary detrás", "Con Héctor en Hyde Park", ancha=True)}

<h2>Un masaje y una Volkswagen</h2>
<p>Semanas durmiendo en una furgoneta pasan factura a la espalda. Así que, en un mercado, nos dimos un capricho: un masaje. Tumbado boca abajo, con los ojos cerrados, por fin noté cómo se iban soltando los kilómetros de carretera.</p>
{foto("2019-03-28-sidney-masaje", "Tumbado boca abajo en una camilla mientras una masajista le da un masaje en la espalda", "Kilómetros fuera", ancha=True)}
<p>Y en el mismo mercado, una sorpresa con mensaje: una furgoneta Volkswagen clásica, azul y blanca, impecable. La nuestra no era tan bonita, pero nos ha llevado desde Cairns hasta aquí. No podía irme sin una foto con su abuela.</p>
{foto("2019-03-28-sidney-furgo", "De pie junto a una furgoneta Volkswagen clásica azul y blanca dentro de un mercado", "La abuela de nuestra furgoneta", ancha=True)}
<p class="remate">Sídney fue el principio de mi Australia. Ahora empieza a parecerse a un final.</p>
"""


def cuerpo_capitulo_80():
    return f"""
<p>Hoy dejamos la ciudad atrás y subimos a las Blue Mountains. Dicen que se llaman así por la neblina azulada que sale de los eucaliptos y flota sobre los valles. Desde lejos no lo terminas de creer. Desde arriba, lo entiendes.</p>

{trayecto(["Sídney", "Blue Mountains", "Sídney"], 1, estoy=True)}

<h2>Un mar de árboles</h2>
<p>El primer mirador te deja sin palabras. Un valle enorme, verde oscuro hasta donde alcanza la vista, encajado entre paredes de roca naranja que caen en vertical. No hay carreteras, no hay casas. Solo bosque, bosque y más bosque.</p>
{foto("2019-03-29-bluemountains-valle", "Un valle profundo cubierto de bosque de eucaliptos entre acantilados de roca naranja, bajo un cielo nublado", "Hasta donde alcanza la vista", ancha=True)}
{foto("2019-03-29-bluemountains-mirador-yo", "Apoyado en la barandilla de un mirador con el valle y los acantilados detrás", "Asomado al valle", ancha=True)}
{pareja(("2019-03-29-bluemountains-garganta", "Un paso entre dos paredes de roca naranja que enmarcan un valle de bosque y montañas al fondo", "La puerta del valle"), ("2019-03-29-bluemountains-acantilado", "Un acantilado de roca naranja y gris sobre un bosque denso, con el valle perdiéndose a la derecha", "Paredes de roca"))}

<h2>Agua entre helechos</h2>
<p>Después bajamos por los senderos. Y allí abajo, el paisaje cambia por completo: humedad, musgo, helechos gigantes y agua por todas partes. Pequeñas cascadas que gotean desde lo alto de la roca, arroyos que saltan de escalón en escalón y charcas de agua anaranjada.</p>
{pareja(("2019-03-29-bluemountains-goteo", "Una cascada fina cayendo por una pared de roca cubierta de helechos y musgo", "Gota a gota"), ("2019-03-29-bluemountains-goteo-ancho", "Agua cayendo desde una cornisa de roca sobre una charca naranja, rodeada de helechos", "Cortina de agua"))}
{foto("2019-03-29-bluemountains-arroyo", "Un arroyo bajando en pequeñas cascadas entre rocas con musgo y helechos", "El arroyo", ancha=True)}
<p>Y entonces, la grande. Una pared de roca negra y brillante por la que el agua resbala desde muy arriba. Para hacerse una idea del tamaño, hay que ponerse delante. Ahí estoy yo, diminuto, con los brazos en alto.</p>
{foto("2019-03-29-bluemountains-cascada-brazos", "Una cascada enorme bajando por una pared de roca oscura, con una persona diminuta con los brazos en alto a sus pies", "Para que se vea el tamaño", ancha=True)}
<p>Con el calor de la caminata, fuera camiseta. Un rato sentado mirando caer el agua y, cómo no, la pose de rigor.</p>
{pareja(("2019-03-29-bluemountains-cascada-sentado", "Sentado de espaldas sin camiseta en una roca mirando la cascada", "Mirando caer el agua"), ("2019-03-29-bluemountains-cascada-estrella", "De pie sin camiseta con los brazos abiertos delante de la cascada", "Pose de rigor"))}
{foto("2019-03-29-bluemountains-cascada-arriba", "Una cascada vista desde arriba cayendo por una roca dorada hacia el bosque", "Y desde arriba", ancha=True)}

<h2>Las Tres Hermanas</h2>
<p>Y para terminar, lo más famoso de estas montañas: las Tres Hermanas. Tres agujas de roca que se levantan al borde del acantilado, con el valle infinito detrás y la luz de la tarde pintándolas de naranja.</p>
{foto("2019-03-29-bluemountains-hermanas", "Las Tres Hermanas, tres agujas de roca naranja sobre un valle de bosque inmenso, con nubes y cielo azul", "Las Tres Hermanas", ancha=True)}
{foto("2019-03-29-bluemountains-hermanas-cerca", "Las Tres Hermanas de cerca, con una nube pequeña flotando sobre el valle", "Con una nube de compañía", ancha=True)}
<p>Las fotos de rigor: yo de brazos cruzados, como si esto fuera lo más normal del mundo. Y la última, con Héctor. Cinco días tarde llegó a Cairns. Pero ha estado en cada kilómetro de esta costa.</p>
{pareja(("2019-03-29-bluemountains-hermanas-yo", "De brazos cruzados en el mirador con las Tres Hermanas detrás", "Brazos cruzados"), ("2019-03-29-bluemountains-hermanas-hector", "Con Héctor en el mirador, con las Tres Hermanas y el valle detrás", "Con Héctor, en el último gran mirador"))}
<p class="remate">Empezamos en la selva de Daintree y ya casi tocamos el final. Entre medias, toda una costa.</p>
"""


def cuerpo_capitulo_81():
    return f"""
<p>Pregunta rápida: ¿cuál es la capital de Australia? Si has dicho Sídney, no te preocupes, yo también lo pensaba antes de venir. Es Canberra, una ciudad pensada y construida a propósito para ser capital, a medio camino entre Sídney y Melbourne. Y hoy nos ha tocado conocerla.</p>

{trayecto(["Sídney", "Blue Mountains", "Canberra"], 2, estoy=True)}

<h2>El Parlamento</h2>
<p>Lo primero, el Parlamento. Por fuera, una fachada blanca enorme, con columnas y un mástil gigantesco en lo alto del que ondea la bandera. Delante, una plaza con un mosaico de piedras de colores que forma círculos en el suelo.</p>
{foto("2019-03-30-canberra-fachada-yo", "De pie en la plaza de mosaico de piedras delante de la fachada blanca del Parlamento, con el mástil y la bandera arriba", "El Parlamento de Australia", ancha=True)}
{foto("2019-03-30-canberra-fachada-hector", "Con Héctor espalda con espalda delante del Parlamento, él con las gafas de sol en la frente", "Pose de campaña electoral", ancha=True)}
<p>Y lo mejor: se puede entrar. Te asomas desde la galería del público a las dos cámaras, vacías, con sus escaños perfectamente ordenados. Una es roja: el Senado.</p>
{pareja(("2019-03-30-canberra-senado-yo", "Apoyado en la barandilla de la galería con la sala roja del Senado detrás", "En el Senado"), ("2019-03-30-canberra-senado", "La sala del Senado vista desde arriba, con escaños rojos en semicírculo y la mesa central", "Todo en rojo"))}
<p>La otra es verde: la Cámara de Representantes, donde se sientan los diputados, gobierno a un lado y oposición al otro.</p>
{foto("2019-03-30-canberra-camara", "La Cámara de Representantes vacía, con escaños verdes en herradura, la mesa central y banderas australianas", "La Cámara, en verde", ancha=True)}
{pareja(("2019-03-30-canberra-camara-yo", "Sonriendo en la galería con la Cámara verde detrás", "Diputado por un día"), ("2019-03-30-canberra-camara-hector", "Con Héctor abrazados en la galería sobre la Cámara verde", "Con Héctor, en la galería"))}

<h2>El memorial de guerra</h2>
<p>Después, el Australian War Memorial. Un edificio de piedra con cúpula, un patio largo con un estanque, flores blancas, coronas en el suelo y, en las paredes, los nombres de miles de soldados australianos que no volvieron. Aquí se habla bajito sin que nadie te lo pida.</p>
{foto("2019-03-30-canberra-memorial-yo", "De pie junto al estanque del patio del memorial, entre arcadas de piedra y cipreses, con la cúpula al fondo", "El patio del memorial", ancha=True)}
<p>Dentro, un museo enorme que recorre las guerras en las que ha participado el país. Maquetas gigantes con cientos de figuras, trincheras, caballos, hasta un camello. Y al final, un helicóptero de verdad con un canguro pintado en el morro, iluminado como si acabara de aterrizar.</p>
{foto("2019-03-30-canberra-diorama", "Una maqueta enorme de una batalla, con soldados saliendo de las trincheras entre humo y el mar al fondo", "Una batalla en miniatura", ancha=True)}
{pareja(("2019-03-30-canberra-caballo", "Figura de un soldado arrodillado junto a un caballo ensillado en un paisaje pintado", "El soldado y su caballo"), ("2019-03-30-canberra-camello", "Un camello disecado con arreos de cuero en una vitrina", "Hasta un camello"))}
{foto("2019-03-30-canberra-helicoptero", "Un helicóptero militar verde con un canguro pintado en el morro, con figuras de soldados y fotos en blanco y negro proyectadas detrás", "El canguro del helicóptero", ancha=True)}

<h2>Canberra desde arriba</h2>
<p>Y para cerrar, subimos a una colina a las afueras para ver la ciudad entera. Y ahí entiendes Canberra: una línea recta. Desde el memorial sale una avenida roja que baja hasta el lago, lo cruza con la mirada y llega, al otro lado, hasta el Parlamento. Todo encaja, todo está pensado. Una ciudad dibujada con regla.</p>
{foto("2019-03-30-canberra-vista", "Canberra vista desde lo alto: el memorial abajo, una avenida roja recta hasta el lago y el Parlamento al otro lado, con montañas y nubes", "Una ciudad dibujada con regla", ancha=True)}
<p class="remate">Llevaba meses en Australia y no conocía su capital. Ya no me pillan con esa pregunta.</p>
"""


def cuerpo_capitulo_82():
    return f"""
<p>Ayer, la capital: trajes, escaños y piedra. Hoy, el cuerpo pedía otra cosa. Así que bajamos desde Canberra hasta la costa, hasta Eden, un pueblo pequeño casi en la esquina de abajo de Nueva Gales del Sur.</p>

{trayecto(["Canberra", "Eden", "Costa este"], 1, estoy=True)}

<h2>La bahía</h2>
<p>Desde lo alto de un mirador, entre árboles, aparece la bahía: una playa larguísima de arena dorada que se curva hasta perderse, olas suaves rompiendo en blanco y un mar que, con el sol de frente, brilla como si alguien hubiera tirado purpurina encima.</p>
{foto("2019-03-31-eden-bahia", "Una bahía enorme con una playa larga de arena dorada y el mar brillando con el sol, vista desde lo alto entre árboles", "El mar, brillando", ancha=True)}

<h2>Roca roja</h2>
<p>Y hacia el otro lado, la costa cambia. Acantilados de roca rojiza, casi rosa, que caen al agua entre arbustos, calas pequeñas escondidas abajo y un velero blanco solitario en mitad de todo ese azul.</p>
{foto("2019-03-31-eden-costa", "Una costa de acantilados de roca rojiza con vegetación, calas pequeñas y un velero en el mar azul", "Acantilados de roca roja", ancha=True)}
<p>Después de semanas de playas tropicales en Queensland, esta costa del sur tiene otro carácter. Más salvaje, más tranquila, menos gente. Y a mí me sigue sorprendiendo que, después de tantos kilómetros, el mar siempre encuentre una forma nueva de ser bonito.</p>
<p class="remate">Mil kilómetros de costa y todavía no me he cansado del mar.</p>
"""


def cuerpo_capitulo_83():
    return f"""
<p>Llegamos a Melbourne. Y con Melbourne, el final de algo.</p>
<p>Desde que Héctor aterrizó en Cairns hemos recorrido toda la costa este de Australia: selva, arrecife, islas, playas infinitas, montañas y una capital. Miles de kilómetros. Y aquí, en el sur, se acaba la ruta que habíamos planeado juntos.</p>

{trayecto(["Cairns", "Sídney", "Canberra", "Melbourne"], 3, estoy=True)}

<h2>Casetas de colores</h2>
<p>Pasamos aquí un par de noches. Y uno de los sitios que más me apetecía ver eran las casetas de playa de Brighton: una fila larguísima de casitas de madera, cada una pintada de un color distinto, mirando al mar con la ciudad al fondo.</p>
{foto("2019-04-01-melbourne-rocas", "De espaldas sobre las rocas de la orilla, con una fila de casetas de colores en la playa y los rascacielos de Melbourne al fondo", "Las casetas, desde las rocas", ancha=True)}
<p>Y entre todas, tenía que ser esta: la que lleva pintada la bandera australiana en la puerta. Después de casi nueve meses en este país, me pareció la foto perfecta.</p>
{pareja(("2019-04-01-melbourne-casetas-sentado", "Sentado en la escalera de una caseta con la bandera australiana, junto a casetas de colores", "La caseta de la bandera"), ("2019-04-01-melbourne-caseta", "Apoyado en la puerta de la caseta pintada con la bandera australiana", "Ya casi soy de aquí"))}
{foto("2019-04-01-melbourne-playa", "Una playa de arena larga y vacía bajo un cielo nublado, con los mástiles del puerto y los rascacielos de Melbourne al fondo", "La ciudad, al otro lado de la arena", ancha=True)}

<h2>Atardecer en la bahía</h2>
<p>Por la tarde, paseo junto al agua, con la luz dorada pegando en los barcos y la ciudad entera recortada al fondo. Una noria, un muelle largo, gente paseando y veleros fondeados.</p>
{foto("2019-04-01-melbourne-pantalan", "Caminando por un pantalán al atardecer, con un velero, un muelle largo y una noria al fondo", "Paseo dorado", ancha=True)}
{pareja(("2019-04-01-melbourne-barcos", "Veleros fondeados en la bahía con los rascacielos de Melbourne iluminados por el atardecer", "Barcos y rascacielos"), ("2019-04-01-melbourne-veleros", "Un puerto lleno de veleros con mástiles altos y la ciudad al fondo, al atardecer", "Un bosque de mástiles"))}
<p>Y debajo del muelle, escondido entre las rocas, una sorpresa: un pingüino. Pequeñito, despeinado, mirándonos como si los raros fuéramos nosotros.</p>
{foto("2019-04-01-melbourne-pinguino", "Un pingüino pequeño y despeinado de pie en la arena bajo un muelle de madera", "El vecino del muelle", ancha=True)}
<p>Y el sol cayendo sobre la bahía, naranja, enorme. El último atardecer de la ruta.</p>
{foto("2019-04-01-melbourne-puesta", "El sol poniéndose sobre la bahía con el cielo naranja y un reflejo dorado en el agua", "El último atardecer de la costa este", ancha=True)}
{foto("2019-04-01-melbourne-flinders", "La estación de Flinders Street con su cúpula verde, un tranvía y gente cruzando la calle", "Melbourne, en pleno centro", ancha=True)}

<h2>Y ahora, solo</h2>
<p>Héctor vuelve a España. Después de tres semanas compartiendo furgoneta, carretera y cervezas, toca despedirse. Se me hace raro pensar que mañana no estará en el asiento de al lado.</p>
<p>Yo me quedo. Tengo visado para trabajar hasta julio y ninguna idea clara de dónde estaré los próximos meses. Lo único que sé es lo que viene ahora: bajar por la Great Ocean Road, recorrer el sur de Australia y luego cruzar el desierto, durante unas semanas, hasta Darwin. Solo.</p>
<p>Da un poco de vértigo. Pero también es justo lo que vine a buscar.</p>
<p class="remate">Se acaba la costa este. Empieza el resto de Australia.</p>
"""


def cuerpo_capitulo_84():
    return f"""
<p>Héctor ya vuela hacia España. Y yo, por primera vez en semanas, estoy solo. Con una furgoneta, un mapa enorme por delante y una meta: Darwin, en la otra punta de Australia.</p>

{trayecto(["Melbourne", "Great Ocean Road", "Desierto", "Darwin"], 1, estoy=True)}

<h2>Otra vez, transfer car</h2>
<p>Ya lo hice en Nueva Zelanda, cuando me quedé <a href="/experiencias/atrapado-en-picton/">atrapado en Picton</a>: el <em>transfer car</em>. Empresas de alquiler que necesitan mover sus vehículos de una ciudad a otra y te los dejan si los llevas tú. Esta vez el trato es este: recojo una furgoneta en Melbourne y la tengo que entregar en Darwin. La gasolina la pago yo, pero me pagan los días que la tengo.</p>
<p>Así que tengo coche, tengo casa sobre ruedas y tengo unos cuantos miles de kilómetros por delante. No suena mal para alguien que no sabe dónde va a estar dentro de un mes.</p>

<h2>La carretera</h2>
<p>La primera parada es obligatoria: el arco de troncos que marca la entrada de la Great Ocean Road. La carretera se construyó como homenaje a los soldados que volvieron de la Primera Guerra Mundial, y hoy es una de las rutas costeras más famosas del mundo.</p>
{foto("2019-04-06-oceanroad-arco", "El arco de troncos de la Great Ocean Road sobre la carretera, con cipreses detrás", "La puerta de la carretera", ancha=True)}
{foto("2019-04-06-oceanroad-arco-yo", "Con gafas de sol delante del arco de troncos con el cartel de Great Ocean Road", "Empieza la ruta", ancha=True)}
<p>Y enseguida entiendes por qué. La carretera va colgada de la ladera, con el monte verde a un lado y el océano rompiendo contra las rocas al otro.</p>
{foto("2019-04-06-oceanroad-costa", "La carretera colgada en la ladera de una montaña verde sobre una costa de rocas con olas y agua turquesa", "Colgada sobre el mar", ancha=True)}
<p>Entre curva y curva, paro en un bosque de eucaliptos. Miro hacia arriba y ahí está: un koala, hecho una bola en la horquilla de un árbol, durmiendo como si el mundo no fuera con él. Salvaje y sin vallas.</p>
{foto("2019-04-06-oceanroad-koala", "Un koala dormido en la horquilla de un eucalipto alto, visto desde abajo", "Mi primer compañero de viaje", vertical=True)}

<h2>Los Doce Apóstoles</h2>
<p>Y luego, el plato fuerte. Los Doce Apóstoles: columnas de roca que se levantan del mar, separadas de unos acantilados enormes que el océano lleva miles de años mordiendo. Ya no quedan doce, el mar se ha ido llevando algunos. Pero los que quedan, a contraluz, con el sol reflejado en el agua, parecen de otro planeta.</p>
{foto("2019-04-06-oceanroad-apostoles-sol", "Los Doce Apóstoles a contraluz, columnas de roca en el mar junto a los acantilados con el sol entre nubes", "Los Apóstoles, a contraluz", ancha=True)}
{pareja(("2019-04-06-oceanroad-apostoles-bn", "Columnas de roca oscura en un mar plateado junto a una playa y acantilados", "En plata"), ("2019-04-06-oceanroad-apostoles-acantilado", "Los Apóstoles y el acantilado en sombra con un rayo de sol cruzando el cielo", "Rayo de sol"))}
<p>Al caer la tarde, la luz cambia y la roca se vuelve dorada.</p>
{foto("2019-04-06-oceanroad-dos-apostoles", "Dos columnas de roca dorada en el mar con olas blancas y acantilados al fondo, bajo nubes oscuras", "Dorados al atardecer", ancha=True)}
{pareja(("2019-04-06-oceanroad-acantilado-dorado", "Un acantilado amarillo iluminado por el sol sobre el mar, con gente en un mirador al fondo", "El acantilado"), ("2019-04-06-oceanroad-mirador-yo", "Apoyado en la barandilla del mirador con los Doce Apóstoles detrás", "Mirando lo que queda"))}

<h2>Loch Ard Gorge</h2>
<p>Un poco más allá, una cala escondida entre dos paredes de roca, con una playa pequeña al fondo y el mar entrando por la abertura. Bajo hasta la arena, las olas casi me llegan a las zapatillas y, solo, sin nadie que me haga la foto con prisas, levanto los brazos y miro al cielo.</p>
{foto("2019-04-06-oceanroad-gorge", "Una cala entre dos acantilados dorados con el mar entrando entre ellos", "Loch Ard Gorge desde arriba", ancha=True)}
{foto("2019-04-06-oceanroad-gorge-yo", "En la orilla de la cala con los brazos abiertos mirando al cielo, entre las dos paredes de roca", "Solo, y feliz", ancha=True)}
<p>Viajar solo da un poco de miedo al principio. Pero hay momentos, como este, en los que entiendes que no estás solo. Estás contigo.</p>
<p class="remate">Melbourne queda atrás. Darwin, a miles de kilómetros. Y entre medias, todo lo que me quede por descubrir.</p>
"""


def cuerpo_capitulo_85():
    return f"""
<p>Se acabó el mar. Después de la Great Ocean Road, la furgoneta ha girado hacia el interior, y kilómetro a kilómetro el verde ha ido desapareciendo. Primero campos, luego arbustos secos, y al final, solo tierra roja y un cielo enorme. Ha empezado el desierto.</p>

{trayecto(["Melbourne", "Great Ocean Road", "Coober Pedy", "Darwin"], 2, estoy=True)}

<h2>Mi casa, en mitad de la nada</h2>
<p>Paro en una explanada de grava, sin nada alrededor más que una roca y el horizonte, y le hago una foto a mi compañera de viaje: una furgoneta Mercedes blanca, todoterreno, que tengo que llevar hasta Darwin. Abajo, a la derecha, mi sombra haciendo la foto. Somos los dos solos.</p>
{foto("2019-04-09-cooberpedy-furgoneta", "Una furgoneta Mercedes blanca aparcada en una explanada de tierra junto a una roca, con el desierto plano al fondo y la sombra del fotógrafo en primer plano", "Mi compañera de viaje", ancha=True)}

<h2>Coober Pedy</h2>
<p>Y entonces aparece Coober Pedy. Un pueblo minero en mitad del desierto, famoso por una cosa: el ópalo. Y por otra todavía más curiosa: aquí, para escapar del calor, mucha gente vive bajo tierra. Desde arriba solo ves casas bajas, chapas, coches viejos y montones de tierra por todas partes.</p>
{foto("2019-04-09-cooberpedy-pueblo", "Vista desde lo alto de Coober Pedy: casas bajas, naves, caminos de tierra y montículos en mitad de un desierto plano", "Coober Pedy desde arriba", ancha=True)}
<p>Esos montículos no son colinas. Son la tierra que sale de las minas y de las casas. Y esas columnitas blancas que asoman en lo alto son chimeneas de ventilación: debajo hay alguien viviendo.</p>
{pareja(("2019-04-09-cooberpedy-subiendo", "Caminando de espaldas hacia un montículo de tierra rosada y blanca con una chimenea blanca de ventilación al lado", "Debajo vive alguien"), ("2019-04-09-cooberpedy-monticulo-yo", "De pie con gorra delante de un montículo de escombros de mina con carteles de Keep Off", "Prohibido subir"))}
<p>Y como todo aquí es un poco de otro planeta, en una esquina del pueblo hay una nave espacial abandonada, medio enterrada entre las rocas. Parece sacada de una película de ciencia ficción. Pose de explorador obligatoria.</p>
{foto("2019-04-09-cooberpedy-nave", "Posando con gorra delante de una enorme nave espacial abandonada y medio rota sobre tierra roja", "Aterrizaje forzoso", ancha=True)}

<h2>La vida bajo tierra</h2>
<p>En la mina-museo de Umoona se puede bajar a ver cómo se vivía, y cómo se vive, aquí abajo.</p>
{foto("2019-04-09-cooberpedy-carreta", "Haciendo visera con la mano junto a una carreta de madera antigua delante de la entrada de piedra de la mina Umoona", "Buscando ópalo", ancha=True)}
<p>Primero, las casas de los primeros mineros: cuevas excavadas a pico, con un catre, una jarra para lavarse, sartenes colgadas de la roca y un farol. Nada más.</p>
{pareja(("2019-04-09-cooberpedy-cocina-antigua", "Una cocina antigua excavada en la roca con sartenes colgadas, un farol, cuencos de madera y una cubeta", "La cocina del minero"), ("2019-04-09-cooberpedy-cuarto-minero", "Un cuarto excavado en la roca con un catre, una jarra y una palangana, ropa colgada y un farol", "Dormir dentro de la roca"))}
<p>Y luego, la versión moderna. Te quedas con la boca abierta: un salón enorme con sofá de cuero, tele, lámparas de pie y una lámpara de araña colgando de un techo de piedra rosada. Una cocina con nevera y fogones. Un dormitorio con cama de matrimonio. Todo excavado en la roca, sin ventanas, a una temperatura agradable todo el año mientras arriba el desierto arde.</p>
{foto("2019-04-09-cooberpedy-salon", "Un salón excavado bajo tierra con sofá de cuero negro, tele, lámparas de pie y una lámpara de araña en un techo de roca rosada", "Un salón dentro de la montaña", ancha=True)}
{pareja(("2019-04-09-cooberpedy-cocina", "Una cocina bajo tierra con nevera, fogones y armarios blancos, con paredes de roca", "Cocina con paredes de piedra"), ("2019-04-09-cooberpedy-dormitorio", "Un dormitorio excavado en la roca con una cama de matrimonio blanca y una lámpara de mesilla", "Sin ventanas y sin calor"))}

<h2>La mina</h2>
<p>Más abajo, la mina de verdad. Túneles estrechos, figuras de mineros empujando bidones llenos de roca y un pozo por el que uno baja con las botas por delante y el pico en la mano.</p>
{pareja(("2019-04-09-cooberpedy-pozo", "Figura de un minero bajando por un pozo vertical, visto desde abajo con las botas por delante", "Bajando al pozo"), ("2019-04-09-cooberpedy-minero", "Figura de un minero con barba empujando un bidón lleno de roca blanca por un túnel", "Sacando roca"))}
<p>Y ahí, incrustado en la pared, lo que todos buscan: el ópalo. Una veta que brilla en verde, azul y rosa cuando le da la luz. Por esto la gente lleva décadas haciendo agujeros en el desierto.</p>
{foto("2019-04-09-cooberpedy-opalo", "Una veta de ópalo incrustada en la roca, con destellos verdes, azules y rosas", "El ópalo", ancha=True)}

<h2>Un paisaje de otra galaxia</h2>
<p>A las afueras, los campos de minas. Máquinas oxidadas, camiones viejos convertidos en aspiradoras de tierra y un cartel enorme anunciando una mina en funcionamiento.</p>
{pareja(("2019-04-09-cooberpedy-camion-rojo", "Un camión rojo antiguo con una máquina de extracción y un tubo junto a un agujero de mina", "Maquinaria de minero"), ("2019-04-09-cooberpedy-camion-amarillo", "Un camión amarillo viejo con un cartel gigante de Tom's Working Opal Mine en el desierto", "Mina en marcha"))}
<p>Y alrededor, miles de montículos de tierra blanca y rosada salpicando el desierto hasta donde alcanza la vista. Cada uno es un agujero. Cada agujero, el sueño de alguien de hacerse rico.</p>
{foto("2019-04-09-cooberpedy-montones", "Cientos de montículos de escombros de mina, blancos y rosados, salpicando el desierto rojo hasta el horizonte", "Miles de agujeros", ancha=True)}
<p>Vuelvo a la furgoneta y a la carretera. Recta, roja, infinita. Por delante, miles de kilómetros de desierto hasta Darwin.</p>
{foto("2019-04-09-cooberpedy-carretera", "Una carretera recta de asfalto rojo en el desierto con montículos de mina en el horizonte y nubes finas", "Y la carretera sigue", ancha=True)}
<p class="remate">Ayer, acantilados sobre el océano. Hoy, un pueblo que vive bajo tierra. Australia no deja de cambiar de planeta.</p>
"""


def cuerpo_capitulo_86():
    return f"""
<p>Desde Coober Pedy, la carretera sigue recta hacia el norte. Horas y horas de tierra roja, arbustos y algún camión enorme que pasa como un tren. Cruzo de Australia Meridional al Territorio del Norte y, por fin, en mitad de todo, aparece Alice Springs: la ciudad que está justo en el corazón del país.</p>

{trayecto(["Coober Pedy", "Alice Springs", "Darwin"], 1, estoy=True)}

<h2>La estación del telégrafo</h2>
<p>Esta ciudad nació por un cable. Aquí se levantó una estación de la línea de telégrafo que cruzaba el continente de sur a norte, y todavía se conserva: casas de piedra, techos de chapa y un cartel que dice <em>Post and Telegraph Office</em>. Bancos de madera a la sombra del porche y un silencio que solo rompen los pájaros.</p>
{foto("2019-04-10-alice-telegrafo", "Un edificio antiguo de piedra con techo de chapa y un cartel de Post and Telegraph Office, entre árboles y rocas", "La vieja estación del telégrafo", ancha=True)}
{foto("2019-04-10-alice-bancos", "Una fila de bancos de madera y hierro negro bajo el porche de un edificio de piedra", "A la sombra del porche", ancha=True)}
<p>Doy un paseo por los senderos de alrededor, entre arbustos secos y árboles retorcidos, con la tierra naranja crujiendo bajo las zapatillas. Hace calor, pero es un calor seco, de desierto.</p>
{foto("2019-04-10-alice-yo", "Caminando con gorra granate por un sendero de tierra naranja entre árboles secos bajo un cielo azul intenso", "Paseo por el monte", ancha=True)}

<h2>La ciudad desde arriba</h2>
<p>Subo a una colina para ver la ciudad entera. Y ahí lo entiendes: Alice Springs es un oasis de casas y árboles atrapado entre montañas rojas, con el desierto extendiéndose a todos los lados. Lo más cercano está a cientos de kilómetros.</p>
{foto("2019-04-10-alice-vista", "Vista de Alice Springs desde lo alto, con la ciudad entre árboles y una cordillera rojiza al fondo", "Un oasis entre montañas rojas", ancha=True)}

<h2>Los dueños del desierto</h2>
<p>Y por la tarde, un plan que en Australia es casi obligatorio: conocer a los que de verdad mandan aquí. En un centro de reptiles se pueden ver de cerca los animales que viven en este desierto. Y son de película.</p>
<p>Un geco con el cuerpo lleno de pinchos, del mismo color que la arena, casi invisible. Y un lagarto de gorguera, el que despliega esa especie de cuello enorme para asustar, mirándome de frente como si el intruso fuera yo.</p>
{pareja(("2019-04-10-alice-geco", "Un geco con el cuerpo cubierto de pinchos sobre arena roja, junto a hierba seca", "Camuflaje perfecto"), ("2019-04-10-alice-clamidosaurio", "Un lagarto de gorguera mirando de frente, con la gorguera de escamas colgando bajo la cabeza", "El de la gorguera"))}
<p>Dragones barbudos tomando el sol en troncos secos, tan quietos que parecen de madera.</p>
{pareja(("2019-04-10-alice-dragon-tronco", "Un dragón barbudo subido a un tronco seco junto a una pared", "Escalando"), ("2019-04-10-alice-dragones", "Dos dragones barbudos tomando el sol sobre ramas secas en la arena roja", "Tomando el sol"))}
<p>Una pitón enroscada sobre sí misma, gorda, con la cabeza apoyada encima del cuerpo. Y un varano enorme, tumbado en la arena con las uñas clavadas en una roca.</p>
{pareja(("2019-04-10-alice-piton", "Una pitón enroscada con manchas claras y oscuras, con la cabeza apoyada sobre el cuerpo", "Enroscada"), ("2019-04-10-alice-varano", "Un varano grande tumbado en la arena junto a una roca y un tubo", "El varano"))}
<p>Y el final, detrás de unas rejas: un cocodrilo de agua salada. Desde arriba parece tranquilo. Pero cuando bajas a la ventana que da al fondo de la piscina y lo ves caminar bajo el agua, enseñando todos los dientes, se te quitan las ganas de bañarte en cualquier río del norte.</p>
{foto("2019-04-10-alice-cocodrilo-rejas", "Un cocodrilo visto desde arriba a través de unas rejas, en una piscina de agua clara", "Detrás de las rejas", ancha=True)}
{foto("2019-04-10-alice-cocodrilo-agua", "Un cocodrilo caminando por el fondo de una piscina, visto a través del cristal, con su reflejo en la superficie", "Bajo el agua", ancha=True)}
<p>Esta noche duermo en la furgoneta, a las afueras. Y justo antes de dormir, el móvil vibra: un mensaje desde España. No sé todavía lo que significa. Ya lo contaré.</p>
<p class="remate">En el centro exacto de Australia, rodeado de desierto. Y todavía me quedan más de mil kilómetros hasta Darwin.</p>
"""


def cuerpo_capitulo_87():
    return f"""
<p>Hoy, más carretera. Desde Alice Springs, la Stuart Highway sigue hacia el norte sin una curva, atravesando un paisaje que poco a poco va cambiando: la tierra sigue siendo roja, pero aparecen más hierba, más árboles de tronco blanco y algún termitero del tamaño de una persona.</p>

{trayecto(["Alice Springs", "Tennant Creek", "Darwin"], 1, estoy=True)}

<h2>Las canicas del diablo</h2>
<p>Y entonces, a un lado de la carretera, aparecen. Cientos de rocas enormes y redondas, unas sobre otras, algunas en equilibrio imposible, como si un gigante hubiera estado jugando a las canicas y se le hubieran olvidado aquí. Los aborígenes las llaman Karlu Karlu. En los mapas aparecen como Devils Marbles, las canicas del diablo.</p>
<p>Llego al atardecer, justo cuando el sol bajo les da de lado y las pone de un naranja que parece de mentira contra el cielo azul.</p>
{foto("2019-04-11-tennant-rocas", "Rocas gigantes redondas y anaranjadas apiladas unas sobre otras al atardecer, junto a un arbusto verde, bajo un cielo azul intenso", "Canicas de gigante", ancha=True)}
{foto("2019-04-11-tennant-campo", "Un campo de hierba con un eucalipto de tronco blanco y, al fondo, un montón de rocas redondas iluminadas de naranja", "Rocas en mitad de la llanura", ancha=True)}
<p>Aparco la furgoneta justo al lado. Ella ya lleva miles de kilómetros conmigo, así que se merece una foto con el paisaje. Y yo, que ya llevo unos cuantos días solo en esta carretera, no puedo evitar celebrarlo: puño en alto, gafas de sol y la otra mano en el capó.</p>
{foto("2019-04-11-tennant-yo", "Con gorra granate y gafas de sol, una mano apoyada en la furgoneta Mercedes y el puño en alto, delante de las rocas redondas", "Yo, la furgoneta y las canicas", ancha=True)}
<p>Cae el sol y las rocas pasan del naranja al rojo, y del rojo a la sombra. Silencio total. Solo el viento en la hierba y algún pájaro. Mañana, más norte.</p>
<p class="remate">Hay sitios que parecen puestos ahí solo para que el que pasa por la carretera se pare a mirar.</p>
"""


def cuerpo_capitulo_88():
    return f"""
<p>Algo ha cambiado por la ventanilla. Después de días de tierra roja, arbustos secos y horizontes infinitos, de repente todo empieza a ponerse verde. Más árboles, más hierba, más humedad en el aire. El desierto se va quedando atrás. Estoy entrando en el trópico del norte.</p>

{trayecto(["Alice Springs", "Tennant Creek", "Katherine", "Darwin"], 2, estoy=True)}

<h2>La garganta</h2>
<p>Paro en Katherine, la última gran parada antes de Darwin. Aquí el río Katherine ha excavado una garganta entre paredes de roca oscura, y se puede subir caminando hasta unos miradores que se asoman al agua.</p>
<p>Sol de mediodía, camiseta pegada a la espalda y piedras que queman. Pero merece la pena. Desde arriba, el río se ve como una serpiente marrón que se mete entre los acantilados, con los árboles colgando de las paredes y el bosque cubriéndolo todo.</p>
{foto("2019-04-12-katherine-garganta", "Un río marrón serpenteando entre paredes de roca oscura cubiertas de vegetación verde, visto desde lo alto entre rocas rosadas", "El río Katherine, desde arriba", ancha=True)}
<p>Junto a un cartel que cuenta la historia aborigen del origen del río, me subo a una roca, pongo las manos en la cintura y me quedo un rato así, mirando. Pose de explorador, versión norte.</p>
{foto("2019-04-12-katherine-cartel", "De espaldas con un pie sobre una roca junto a un cartel sobre el origen del río Katherine, mirando la garganta", "Junto al cartel", ancha=True)}
{foto("2019-04-12-katherine-mirador", "De espaldas con un pie sobre una roca y las manos en la cintura, mirando el río entre las paredes de la garganta", "Asomado a la garganta", ancha=True)}
<p>Desde Melbourne han pasado casi una semana y miles de kilómetros. Mar, desierto, pueblos bajo tierra, rocas redondas y ahora esto. Solo me queda un último tramo hasta Darwin. Y ahí, entregar la furgoneta y empezar otra vez a pensar qué hago con mi vida.</p>
<p class="remate">El rojo se ha vuelto verde. Y Darwin ya está casi a la vista.</p>
"""


def cuerpo_capitulo_89():
    return f"""
<p>Fin de la carretera. Después de la Great Ocean Road, el desierto, Coober Pedy, Alice Springs, las canicas del diablo y Katherine, hoy he llegado a Darwin, en la punta norte de Australia. Delante, otra vez, el mar.</p>

{trayecto(["Melbourne", "Coober Pedy", "Alice Springs", "Darwin"], 3, estoy=True)}

<h2>Adiós, compañera</h2>
<p>Lo primero, entregar la furgoneta. La Mercedes blanca que me ha llevado de punta a punta del país, que ha sido mi casa, mi coche y mi única compañía durante días. La dejo, firmo los papeles y me voy con la mochila al hombro. Se me hace raro caminar sin llaves en el bolsillo.</p>
<p>Me instalo en un hostel. Y ahora, a esperar.</p>

<h2>Darwin</h2>
<p>Darwin es tropical de verdad: calor húmedo, palmeras altísimas, césped verde y un mar de un azul turquesa que parece de mentira. Doy paseos largos por la costa, por playas de arena clara con espigones de roca y casi nadie alrededor.</p>
{pareja(("2019-04-13-darwin-playa", "Una playa de arena clara con hierba verde, agua turquesa y un espigón de rocas al fondo", "La costa de Darwin"), ("2019-04-13-darwin-espigon", "Una playa curva con agua turquesa en calma y un espigón de roca bajo un cielo azul", "Agua en calma"))}
<p>Eso sí, el agua se mira, pero no se toca mucho: aquí arriba hay cocodrilos de agua salada y medusas. Hasta en el puerto deportivo te lo recuerdan con un cocodrilo de bronce, con la boca abierta, vigilando los barcos.</p>
{foto("2019-04-13-darwin-cocodrilo", "Una escultura de bronce de un cocodrilo con la boca abierta en un paseo de ladrillo junto al puerto, con veleros detrás", "El guardián del puerto", ancha=True)}
{foto("2019-04-13-darwin-puerto", "El puerto deportivo con veleros y yates amarrados en agua turquesa y casas blancas al fondo", "Veleros en el puerto", ancha=True)}
{foto("2019-04-13-darwin-palmeras", "Una explanada de césped con una hilera de palmeras altas y edificios detrás", "Palmeras y césped", ancha=True)}

<h2>Las tardes de espera</h2>
<p>Los días se parecen mucho entre sí. Por la mañana, ordenador y correo. Por la tarde, a caminar. El paseo marítimo, con una laguna junto al centro de convenciones, palmeras y césped recién cortado. Los pantalanes del puerto, que se meten en el agua como si te invitaran a seguir andando.</p>
{pareja(("2019-04-13-darwin-laguna", "Una palmera junto a una laguna con una fuente, césped y un edificio de techo curvo al fondo", "La laguna del paseo", None), ("2019-04-13-darwin-pantalan", "Un pantalán de madera y metal que se adentra en el agua del puerto", "Hacia el agua", None))}
<p>Desde lo alto del acantilado, el mar se ve enorme y tranquilo, con algún barco quieto en el horizonte. Y la calle que baja hacia la costa, entre edificios y una pared de árboles tropicales.</p>
{pareja(("2019-04-13-darwin-mirador", "Vista desde lo alto de un acantilado: árboles, césped y el mar en calma con un barco a lo lejos", "Desde el acantilado", None), ("2019-04-13-darwin-calle", "Una avenida vista desde arriba bajando hacia el mar entre edificios y árboles", "Calle abajo, el mar", None))}
<p>Y cada tarde, el mismo ritual: buscar un sitio para ver caer el sol. Aquí los atardeceres son rosas, suaves, sobre una bahía que se queda plateada.</p>
{foto("2019-04-13-darwin-atardecer", "Atardecer rosa y naranja sobre la bahía de Darwin, con las luces del puerto encendiéndose", "Atardecer en la bahía", ancha=True)}

<h2>La luna del puerto</h2>
<p>Una de esas noches, en el puerto, junto a un remolcador con todas las luces encendidas, empezó a salir la luna. Enorme, naranja, como una moneda recién acuñada saliendo del mar. Me quedé allí sentado haciendo fotos, una tras otra, mientras el cielo pasaba del lila al negro.</p>
{foto("2019-04-13-darwin-luna-remolcador", "Un remolcador en el puerto al anochecer, con la luna llena naranja asomando sobre el horizonte y barcos fondeados", "Sale la luna", ancha=True)}
{pareja(("2019-04-13-darwin-luna-noche", "Un remolcador iluminado de noche y la luna naranja sobre el agua", "Ya de noche", None), ("2019-04-13-darwin-luna-sola", "La luna naranja sobre la bahía oscura, con barcos fondeados y luces en la costa", "Solo la luna", None))}
<p>Hay noches en las que no pasa nada, y aun así se te quedan para siempre.</p>

<h2>Uluru</h2>
<p>Mientras tanto, tengo un plan. En un resort de Uluru, en pleno desierto, trabajan amigos que conocí en Tangalooma. Si consigo entrar, podría trabajar allí unos meses, hasta que en julio se acabe mi visado. Volver a una barra, pero esta vez con la roca más famosa de Australia de fondo.</p>
<p>He hecho la entrevista y salí contento. Muy contento. Ya me veía allí.</p>

<h2>Un mensaje desde España</h2>
<p>Y hay algo más. Hace unos días, en Alice Springs, cuando estaba a punto de dormirme en la furgoneta, me llegó un mensaje. Era de Hortensia, que trabaja en recursos humanos en una startup de Valencia, Streamloots. Querían hablar conmigo.</p>
<p>No sé muy bien qué hacer con eso todavía. Estoy en la otra punta del mundo, en un hostel de Darwin, esperando una respuesta de Uluru. Pero algo me dice que no debo dejarlo pasar.</p>

{posdata("finales de abril de 2019", f"""
<p>Llevo más de dos semanas en Darwin. Y la respuesta de Uluru ha llegado: no me han seleccionado.</p>
<p>Creo que fue por el visado: me quedaban pocos meses y supongo que preferían a alguien que pudiera quedarse más tiempo. Pero nunca me lo dijeron. Siempre tendré la duda.</p>
<p>Así que he contestado a Hortensia. Y han empezado las primeras entrevistas con Valencia. Desde un hostel en Darwin, con el móvil cargando y la cabeza a miles de kilómetros.</p>
<p>Mientras tanto, la ciudad está de fiesta. Junto a la laguna han montado un escenario enorme para la clausura de los Arafura Games, y la gente se sienta en el césped a mirar cómo lo preparan. Yo también me siento. Darwin celebra algo. Yo, de momento, solo espero.</p>
{foto("2019-04-13-darwin-arafura", "Gente sentada de espaldas en el césped frente a una laguna, mirando un escenario con pantallas de los Arafura Games junto a un edificio de techo curvo", "Esperando la fiesta", ancha=True)}
<p>No lo sabía entonces, pero ese mensaje que me llegó una noche en mitad del desierto iba a cambiar el rumbo de todo lo que vino después.</p>
""")}
<p class="remate">Una puerta se cerró en Uluru. Otra se estaba abriendo en Valencia.</p>
"""


def cuerpo_capitulo_90():
    return f"""
<p>Ha pasado Semana Santa y Darwin se queda atrás. Hoy he cogido un avión de vuelta a Brisbane, la ciudad donde empezó de verdad mi Australia. Y vuelvo a casa de Fran y Javi, mis amigos chilenos de Growpro. Allí viven también su primo Felipe y más gente de Chile, y todos me abren la puerta como si nunca me hubiera ido.</p>

{trayecto(["Darwin", "Brisbane", "¿?"], 1, estoy=True)}

<h2>Dos caminos a la vez</h2>
<p>Todavía no quiero rendirme con Australia. Así que hago lo mismo que hace unos meses, cuando llegué sin nada: currículums, webs de empleo, mensajes a todos los contactos que tengo. Todos los recursos que están a mi alcance.</p>
<p>Y al mismo tiempo, el otro camino sigue avanzando. Desde aquí, con el portátil en la mesa del salón, hago las entrevistas con Streamloots: una con el CEO y otra con el CMO. Y van bien. Muy bien. Lo noto.</p>
<p>Es una sensación rara. Una parte de mí sigue mirando ofertas en Brisbane. Otra ya se imagina en una oficina en Valencia.</p>

<h2>Las despedidas</h2>
<p>Estos días también son para la gente. Nina, Lochie y Mikki, mis amigos de Tangalooma, viven aquí. Quedamos, hacemos planes, alargamos las tardes. Cafés, batidos, cenas. Nadie lo dice en voz alta, pero todos sabemos que cada plan puede ser el último.</p>
{foto("2019-04-30-brisbane-batidos", "Selfie sonriendo con Nina, brindando con un batido de mango y un café helado con nata y chocolate", "Batidos de despedida con Nina", ancha=True)}
<p>Y las noches en casa, con Fran, Javi, Felipe y el resto de la casa alrededor de la mesa de madera del patio, con risas, acentos mezclados y la sensación de que esta gente ya es un poco mi familia en este lado del mundo.</p>
{foto("2019-04-30-brisbane-noche-casa", "Selfie de noche con cinco amigos alrededor de una mesa de madera en un patio", "Noches en el patio con los chilenos", ancha=True)}

{posdata("mediados de mayo de 2019", f"""
<p>Quince días después, lo he decidido. Vuelvo a España.</p>
<p>No ha sido fácil. Australia me ha dado más de lo que vine a buscar: trabajo, amigos, una isla, una costa entera y un desierto. Pero hay un tren que pasa una vez, y creo que es este.</p>
<p>Eso sí, no me voy directo. Antes quiero recorrer parte del sudeste asiático. Y la primera parada ya la tengo: Bali, donde está Héctor de viaje. El mismo con el que recorrí la costa este. Parece que el destino se empeña en juntarnos.</p>
""")}
<p class="remate">Me despido de Australia sin despedirme del todo. Algo me dice que una parte de mí se queda aquí.</p>
"""


def cuerpo_capitulo_91():
    return f"""
<p>Ya está. He dejado Australia. Después de un vuelo desde Brisbane, aterrizo en Bali, la primera parada de lo que va a ser mi último gran viaje antes de volver a España. Y aquí, de viaje él también, está Héctor. Otra vez juntos, ahora en Indonesia.</p>

{trayecto(["Brisbane", "Bali", "Sudeste asiático", "España"], 1, estoy=True)}

<p>Nada más llegar, lo noto todo distinto: el calor húmedo, el tráfico de motos, el olor a incienso, las ofrendas de flores en cada esquina. Después de un año y medio en Nueva Zelanda y Australia, esto es otro mundo.</p>

<h2>Un templo sobre el acantilado</h2>
<p>La primera excursión es al templo de Uluwatu, en el sur de la isla. Está construido en lo alto de un acantilado enorme, cubierto de vegetación, que cae en vertical sobre el océano Índico. Abajo, las olas rompen en blanco contra la roca.</p>
{foto("2019-05-13-uluwatu-templo", "Un templo balinés en lo alto de un acantilado verde sobre el océano, con olas rompiendo abajo", "El templo, al borde del abismo", ancha=True)}
{pareja(("2019-05-13-uluwatu-barandilla", "Un mirador con barandilla de hierro sobre el acantilado y el mar brillando al sol", "Asomarse da vértigo"), ("2019-05-13-uluwatu-acantilados", "Acantilados verdes kilómetros a lo largo de la costa, con olas blancas y el mar azul", "La costa, hasta donde alcanza la vista"))}

<h2>Sarong obligatorio</h2>
<p>Para entrar en un templo balinés hay que cubrirse las piernas. Así que en la entrada te dan un sarong, una tela que se ata a la cintura con una faja. El mío, morado con la faja naranja. No sé si me queda bien, pero me lo tomo muy en serio.</p>
{foto("2019-05-13-uluwatu-sarong", "Con un sarong morado y gafas de sol apoyado en un muro de piedra sobre el acantilado y el océano", "Vestido para el templo", ancha=True)}
{pareja(("2019-05-13-uluwatu-jardin", "De pie con el sarong en un jardín con flores de buganvilla y pórticos de piedra", "Entre buganvillas"), ("2019-05-13-uluwatu-baile", "Con el sarong y los brazos abiertos como bailando, delante de templos y una estatua blanca", "Paso de baile balinés"))}

<h2>Los dueños del templo</h2>
<p>Pero aquí los que mandan son los monos. Hay decenas, sentados en los muros, paseando entre los turistas y vigilando cualquier cosa que lleves en la mano. Gafas, gorras, móviles, comida. Te avisan nada más entrar: guárdalo todo.</p>
<p>Y este de aquí lo demuestra. Sentado en el muro, con el océano de fondo, bebiéndose a morro una botella de agua que, desde luego, no ha comprado él.</p>
{pareja(("2019-05-13-uluwatu-mono-botella", "Un mono sentado en un muro bebiendo de una botella de agua, con el mar detrás", "La botella, ya no es tuya"), ("2019-05-13-uluwatu-mono", "Un mono sentado a la sombra junto a un muro de piedra, mirando de reojo", "Vigilando a su próxima víctima"))}
<p class="remate">Primer día en Asia: templos al borde del abismo, una falda morada y unos monos con más cara que espalda.</p>
"""

def cuerpo_capitulo_92():
    return f"""
<p>Otro día en Bali, y otro templo de los que salen en todas las postales: Tanah Lot, en la costa oeste de la isla. Un templo construido sobre una roca en el mar.</p>

{trayecto(["Brisbane", "Bali", "Sudeste asiático", "España"], 1, estoy=True)}

<h2>Mercado y dragones</h2>
<p>Para llegar hay que atravesar primero un mercado larguísimo de recuerdos: vestidos de colores colgando al viento, sombreros de paja, bolsos redondos de mimbre, máscaras, móviles de conchas y figuritas de madera. Cada vendedor te llama, te sonríe y te ofrece un precio "especial para ti".</p>
{pareja(("2019-05-14-tanahlot-mercado", "Caminando de espaldas con mochila por una calle de puestos con vestidos de colores colgados", "Entre vestidos al viento"), ("2019-05-14-tanahlot-puesto", "Un puesto lleno de bolsos redondos de mimbre, sombreros, máscaras y móviles de colores", "Todo lo que te puedas llevar"))}
<p>Y al final de una escalera, un dragón. Enorme, verde y dorado, con alas de colores, una corona y los dientes fuera, guardando la entrada a un templo de piedra negra.</p>
{pareja(("2019-05-14-tanahlot-dragon", "Una escultura de dragón verde y dorado con alas de colores que baja por la barandilla de una escalera de piedra negra", "El guardián de la escalera"), ("2019-05-14-tanahlot-dragon-yo", "Posando apoyado en el dragón, junto a una puerta partida de piedra negra", "Con el dragón"))}

<h2>El templo del mar</h2>
<p>Bajando hacia la costa, la roca volcánica se llena de musgo y las olas revientan contra ella levantando columnas de espuma. El sol de la tarde convierte el mar en una lámina de plata.</p>
{pareja(("2019-05-14-tanahlot-rocas", "Rocas cubiertas de musgo y olas rompiendo junto a un acantilado, con el mar brillando", "Roca y espuma"), ("2019-05-14-tanahlot-ola", "Una ola reventando contra las rocas y salpicando hacia arriba", "El mar no para"))}
<p>Y ahí está Tanah Lot: un islote de roca con árboles y pagodas encima, separado de la costa. Con la marea baja se puede cruzar caminando entre charcas.</p>
{foto("2019-05-14-tanahlot-templo", "El templo de Tanah Lot sobre un islote con árboles, con la marea baja y gente caminando por las rocas", "Tanah Lot con la marea baja", ancha=True)}
{foto("2019-05-14-tanahlot-brazos", "De espaldas con los brazos en alto frente al templo de roca, con fieles vestidos de amarillo y una ola rompiendo", "No me lo creo", ancha=True)}

<h2>La bendición</h2>
<p>En la base de la roca hay una pequeña cueva con ofrendas de flores. Allí, un sacerdote vestido de blanco, con un pañuelo en la cabeza, me moja el pelo y la frente con agua. Es una bendición. No entiendo las palabras, pero entiendo el gesto. Y me quedo muy quieto, por si acaso.</p>
{foto("2019-05-14-tanahlot-bendicion", "Un sacerdote balinés vestido de blanco le pone la mano en la frente, en la entrada de una cueva con ofrendas", "Bendecido", ancha=True)}

<h2>Un warung para descansar</h2>
<p>Y para terminar, parada en un warung, uno de esos restaurantes balineses abiertos, con tejados de madera, estatuas de piedra y hasta un bicitaxi aparcado en la entrada. Imposible no subirse.</p>
{pareja(("2019-05-14-tanahlot-warung", "Sentado en un bicitaxi blanco con capota azul en la entrada de un warung de madera", "Taxi, por favor"), ("2019-05-14-tanahlot-warung-sentado", "Sentado en un banco tallado en un tronco dentro del warung, con estatuas de piedra detrás", "Descanso a la balinesa"))}
<p class="remate">Un dragón, un templo en el mar y agua bendita en la frente. Bali no deja de sorprenderme.</p>
"""


def cuerpo_capitulo_93():
    return f"""
<p>Hoy cambiamos la costa por la montaña. La carretera sube y sube por el centro de Bali, entre selva y campos, y al llegar arriba el aire es otro: fresco, húmedo, con nubes bajas enganchadas en las laderas. Después de tantos meses de calor australiano, casi echo de menos una sudadera.</p>

{trayecto(["Brisbane", "Bali", "Sudeste asiático", "España"], 1, estoy=True)}

<h2>El templo del lago</h2>
<p>Ulun Danu Bratan está en la orilla del lago Bratan, dentro del cráter de un antiguo volcán. Y la imagen es de postal: una pagoda altísima, con once tejados de paja negra apilados uno sobre otro, levantándose sobre una isleta en el agua. Alrededor, flores, sombrillas amarillas, estatuas de colores y hasta ranas gigantes de piedra.</p>
{foto("2019-05-15-bratan-pagoda", "La pagoda de once tejados de Ulun Danu Bratan sobre el agua del lago, con jardines, sombrillas y estatuas", "Once tejados sobre el agua", ancha=True)}
{pareja(("2019-05-15-bratan-sentado", "Sentado en un muro bajo delante de la pagoda y el lago, con nubes bajas", "Con el templo a la espalda"), ("2019-05-15-bratan-mirando", "Sentado mirando de reojo la pagoda, con una barca a lo lejos en el lago", "Una barca cruza el lago"))}
<p>Desde la otra orilla se ve el conjunto entero: dos templos sobre el agua, uno a cada lado, y detrás la montaña cubierta de bosque, perdiéndose entre la bruma.</p>
{foto("2019-05-15-bratan-lago", "De pie junto al lago con dos pagodas sobre el agua a ambos lados y una montaña de bosque detrás", "Entre dos templos", ancha=True)}

<h2>Jardines, barcas y un arco de roca</h2>
<p>El recinto es un parque enorme: césped cortado al milímetro, parterres de flores naranjas, pabellones con tejados de paja y, en la orilla, una fila de barcas de madera pintadas de todos los colores esperando a alguien que quiera remar.</p>
{foto("2019-05-15-bratan-barcas", "Barcas de madera de colores amarradas en la orilla del lago, junto a jardines y pabellones balineses", "Barcas esperando", ancha=True)}
{foto("2019-05-15-bratan-jardin", "Sentado entre parterres de flores naranjas en un jardín, con un pabellón de paja y árboles altos detrás", "Escondido entre flores", ancha=True)}
<p>Y junto al lago, un arco de roca enorme cubierto de plantas, con el agua al otro lado. Imposible no meterse debajo.</p>
{pareja(("2019-05-15-bratan-arco", "De pie bajo un gran arco de roca con plantas, con el lago detrás", "Bajo el arco"), ("2019-05-15-bratan-arco-cerca", "Con una mano en la roca del arco, con el lago y el césped detrás", "Sujetando la montaña"))}
<p class="remate">Bali no es solo playa. Aquí arriba, entre nubes, los templos flotan.</p>
"""

def cuerpo_capitulo_94():
    return f"""
<p>Si Bali tiene un corazón espiritual, está aquí. Besakih, al que llaman el templo madre, se extiende por la ladera del monte Agung, el volcán más alto y más sagrado de la isla. No es un templo: son decenas, escalonados uno encima de otro.</p>

{trayecto(["Brisbane", "Bali", "Sudeste asiático", "España"], 1, estoy=True)}

<h2>Sarong verde</h2>
<p>Como en todos los templos, toca cubrirse las piernas. Esta vez nos toca a Héctor y a mí un sarong verde fosforito, el mismo para los dos. Parecemos uniformados. Nos reímos y nos hacemos la foto.</p>
{foto("2019-05-16-besakih-hector", "Con Héctor abrazados en el césped, los dos con sarongs verdes y gafas de sol, con el templo y sus pagodas detrás", "Uniformados", ancha=True)}

<h2>La escalinata</h2>
<p>La entrada principal es una escalera interminable que sube entre estatuas de piedra y plantas rojas hasta una puerta partida en dos, como si alguien hubiera cortado una torre por la mitad. Me siento en los escalones, junto las manos y me quedo un momento en silencio.</p>
{foto("2019-05-16-besakih-escalera", "Sentado en la escalinata de piedra con las manos juntas, con una puerta partida, estatuas y plantas rojas detrás", "Un momento de calma", ancha=True)}
{foto("2019-05-16-besakih-templo", "El complejo de Besakih con escalinatas, pagodas negras, sombrillas blancas y estatuas envueltas en tela amarilla y de cuadros", "El templo madre", ancha=True)}
{pareja(("2019-05-16-besakih-puerta", "De pie con sarong verde en una puerta partida de piedra negra con estatuas envueltas en tela roja", "En la puerta", None), ("2019-05-16-besakih-fieles", "Fieles vestidos de blanco y amarillo bajando entre muros de piedra con musgo", "Los que vienen a rezar", None))}

<h2>Un bosque de pagodas</h2>
<p>Desde arriba, el templo es un mar de tejados: pagodas negras de paja, unas de cinco pisos, otras de nueve, otras de once, todas apuntando al cielo. Al fondo, el valle y, a lo lejos, el mar.</p>
{pareja(("2019-05-16-besakih-pagodas", "Agachado con sarong verde delante de una torre de piedra tallada y varias pagodas negras", "Rodeado de pagodas"), ("2019-05-16-besakih-pagodas-2", "Agachado junto a un camino, con cuatro pagodas altas y tejados de teja detrás", "Contando tejados"))}
{foto("2019-05-16-besakih-silueta", "De espaldas con las manos atrás mirando las siluetas de las pagodas contra el cielo nublado", "Mirando hacia arriba", ancha=True)}

<h2>Las ofrendas</h2>
<p>Y lo que más me impresiona: la gente. Hoy hay ceremonia, y por los caminos suben procesiones de fieles vestidos de blanco, con fajas amarillas y sarongs estampados. Las mujeres llevan en la cabeza torres de ofrendas: frutas, flores naranjas, figuras de hoja de palma. En equilibrio perfecto, cuesta arriba, sin despeinarse.</p>
{foto("2019-05-16-besakih-ofrendas", "Mujeres vestidas de blanco con sarongs estampados subiendo por un camino con torres de ofrendas de frutas y flores en la cabeza", "Ofrendas cuesta arriba", ancha=True)}
<p class="remate">Aquí la fe se lleva en la cabeza, sube escaleras y huele a flores.</p>
"""

def cuerpo_capitulo_95():
    return f"""
<p>Hoy el despertador ha sonado muy temprano. Queríamos llegar a las terrazas de arroz de Tegallalang, cerca de Ubud, antes de que llegaran los autobuses. Y ha merecido la pena.</p>

{trayecto(["Brisbane", "Bali", "Sudeste asiático", "España"], 1, estoy=True)}

<h2>Al amanecer</h2>
<p>A esta hora, el valle todavía está dormido. Una niebla fina flota entre las palmeras y las terrazas de arroz bajan por la ladera como escalones gigantes, unos verdes, otros dorados, ya listos para cosechar. Solo se oyen pájaros.</p>
{foto("2019-05-17-tegallalang-sendero", "Caminando por un sendero entre arrozales dorados, con terrazas, palmeras y niebla al fondo", "Bajando entre el arroz", ancha=True)}
<p>Me siento en una piedra, en lo alto, y me quedo mirando. Hay sitios que te piden silencio.</p>
{foto("2019-05-17-tegallalang-sentado", "De espaldas sentado en lo alto de las terrazas de arroz, con palmeras altas, una cabaña y niebla al fondo", "Mirando el valle", ancha=True)}
{foto("2019-05-17-tegallalang-cabanas", "Terrazas de arroz verdes subiendo por la ladera, con cabañas de paja y palmeras en la bruma", "Escalones de arroz", ancha=True)}
<p>Por todo el valle hay columpios colgados de las palmeras, para volar sobre las terrazas. A esta hora, todavía vacíos.</p>
{pareja(("2019-05-17-tegallalang-columpio", "Un columpio de cuerdas blancas colgado sobre las terrazas de arroz, con palmeras detrás", "El columpio, esperando", None), ("2019-05-17-tegallalang-agua", "Un arrozal inundado con restos de la cosecha y agua reflejando el cielo", "Después de la cosecha", None))}
{foto("2019-05-17-tegallalang-anochecer", "Las terrazas de arroz en penumbra con palmeras y una cabaña de paja", "Todavía en penumbra", ancha=True)}

<h2>A pleno sol</h2>
<p>Unas horas después, el mismo valle parece otro. El sol lo enciende todo de verde, las terrazas se dibujan como curvas de nivel y los caminos se llenan de turistas haciéndose fotos.</p>
{foto("2019-05-17-tegallalang-sol", "Las terrazas de arroz de Tegallalang a pleno sol, verdes y escalonadas entre palmeras y cabañas", "El valle, despierto", ancha=True)}
{foto("2019-05-17-tegallalang-curvas", "Arrozales recién cosechados en curvas, separados por bordes de hierba verde", "Curvas de arroz", ancha=True)}
<p>Y entre todos ellos, alguien que no ha venido a hacer fotos. Un campesino con sombrero cónico de bambú, sentado junto a sus dos cestas, descansando un momento antes de seguir trabajando. Para él, esto no es una postal. Es su oficina.</p>
{foto("2019-05-17-tegallalang-campesino", "Un campesino de espaldas con sombrero cónico de bambú sentado junto a dos cestas, con turistas en las terrazas al fondo", "Su oficina", ancha=True)}
<p class="remate">Los turistas venimos a mirar el arroz. Él lleva toda la vida haciéndolo crecer.</p>
"""

def cuerpo_capitulo_96():
    return f"""
<p>En Bali hay una regla no escrita: o vas en moto, o no vas. Así que alquilamos una y nos lanzamos al tráfico.</p>

{trayecto(["Brisbane", "Bali", "Sudeste asiático", "España"], 1, estoy=True)}

<h2>Casco y a la jungla</h2>
<p>Casco negro, gafas de sol, mochila a la espalda y a sumarse a la marea. Porque el tráfico de Bali es eso, una marea: cientos de motos que se cuelan por cualquier hueco, familias enteras en un solo asiento, pitidos constantes y un orden que no entiendes pero que funciona.</p>
{pareja(("2019-05-18-moto-casco", "Selfie con casco negro y gafas de sol en medio del tráfico, con un coche rojo y un cartel verde detrás", "Listo para la marea", None), ("2019-05-18-moto-trafico", "Decenas de motos esperando en una calle llena de tráfico bajo los árboles", "Hora punta, versión Bali", None))}

<h2>Arrozales al atardecer</h2>
<p>Pero la moto también es libertad. Te sales de la carretera principal y, de repente, estás entre arrozales infinitos, con la luz del atardecer pintándolo todo de dorado. Paro la moto en el arcén, abro los brazos y no hace falta decir nada más.</p>
{foto("2019-05-18-moto-arrozal", "Subido a una moto con el casco delante y los brazos abiertos frente a un arrozal verde al atardecer", "Libertad sobre dos ruedas", ancha=True)}

<h2>Un coco y una tabla</h2>
<p>Paramos en un restaurante junto a un estanque, con pabellones de madera flotando sobre el agua. Yo con un refresco, Héctor con un coco entero. Gafas de sol, calor y ninguna prisa.</p>
{foto("2019-05-18-moto-coco", "Selfie con Héctor en una mesa junto a un estanque, yo con un refresco y él con un coco", "Coco con vistas", ancha=True)}
<p>Y para terminar, lo que me estaba esperando desde Bondi: surf. Una tabla larguísima, más alta que nosotros, olas balinesas y Héctor a mi lado. No sé si cogimos muchas olas. Pero la foto la cogimos seguro.</p>
{foto("2019-05-18-moto-surf", "Con Héctor a los lados de una tabla de surf larga verde menta, con palmeras y un bar de playa detrás", "Más alta que nosotros", vertical=True)}
<h2>La última entrevista</h2>
<p>Y entre templo y templo, en Bali, llegó lo que llevaba semanas esperando. La última entrevista con Streamloots, por videollamada, a miles de kilómetros de Valencia. Y al final, la frase: quieren que me incorpore.</p>
<p>Me dan de plazo hasta mediados de junio. Casi un mes. Y yo, que ya estaba en este lado del mundo con la mochila hecha, lo tengo claro: no me vuelvo todavía. Sigo viajando por el sudeste asiático hasta el último día, y de ahí, a casa y a Valencia.</p>
<p>Un año y medio después de irme, ya tengo fecha de vuelta. Y un trabajo esperándome.</p>
<p class="remate">En Bali, la moto te lleva a todas partes. Esta vez, me ha llevado hasta Valencia.</p>
"""


def cuerpo_capitulo_97():
    return f"""
<p>Me despido de Bali y de Héctor. Él sigue su camino, yo el mío. Cojo un avión y aterrizo en Singapur, otra vez viajando solo. Tengo unos días para conocer la ciudad antes de seguir. Y la ciudad, desde el primer minuto, no se parece a nada de lo que he visto en este viaje.</p>

{trayecto(["Bali", "Singapur", "Sudeste asiático", "España"], 1, estoy=True)}

<p>Después de templos de piedra entre arrozales, aquí todo es limpio, ordenado, verde y enorme. Rascacielos de cristal, aire acondicionado en cada esquina y calles donde no hay ni un papel en el suelo. Pero lo que más me sorprende es otra cosa: en unas pocas calles conviven culturas y religiones que en otros sitios estarían a miles de kilómetros.</p>

<h2>La mezquita del Sultán</h2>
<p>Empiezo por el barrio árabe y la mezquita del Sultán, con su cúpula dorada brillando contra el cielo azul. Estamos en pleno Ramadán, y en la puerta han montado un bazar con un arco tallado y puestos de comida que se llenan al caer el sol.</p>
{foto("2019-05-22-singapur-mezquita", "La mezquita del Sultán con su gran cúpula dorada y minaretes, junto a un arco de entrada al bazar de Ramadán", "Ramadán en la mezquita del Sultán", ancha=True)}
<p>Para entrar, como en los templos de Bali, hay que cubrirse las piernas. Me dan una especie de falda larga, me quito las zapatillas y paso. Dentro, una sala de oración enorme, verde y dorada, con alfombras infinitas, lámparas de cristal y unos pocos hombres rezando en silencio al fondo.</p>
{foto("2019-05-22-singapur-mezquita-dentro", "De pie dentro de la mezquita en calcetines y con un sarong largo, con la sala de oración verde, alfombras y lámparas de cristal detrás", "Descalzo y en silencio", vertical=True)}

<h2>Un tejado lleno de dioses</h2>
<p>A unas calles, el templo hindú de Sri Mariamman. Si la mezquita era sobria, esto es una explosión de color: el tejado está lleno de figuras de dioses, guerreros, vacas, leones y diosas, todos pintados en rosa, azul, verde y dorado, mirando a la calle.</p>
{foto("2019-05-22-singapur-hindu", "El tejado del templo hindú lleno de figuras de colores de dioses, diosas, una vaca blanca y leones, bajo cúpulas pintadas", "Un tejado lleno de dioses", ancha=True)}

<h2>El templo del Diente de Buda</h2>
<p>Y un poco más allá, en Chinatown, el templo budista del Diente de Buda: un edificio rojo de varios pisos, con tejados curvos y banderas de colores, encajado entre bloques de viviendas y rascacielos.</p>
{foto("2019-05-22-singapur-buda-fuera", "El templo del Diente de Buda, rojo y blanco con tejados curvos y banderas budistas, entre edificios altos", "Rojo entre rascacielos", ancha=True)}
<p>Dentro, una sala roja y dorada, con paredes llenas de pequeños budas iluminados y decenas de personas sentadas en filas, leyendo y rezando en voz baja. Y al fondo, el altar: un buda dorado en un trono, con dos figuras a los lados y dragones pintados detrás.</p>
{pareja(("2019-05-22-singapur-buda-sala", "Una sala roja y dorada con paredes llenas de pequeños budas y fieles sentados en filas leyendo", "Rezando en filas"), ("2019-05-22-singapur-buda-altar", "Un buda dorado sentado en un trono entre dos figuras de pie, con dragones pintados detrás", "El altar dorado"))}

<h2>Chinatown</h2>
<p>Salgo a las calles de Chinatown: casas bajas de colores con contraventanas, tiendas de recuerdos, farolillos y carteles en chino colgando sobre la calle, y al fondo, como siempre en esta ciudad, los rascacielos asomando.</p>
{foto("2019-05-22-singapur-chinatown", "Una calle de Chinatown con casas bajas de colores, carteles colgados con letras chinas y rascacielos al fondo", "Chinatown", ancha=True)}
<p class="remate">Una mezquita, un templo hindú y uno budista, a un paseo de distancia. Singapur cabe en una mañana. Y el mundo entero, en Singapur.</p>
"""

def cuerpo_capitulo_98():
    return f"""
<p>Hoy toca el Singapur de las postales. Y para llegar a él, nada mejor que seguir el río hasta la bahía.</p>

{trayecto(["Bali", "Singapur", "Sudeste asiático", "España"], 1, estoy=True)}

<h2>Por el río</h2>
<p>En la orilla del río me encuentro con una escultura que me hace sonreír: un grupo de niños de bronce, desnudos, quitándose la ropa, sentados en el borde y lanzándose al agua uno detrás de otro. Así era el río hace décadas, cuando los chavales del barrio se bañaban aquí.</p>
{foto("2019-05-23-singapur-ninos-rio", "Esculturas de bronce de cinco niños desnudos en el borde del muelle, uno saltando al río", "Al agua, como antes", ancha=True)}
<p>Un poco más allá, el Victoria Theatre: un edificio colonial blanco, con una torre del reloj, columnas y un césped perfecto delante. Me tumbo un rato en la hierba, que aquí el calor aprieta.</p>
{foto("2019-05-23-singapur-victoria", "Sentado en el césped con gafas de sol y camiseta blanca delante del Victoria Theatre, blanco con torre del reloj", "Un respiro en el césped", ancha=True)}

<h2>La bahía</h2>
<p>Y entonces el río se abre a la bahía, y aparece la Singapur moderna. Rascacielos, una noria gigante y un edificio que parece una fruta llena de pinchos, o un ojo de mosca: la Esplanade, el teatro de la bahía.</p>
{foto("2019-05-23-singapur-esplanade", "La Esplanade, dos cúpulas cubiertas de pinchos metálicos junto a un puente, con rascacielos y una noria al fondo", "La fruta de pinchos", ancha=True)}

<h2>El Merlion</h2>
<p>Y en la orilla, el símbolo de la ciudad: el Merlion, un león blanco con cola de pez, escupiendo un chorro de agua a la bahía. Medio león, medio sirena. Todo el mundo hace la misma foto, y yo no iba a ser menos.</p>
{foto("2019-05-23-singapur-merlion", "El Merlion, un león blanco con cuerpo de pez, escupiendo un chorro de agua a la bahía, con la Esplanade y rascacielos detrás", "Medio león, medio pez", ancha=True)}
{foto("2019-05-23-singapur-merlion-brazos", "De espaldas con los brazos abiertos frente al Merlion escupiendo agua, con rascacielos y nubes detrás", "La foto obligatoria", ancha=True)}

<h2>Un barco sobre tres torres</h2>
<p>Al otro lado de la bahía, el edificio más famoso de Singapur: el Marina Bay Sands. Tres torres de cristal unidas arriba por una plataforma enorme con forma de barco, con palmeras y una piscina en lo alto. A su lado, un museo blanco con forma de flor de loto abriéndose.</p>
{foto("2019-05-23-singapur-mbs", "El Marina Bay Sands, tres torres de cristal con una plataforma en forma de barco encima, junto al museo con forma de flor de loto", "Tres torres y un barco", ancha=True)}
{pareja(("2019-05-23-singapur-mbs-sentado", "Sentado en un bolardo de piedra junto a la bahía, de perfil, con el Marina Bay Sands detrás", "Mirando la bahía"), ("2019-05-23-singapur-selfie-mbs", "Selfie con gafas de sol con el Marina Bay Sands y la bahía detrás", "Selfie de rigor"))}
<p>Me siento en la orilla y me quedo mirando. Hace una semana estaba en un arrozal, con un campesino y sus cestas. Hoy, en una de las ciudades más modernas del mundo. Asia es así: cambia de siglo en una hora de avión.</p>
<p class="remate">En Singapur, hasta los leones tienen cola de pez y los barcos viven en lo alto de los rascacielos.</p>
"""


def cuerpo_capitulo_99():
    return f"""
<p>Último día completo en Singapur. Y lo dedico a lo que me faltaba: los jardines del futuro, el barrio árabe con calma y la ciudad de noche.</p>

{trayecto(["Bali", "Singapur", "Sudeste asiático", "España"], 1, estoy=True)}

<h2>Una selva bajo cristal</h2>
<p>Junto a la bahía están los Gardens by the Bay, unos jardines enormes con dos cúpulas de cristal gigantes. Dentro de una de ellas hay una selva de montaña: niebla, helechos, musgo y una exposición que me deja con la boca abierta. Entre plantas carnívoras de verdad, alguien ha colocado flores y plantas carnívoras gigantes hechas con piezas de construcción de colores. Flores rojas del tamaño de una mesa, trampas con dientes blancos y jarras amarillas que parecen sacadas de un cuento.</p>
{foto("2019-05-24-singapur-carnivoras", "Un jardín de plantas carnívoras reales mezcladas con flores y plantas gigantes hechas de piezas de construcción rojas, verdes y amarillas", "Carnívoras de verdad y de mentira", ancha=True)}
{foto("2019-05-24-singapur-canoas", "Dos canoas de madera tallada con figuras de monos flotando en un estanque oscuro, entre flores rojas gigantes de piezas de construcción", "Canoas entre flores gigantes", ancha=True)}

<h2>Holanda en el trópico</h2>
<p>La otra cúpula es todavía más surrealista. Bajo un techo de cristal infinito, con palmeras altísimas y los rascacielos asomando al otro lado, han montado un pueblo holandés: un molino de piedra rodeado de rosas, una camioneta roja cargada de zuecos y bulbos de tulipán, y vacas de madera pastando entre miles de tulipanes amarillos y rosas. A treinta y tantos grados fuera, y aquí dentro, primavera en Ámsterdam.</p>
{foto("2019-05-24-singapur-cupula", "El interior de una cúpula de cristal gigante con palmeras altas, un molino, jardines de flores y gente paseando", "Una cúpula de cristal", ancha=True)}
{foto("2019-05-24-singapur-molino", "Un molino holandés de piedra con aspas verdes rodeado de rosas, bajo el techo de cristal", "Un molino en el trópico", vertical=True)}
{pareja(("2019-05-24-singapur-camioneta", "Una camioneta roja antigua cargada de zuecos de colores y bulbos, entre tulipanes amarillos", "Zuecos en la camioneta", None), ("2019-05-24-singapur-vacas", "Dos vacas de madera blancas y negras entre tulipanes amarillos y rosas", "Vacas entre tulipanes", None))}

<h2>Kampong Glam</h2>
<p>Por la tarde vuelvo al barrio árabe, a Kampong Glam, ahora con calma. La mezquita del Sultán, con su cúpula dorada asomando entre palmeras. Y en las calles de alrededor, casas bajas cubiertas de murales de colores, cafés y tiendas pequeñas.</p>
{pareja(("2019-05-24-singapur-mezquita-palmeras", "La mezquita del Sultán con su cúpula dorada entre palmeras altas y el cartel del bazar de Ramadán", "La cúpula entre palmeras", None), ("2019-05-24-singapur-mural", "La fachada de una casa cubierta por un mural de colores con figuras de estilo maya", "Paredes que hablan", None))}
<p>Y cuando cae la noche, el barrio cambia por completo. Las farolas se encienden, las terrazas se llenan, huele a especias y a carne a la brasa, y al fondo de la calle la cúpula dorada se ilumina. En pleno Ramadán, la gente rompe el ayuno y la calle se convierte en una fiesta tranquila.</p>
{pareja(("2019-05-24-singapur-noche-calle", "Una calle peatonal de noche con terrazas, palmeras con luces y la mezquita iluminada al fondo", "La calle se enciende", None), ("2019-05-24-singapur-noche-bussorah", "Terrazas iluminadas con farolillos y cortinas de luces, con la cúpula de la mezquita al fondo de la calle", "Noche de Ramadán", None))}

<h2>Marina Bay de noche</h2>
<p>Y para despedirme, vuelvo a la bahía. Cruzo el puente de la Hélice, una estructura de acero en espiral iluminada con puntos rojos, como una cadena de ADN sobre el agua. Detrás, el Marina Bay Sands, con las ventanas encendidas.</p>
{foto("2019-05-24-singapur-noche-helix", "El puente de la Hélice iluminado con luces rojas y el Marina Bay Sands detrás al anochecer", "El puente de ADN", vertical=True)}
<p>Y desde el puente, la última foto: el museo con forma de flor de loto, iluminado en violeta, y detrás todos los rascacielos encendidos reflejándose en la bahía. Una ciudad que de día impresiona y de noche, directamente, parece otro planeta.</p>
{foto("2019-05-24-singapur-noche-loto", "El museo con forma de flor de loto iluminado en violeta al anochecer, con los rascacielos encendidos y sus reflejos en la bahía", "La flor de loto, encendida", ancha=True)}
<p class="remate">Tulipanes bajo cristal, una mezquita dorada y una flor de luz sobre el agua. Singapur se despide a lo grande.</p>
"""


def cuerpo_capitulo_100():
    return f"""
<p>Nuevo país. Después de Singapur, aterrizo en Hanói, la capital de Vietnam, ya de noche. Cansado, con la mochila a cuestas y una reserva en un hostel baratísimo. Y esta noche empieza con una de esas historias que solo pasan viajando.</p>

{trayecto(["Singapur", "Hanói", "Vietnam", "España"], 1, estoy=True)}

<h2>Cinco estrellas por error</h2>
<p>Cojo un taxi en el aeropuerto, le enseño el nombre del hostel y me deja… en la puerta de un hotel de cinco estrellas. Mismo nombre, otro mundo. Antes de que pueda reaccionar, sale el personal a recibirme, me abren la puerta del coche y me cogen la mochila como si fuera un huésped importante.</p>
<p>Obviamente, era un error. Pero estaba agotado, y lo que me iban a cobrar era lo de mi reserva, baratísimo. Así que hice lo que habría hecho cualquiera en mi lugar: me quedé. Primera noche en Vietnam, en sábanas de cinco estrellas a precio de mochilero. Ya habrá tiempo mañana para el hostel de verdad.</p>

<h2>Un free tour en español</h2>
<p>A la mañana siguiente me apunto a un free tour en español por la ciudad. Y ahí conozco a un grupo de chicos con los que conecto desde el primer momento. Llevamos rutas parecidas, así que la cosa pinta a que nos vamos a ir encontrando.</p>
<p>Hanói te atrapa enseguida. Calles estrechas, motos por todas partes, cables colgando de los postes, mujeres con sombrero cónico vendiendo fruta desde la bicicleta. Un caos que, de alguna manera, funciona.</p>
{foto("2019-05-26-hanoi-mercado", "Una calle de mercado en Hanói con motos, gente y una mujer con sombrero cónico vendiendo fruta desde una bicicleta", "El caos que funciona", ancha=True)}

<h2>La calle del tren</h2>
<p>Y entonces, una de las imágenes más increíbles del viaje. Una calle estrechísima, con casas a los dos lados, terrazas, ropa tendida… y una vía de tren justo por el medio. La gente vive aquí, cocina aquí, aparca las motos aquí. A un palmo de los raíles.</p>
{pareja(("2019-05-26-hanoi-tren-calle", "Una vía de tren entre dos filas de casas con plantas, motos aparcadas y ropa tendida", "Vivir junto a la vía", None), ("2019-05-26-hanoi-tren-yo", "De pie sobre las vías del tren, con terrazas y gente a los lados", "En mitad de la vía", None))}
<p>Varias veces al día pasa el tren. Te avisan, te apartas a la pared, recogen las sillas de las terrazas y, de repente, la locomotora roja aparece y pasa rozando las mesas, los balcones y las narices de los que la miramos con el móvil en la mano. Impresiona.</p>
{foto("2019-05-26-hanoi-tren-pasa", "Una locomotora roja pasando por la calle estrecha, rozando las terrazas de un café, con gente haciendo fotos desde las paredes y los balcones", "El tren, a un palmo", ancha=True)}

<h2>Café con amigos nuevos</h2>
<p>Después, una parada en el café Đinh, un sitio pequeño y oscuro, con fotos antiguas en las paredes, mesas bajas y cafés en tacitas. Con los chicos del tour, sentados en taburetes, como si nos conociéramos de toda la vida.</p>
{foto("2019-05-26-hanoi-cafe", "Con el grupo de amigos del free tour sentados en mesas bajas dentro del café Đinh, con tacitas de café", "Cafés en el café Đinh", vertical=True)}

<h2>El lago</h2>
<p>Y para terminar, el corazón de la ciudad: el lago Hoan Kiem, con su puente rojo de madera cruzando hacia un pequeño templo entre árboles. Un remanso de calma en medio del ruido.</p>
{foto("2019-05-26-hanoi-lago", "El lago Hoan Kiem con un puente rojo de madera hacia un templo entre árboles, reflejado en el agua verde", "El puente rojo del lago", ancha=True)}
{foto("2019-05-26-hanoi-estatua", "Un monumento blanco de tres figuras, una mujer, un soldado con una antorcha y otro arrodillado con un fusil, en un parque", "Un monumento en el parque", ancha=True)}
<p class="remate">Llegué a Vietnam durmiendo en un cinco estrellas por error. Y al día siguiente ya tenía amigos para seguir el viaje.</p>
"""

def cuerpo_capitulo_101():
    return f"""
<p>Segundo día en Hanói, y ya no voy solo. Los chicos del free tour y yo hemos decidido seguir viendo la ciudad juntos.</p>

{trayecto(["Singapur", "Hanói", "Vietnam", "España"], 1, estoy=True)}
{pareja(("2019-05-27-hanoi-grupo", "Selfie con el grupo de amigos en un paseo con banderas de colores", "La nueva cuadrilla", None), ("2019-05-27-hanoi-farolillos", "Farolillos rojos con letras doradas colgando de las ramas de un árbol", "Farolillos entre los árboles", None))}

<h2>La pagoda del lago</h2>
<p>Primera parada: la pagoda de Tran Quoc, en el lago del Oeste. Una torre roja de muchos pisos, con una pequeña estatua de buda blanca en cada ventana, levantándose entre árboles y palmeras sobre una isleta unida a la orilla. Farolillos rojos, banderas al viento y el agua quieta reflejándolo todo.</p>
{foto("2019-05-27-hanoi-tranquoc", "La pagoda de Tran Quoc, una torre roja de varios pisos entre árboles junto a un lago, con farolillos y banderas", "La pagoda sobre el lago", ancha=True)}
{pareja(("2019-05-27-hanoi-tranquoc-yo", "Sentado en una barandilla de piedra con la pagoda roja y farolillos detrás", "Con la pagoda de fondo", None), ("2019-05-27-hanoi-pagoda-sombrero", "La pagoda de ladrillo rojo vista desde abajo con budas blancos en cada piso y una persona con sombrero cónico delante", "Budas en cada piso", None))}

<h2>El palacio y el mausoleo</h2>
<p>Después, la zona de Ba Dinh, la plaza grande de la ciudad. Primero, un palacio amarillo de estilo francés, con tejado rojo, jardines con bonsáis y la bandera de Vietnam ondeando delante.</p>
{foto("2019-05-27-hanoi-palacio", "Un palacio colonial amarillo de estilo francés con tejado rojo, jardines con bonsáis y la bandera de Vietnam", "El palacio amarillo", ancha=True)}
<p>Y al lado, el mausoleo de Ho Chi Minh: un edificio enorme de piedra gris, con columnas y su nombre escrito arriba, coronas de flores amarillas en la entrada y soldados vestidos de blanco haciendo guardia, inmóviles. Todo es solemne, ordenado y silencioso.</p>
{pareja(("2019-05-27-hanoi-mausoleo", "El mausoleo de piedra gris con una gran pancarta roja y verde y mástiles, con un guardia de blanco", "La plaza de Ba Dinh", None), ("2019-05-27-hanoi-mausoleo-yo", "De pie delante del mausoleo de Ho Chi Minh, con coronas de flores y un guardia de blanco en la puerta", "Delante del mausoleo", None))}

<h2>Las noches de Hanói</h2>
<p>Y cuando cae la noche, la mejor parte. Cenas en sitios pequeños, cuencos de comida vietnamita y botellas de cerveza local. Y después, a la calle: taburetes de plástico en la acera, letreros de neón, música y motos pasando a un metro. Brindando con gente que hace dos días no conocía.</p>
{pareja(("2019-05-27-hanoi-cena", "Selfie con dos amigos en un restaurante con cuencos de comida y botellas de cerveza", "Cena vietnamita", None), ("2019-05-27-hanoi-cervezas", "Selfie con dos amigos brindando con botellas de cerveza en una calle con neones de noche", "Cervezas en la calle", None))}
<p class="remate">Viajar solo dura poco. Siempre aparece alguien con quien compartir la siguiente cerveza.</p>
"""


def cuerpo_capitulo_102():
    return f"""
<p>Si hay una imagen que todo el mundo asocia a Vietnam, es esta: cientos de islas de piedra saliendo del mar, cubiertas de selva, con barcos navegando entre ellas. Hoy, con los chicos del free tour, nos vamos a verla de cerca: un día en barco por la bahía de Ha Long.</p>

{trayecto(["Hanói", "Ha Long Bay", "Hanói"], 1, estoy=True)}

<h2>Entre gigantes de piedra</h2>
<p>Salimos de puerto con el cielo gris y el agua quieta. Y enseguida empiezan a aparecer: moles de roca caliza, verticales, con paredes grises y la cima cubierta de vegetación, una detrás de otra hasta perderse en la bruma. Entre ellas, decenas de barcos blancos como el nuestro, todos buscando la misma foto.</p>
{foto("2019-05-28-halong-barcos", "Barcos turísticos navegando por la bahía con una hilera de islotes de roca caliza al fondo bajo un cielo gris", "Barcos entre gigantes", ancha=True)}
{foto("2019-05-28-halong-proa", "De espaldas en la proa del barco apoyado en la barandilla, mirando islas de roca y otro barco en la bahía", "Desde la proa", ancha=True)}
<p>En cubierta, foto de grupo con los dos chicos con los que más estoy compartiendo este tramo del viaje. Hace tres días no nos conocíamos. Hoy parecemos una cuadrilla de toda la vida.</p>
{foto("2019-05-28-halong-trio", "Con dos amigos abrazados en la cubierta del barco, con las islas de roca de Ha Long detrás", "La cuadrilla, en cubierta", ancha=True)}
{foto("2019-05-28-halong-roca", "Una isla de roca enorme cubierta de selva sobre agua verde esmeralda, con otras islas al fondo", "Paredes de piedra y selva", ancha=True)}

<h2>El mirador</h2>
<p>A mitad del recorrido, el barco atraca en una de las islas. Subimos por unas escaleras escarpadas que llevan a una cueva y, antes de entrar, un mirador. Y desde ahí, la vista que justifica el viaje: la bahía entera abriéndose entre los islotes, el agua verde, los barcos amarrados en el muelle y otros navegando hacia el horizonte, que desaparece en la neblina.</p>
{foto("2019-05-28-halong-vista", "La bahía de Ha Long desde lo alto, con islotes de roca, barcos amarrados en un muelle y otros navegando sobre agua verde", "La bahía, desde arriba", ancha=True)}
{pareja(("2019-05-28-halong-mirador-yo", "Mirando de lado en el mirador, con una isla de roca enorme y barcos detrás", "Asomado a la bahía", None), ("2019-05-28-halong-mirador-gorra", "De espaldas con gorra apoyado en la barandilla de madera del mirador, mirando los barcos y las islas", "Mirando cómo se mueven los barcos", None))}

<h2>Comida a bordo</h2>
<p>De vuelta en el barco, toca comer. Mesa con mantel rojo, arroz, rollitos, almejas, ensaladas, y alrededor gente de medio mundo: los chicos del free tour, unas chicas que conocimos en el barco y yo. Hablamos en una mezcla de idiomas, comemos de todo y nos reímos mucho.</p>
{foto("2019-05-28-halong-comida", "Selfie en la mesa del barco con amigos y viajeras alrededor de un mantel rojo lleno de platos de comida vietnamita", "Comida con vistas", ancha=True)}
<p class="remate">Mil islas de piedra en mitad del mar. Y lo mejor del día, como casi siempre, la gente con la que lo compartí.</p>
"""


def cuerpo_capitulo_103():
    return f"""
<p>Si Ha Long es un mar lleno de montañas, Ninh Binh es lo mismo pero en tierra firme. Moles de roca caliza cubiertas de selva saliendo de los arrozales, ríos que serpentean entre ellas y una bruma que lo envuelve todo. Hoy, otra excursión con los chicos del free tour. Y hoy toca sudar.</p>

{trayecto(["Hanói", "Ninh Binh", "Hanói"], 1, estoy=True)}

<h2>La escalera del dragón</h2>
<p>Empezamos por Hang Múa, una montaña con una escalera de piedra que sube hasta arriba del todo. Al pie, un dragón enorme y descolorido, con la boca abierta y escamas de colores, marca el comienzo. Su cuerpo de piedra hace de barandilla y acompaña la subida, peldaño a peldaño.</p>
{foto("2019-05-29-ninhbinh-dragon", "Con gorra y mochila, apoyado en la cabeza de un dragón de piedra de colores al pie de una escalera de piedra con musgo", "El dragón de la entrada", ancha=True)}
<p>Son cientos de escalones, irregulares, con musgo, húmedos. El calor pegajoso y la humedad hacen el resto. Pero a cada tramo, la vista mejora.</p>
{pareja(("2019-05-29-ninhbinh-escaleras", "De espaldas con mochila subiendo una escalera de piedra entre muros y rocas", "Escalón a escalón", None), ("2019-05-29-ninhbinh-escalera-gente", "Una escalera de piedra larguísima subiendo por la roca, con gente subiendo y bajando", "Lo que queda por subir", None))}
{foto("2019-05-29-ninhbinh-valle-lago", "Vista desde la subida: un lago rectangular entre arrozales verdes, con montañas de roca y un pueblo envueltos en bruma", "Arrozales a los pies", ancha=True)}

<h2>Arriba del todo</h2>
<p>En la cima, sobre un pico de roca afilada, una pequeña pagoda de piedra gris parece estar ahí en equilibrio desde hace siglos. Y al otro lado, sobre la cresta, otro dragón de piedra se retuerce por la montaña hasta un pabellón.</p>
{pareja(("2019-05-29-ninhbinh-pagoda", "Una pequeña pagoda de piedra en lo alto de un pico de roca afilada, con una montaña verde detrás", "La pagoda de la cima", None), ("2019-05-29-ninhbinh-pagoda-senala", "Con gorra y mochila señalando las rocas afiladas, con la pagoda detrás", "Hasta allí", None))}
{foto("2019-05-29-ninhbinh-pagoda-sentado", "Sentado en la base de la pagoda de piedra, en lo alto de la roca, con las montañas en bruma detrás", "Al pie de la pagoda", vertical=True)}
{foto("2019-05-29-ninhbinh-dragon-cresta", "Sentado en una roca mirando la cresta de la montaña, con un dragón de piedra y un pabellón en lo alto", "El dragón de la cresta", ancha=True)}
<p>Y la recompensa: sentarse en el muro, con las piernas colgando, y mirar. Un río marrón haciendo curvas entre montañas verdes, arrozales a los lados y la bruma borrando el horizonte. Uno de esos paisajes que no parecen de verdad.</p>
{foto("2019-05-29-ninhbinh-mirador-rio", "Sentado en un muro de piedra con un río serpenteando entre montañas de roca cubiertas de selva y arrozales", "El río entre montañas", ancha=True)}

<h2>Bicicleta y columpio</h2>
<p>De bajada, cambiamos las escaleras por bicicletas. Unas bicis viejas, de las de antes, para recorrer caminos entre casas de tejado de paja y campos. Y junto a un lago, un columpio de bambú con las montañas reflejadas en el agua.</p>
{pareja(("2019-05-29-ninhbinh-bici", "Sonriendo subido a una bicicleta antigua junto a una casa blanca con tejado de paja", "Bici a la antigua", None), ("2019-05-29-ninhbinh-columpio", "De espaldas de pie en un columpio de bambú frente a un lago y una montaña de roca", "Columpio con vistas", None))}

<h2>En barca entre montañas</h2>
<p>Y para terminar, lo más tranquilo del día: una barca de remos. Nos ponemos el sombrero cónico, nos sentamos y un barquero nos lleva por un río verde y quieto, entre árboles y paredes de roca.</p>
{foto("2019-05-29-ninhbinh-barca-grupo", "Con dos amigos y sombreros cónicos sentados en una barca de remos, con el barquero detrás", "Tripulación con sombrero", vertical=True)}
{foto("2019-05-29-ninhbinh-barca-sombrero", "De espaldas con sombrero cónico en la proa de la barca, avanzando por un río verde entre árboles y montañas", "Río adentro", ancha=True)}
<p>Por la orilla aparecen unos árboles podados con forma de seta, uno detrás de otro, como si alguien los hubiera puesto ahí para un cuento.</p>
{foto("2019-05-29-ninhbinh-arboles-seta", "Una fila de árboles podados con forma de seta junto al río, al pie de una montaña cubierta de selva", "Árboles de cuento", ancha=True)}

<h2>Trang An</h2>
<p>Ya en la zona de Trang An, un lago de agua verde entre montañas verticales, con peces naranjas nadando en la orilla. Me siento con el sombrero puesto y me quedo un rato quieto. Luego, desde un mirador, la última vista: el río curvándose entre las montañas, perdiéndose en la bruma.</p>
{foto("2019-05-29-ninhbinh-trangan-lago", "Sentado con sombrero cónico en el borde de un lago verde con peces naranjas, entre montañas de roca cubiertas de selva", "Peces naranjas y montañas", ancha=True)}
{foto("2019-05-29-ninhbinh-trangan-mirador", "De espaldas con sombrero cónico en un mirador con balaustrada, mirando un río verde entre montañas envueltas en bruma", "La última vista", ancha=True)}
<p class="remate">Cientos de escalones para llegar arriba. Y ni uno solo de ellos me sobró.</p>
"""


def cuerpo_capitulo_104():
    return f"""
<p>Me despido del norte. Cojo un avión en Hanói y aterrizo en Hue, en el centro del país, la que fue capital imperial de Vietnam. Los chicos también vienen hacia aquí, y la idea es alquilar unas motos y movernos juntos. Pero hasta que nos reunamos, tengo unas horas para mí. Y las dedico a una pagoda.</p>

{trayecto(["Hanói", "Ninh Binh", "Hue", "España"], 2, estoy=True)}

<h2>El río del Perfume</h2>
<p>La pagoda de Thien Mu está sobre una pequeña colina a orillas del río del Perfume. Desde arriba, el agua está tan quieta que refleja los árboles y las nubes como un espejo. Y por el río navegan unas barcas preciosas: alargadas, pintadas con escamas rojas, amarillas y azules, y con una cabeza de dragón en la proa.</p>
{foto("2019-05-31-hue-rio", "Una barca dragón de colores amarrada en el río del Perfume, con otras barcas y montañas verdes reflejadas en el agua quieta", "Barcas dragón en el río del Perfume", ancha=True)}

<h2>La torre de siete pisos</h2>
<p>Y en lo alto, la torre: siete pisos de ladrillo antiguo, con una ventana en arco en cada uno y la piedra manchada por el tiempo y la humedad. Alrededor, un pinar que da sombra y un silencio que se agradece después del ruido de Hanói.</p>
{foto("2019-05-31-hue-torre", "La torre de siete pisos de la pagoda de Thien Mu, de ladrillo antiguo, entre árboles y bajo un cielo nublado", "La torre de Thien Mu", vertical=True)}
<p>Más adentro, entre los pinos, otra pagoda más pequeña de piedra gris con tejados verdes y dorados, y delante un incensario de bronce con asas de dragón. Pido a alguien que me haga una foto. Viajando solo, aprendes a pedirlo sin vergüenza.</p>
{foto("2019-05-31-hue-pagoda-yo", "Junto a un incensario de bronce con asas de dragón delante de una pagoda de piedra con tejados verdes y dorados, rodeada de pinos", "Entre pinos", ancha=True)}

<h2>El coche azul</h2>
<p>Y en un rincón del recinto, algo que no esperaba encontrar: un coche antiguo, un Austin azul cielo, guardado en un pequeño garaje con paredes verdes. Parece un coche más, hasta que ves la foto colgada detrás.</p>
<p>En ese coche viajó en 1963 el monje Thich Quang Duc, que vivía en esta pagoda, hasta Saigón. Allí, en mitad de un cruce, se inmoló en protesta por la persecución que sufrían los budistas en el país. La fotografía de aquel día dio la vuelta al mundo. Y el coche sigue aquí, en silencio.</p>
{foto("2019-05-31-hue-coche", "Un coche Austin azul antiguo guardado en un garaje con paredes verdes, con un retrato de un monje y una fotografía antigua en la pared", "El coche de Thich Quang Duc", ancha=True)}
<p>Me quedo un rato mirándolo. Hay sitios que son bonitos. Y hay otros que, además, te recuerdan que detrás de cada lugar hay historias que pesan.</p>
<p class="remate">Una torre, un río y un coche azul. Hue me ha recibido con calma y con memoria.</p>
"""


def cuerpo_capitulo_105():
    return f"""
<p>Por fin nos juntamos otra vez. Los chicos ya están en Hue, así que alquilamos unas motos y salimos de la ciudad. Carreteras pequeñas, pinares y la sensación de que, en moto, todo está más cerca. El plan del día es de esos raros que te cuentan otros viajeros: un parque acuático abandonado en mitad del bosque.</p>

{trayecto(["Hanói", "Ninh Binh", "Hue", "España"], 2, estoy=True)}

<h2>El dragón del lago</h2>
<p>Dejamos las motos y caminamos entre los pinos. Y de repente, al llegar a la orilla de un lago, aparece: un dragón gigante de hormigón, con la boca abierta llena de colmillos, abrazando una cúpula de cristal en mitad del agua. Imponente. Y abandonado. La pintura desconchada, los cristales rotos y grafitis de colores por todas partes.</p>
{foto("2019-06-01-hue-parque-dragon-lago", "Un dragón gigante de hormigón con la boca abierta sobre una cúpula con grafitis, en mitad de un lago rodeado de pinos", "El dragón del lago", ancha=True)}
<p>Para llegar hasta él hay un puente de piedra con barandillas en forma de nubes. Caminar por ahí, con el dragón mirándote desde arriba, tiene algo de videojuego.</p>
{foto("2019-06-01-hue-parque-puente-yo", "De espaldas con mochila caminando por un puente de piedra con barandillas en forma de nubes hacia el dragón gigante", "Hacia el dragón", ancha=True)}
<p>Dentro, la cúpula está vacía. Paredes cubiertas de grafitis, ventanas redondas, el techo agujereado y cristales azules dejando pasar la luz. Silencio total.</p>
{foto("2019-06-01-hue-parque-dentro", "El interior de la cúpula abandonada, con paredes cubiertas de grafitis, ventanas redondas y cristales azules en el techo", "Dentro de la cúpula", ancha=True)}

<h2>Un parque tragado por la selva</h2>
<p>Alrededor, el resto del parque. Toboganes que bajan entre palmeras y terminan en una piscina de agua verde y quieta. Piscinas de azulejos azules con grafitis en las paredes. Una sirena de hormigón en una fuente seca. Y hasta un coche azul de mentira, decorado con mosaicos y un dragón, aparcado entre los pinos.</p>
{foto("2019-06-01-hue-parque-toboganes", "Tres toboganes, uno amarillo, uno azul y uno verde, que terminan en una piscina de agua verde entre palmeras", "Toboganes a ninguna parte", ancha=True)}
{pareja(("2019-06-01-hue-parque-piscina", "Una piscina de azulejos azules con grafitis y agua verde reflejando palmeras", "La piscina", None), ("2019-06-01-hue-parque-sirena", "Una estatua de sirena de hormigón en una fuente vacía con grafitis", "La sirena de la fuente", None))}
{pareja(("2019-06-01-hue-parque-coche", "Un coche azul de hormigón decorado con mosaicos y un dragón, con grafitis, entre pinos", "El coche de mentira", None), ("2019-06-01-hue-parque-gradas", "Unas gradas de hormigón con asientos azules, invadidas por la vegetación", "Gradas sin público", None))}
<p>Paseas por ahí y te imaginas cómo sería esto lleno de gente: niños gritando por los toboganes, familias en las gradas, música. Ahora solo quedan los árboles, que poco a poco van recuperando lo que era suyo.</p>
<p class="remate">Un dragón que ya no vigila a nadie. Y una selva que, sin prisa, se lo está tragando todo.</p>
"""


def cuerpo_capitulo_106():
    return f"""
<p>Hue fue la capital de los últimos emperadores de Vietnam, y ellos se hicieron enterrar a lo grande, en las colinas que rodean la ciudad. Así que hoy toca ruta de tumbas. Motos, casco y a la carretera, entre pinares y curvas.</p>

{trayecto(["Hanói", "Ninh Binh", "Hue", "España"], 2, estoy=True)}

<h2>Un ejército de piedra</h2>
<p>La primera es la de Khai Dinh, construida en la ladera de una colina. Se llega subiendo escalinatas de piedra con barandillas en forma de dragón. Y arriba, en un patio, te recibe su guardia de honor: dos filas de mandarines, soldados, caballos y elefantes de piedra gris, en formación, mirando al frente desde hace casi un siglo.</p>
{foto("2019-06-02-hue-khaidinh-mandarines", "Dos filas de estatuas de piedra de mandarines y soldados en un patio, con escalinatas y un obelisco de piedra negra detrás", "La guardia de honor", ancha=True)}
<p>Más arriba, un pabellón de piedra negra, ennegrecida por el tiempo y la humedad, con columnas talladas con dragones y más dragones retorciéndose en el tejado. Dentro guarda una estela enorme con inscripciones. Me pongo en la escalera para la foto y parezco diminuto.</p>
{foto("2019-06-02-hue-khaidinh-pabellon-yo", "De pie en la escalera de un pabellón de piedra negra con columnas talladas, arcos y dragones en el tejado", "El pabellón de la estela", ancha=True)}

<h2>Por dentro, otro mundo</h2>
<p>Por fuera todo es gris y negro. Pero al entrar en el edificio principal, el contraste es brutal. Paredes, columnas y techos cubiertos por completo de mosaicos hechos con trozos de cristal, porcelana y cerámica de colores: dragones, flores, nubes, bambúes. No queda un centímetro libre.</p>
{foto("2019-06-02-hue-khaidinh-altar", "Un altar con un incensario dorado y un retrato en blanco y negro del emperador, rodeado de paredes cubiertas de mosaicos de colores y caracteres dorados", "El altar del emperador", ancha=True)}
<p>Y en el centro, bajo un dosel de mosaico que parece de encaje, la estatua dorada del propio emperador, sentado en su trono, con un abanico de rayos dorados y rojos a un lado. Debajo, dicen, descansan sus restos.</p>
{foto("2019-06-02-hue-khaidinh-estatua", "Una estatua dorada de un emperador sentado bajo un dosel, en una sala cubierta de mosaicos de cristal y porcelana", "El emperador dorado", ancha=True)}
<p>Me quedo un buen rato mirando los detalles. Cada flor, cada nube, cada dragón está hecho con trocitos de platos y botellas rotas. Paciencia infinita convertida en arte.</p>
<p>Por fuera, piedra negra. Por dentro, un caleidoscopio. Hay sitios que no se pueden juzgar por la fachada.</p>

<h2>La tumba de Tu Duc</h2>
<p>De vuelta a las motos, y a por la siguiente: la de Tu Duc. Y no se parece en nada. Aquí no hay escalinatas imponentes ni dragones negros. Hay un jardín. Un lago enorme cubierto de hojas de loto y flores rosas, pinos altísimos, muros de piedra cubiertos de musgo y pabellones de madera con tejados de teja amarilla asomados al agua.</p>
{foto("2019-06-02-hue-tuduc-pabellon", "Un pabellón de madera con tejado de teja amarilla sobre pilotes en un lago, con lotos, pinos y un muro de piedra", "El pabellón sobre el agua", ancha=True)}
<p>Dicen que el emperador la construyó en vida y que venía aquí a pasear, a escribir poesía y a pescar en el lago. Viéndolo, se entiende: es un sitio para quedarse.</p>
{foto("2019-06-02-hue-tuduc-lotos", "Un lago cubierto de hojas de loto y flores rosas, con pinos y pabellones de tejado amarillo al fondo", "Un mar de lotos", ancha=True)}
{foto("2019-06-02-hue-tuduc-yo", "Con gafas de sol apoyado en una barandilla de piedra con remate amarillo, delante del lago de lotos y los pabellones", "Junto al lago de Tu Duc", vertical=True)}
<p class="remate">Uno quiso que lo recordaran entre dragones y mosaicos. El otro, entre lotos y silencio. Me quedo con los dos.</p>
"""


def cuerpo_capitulo_107():
    return f"""
<p>Si las tumbas son donde descansan los emperadores, aquí es donde vivían. En la orilla del río del Perfume se levanta la ciudadela imperial de Hue: kilómetros de murallas, fosos con agua y, en el centro, la ciudad prohibida, donde solo podían entrar la familia imperial y su corte.</p>

{trayecto(["Hanói", "Ninh Binh", "Hue", "España"], 2, estoy=True)}

<h2>La puerta del mediodía</h2>
<p>Se entra por la puerta de Ngo Mon, y es imposible no quedarse un momento quieto delante. Una muralla de piedra enorme y, encima, un pabellón de dos pisos de madera roja con tejados verdes y amarillos, rematados por dragones retorcidos en cada esquina. Cruzo el puente sobre el foso, abro los brazos y me hacen la foto. Parece que el palacio entero es mío.</p>
{foto("2019-06-03-hue-ciudadela-puerta", "Con los brazos abiertos en un puente de piedra delante de la puerta de Ngo Mon, con tejados de dragones y pabellones sobre la muralla", "La puerta de Ngo Mon", ancha=True)}

<h2>La torre de la bandera</h2>
<p>Enfrente, al otro lado de una explanada enorme de ladrillo, la torre de la bandera: una fortaleza de piedra escalonada y, encima, un mástil altísimo con la bandera de Vietnam, roja con su estrella amarilla, ondeando contra un cielo azul lleno de nubes de algodón.</p>
{foto("2019-06-03-hue-ciudadela-bandera", "De pie en una explanada de ladrillo delante de la torre de la bandera, con la bandera de Vietnam ondeando y nubes blancas", "La torre de la bandera", ancha=True)}

<h2>Jardines y lotos</h2>
<p>Dentro, buena parte de la ciudad prohibida quedó destruida en la guerra, y hoy son jardines amplios, con estanques, pabellones restaurados y caminos entre árboles. Hay estanques enteros cubiertos de hojas de loto, con alguna flor blanca asomando entre ellas.</p>
{foto("2019-06-03-hue-ciudadela-lotos", "Un estanque cubierto de grandes hojas de loto y algunas flores blancas, junto a un muro de piedra", "Estanque de lotos", ancha=True)}
<p>Y junto a uno de ellos, un árbol podado en forma de sombrilla perfecta, con una estructura metálica que le da forma, plantado en una maceta gigante. Me siento a su sombra, que el sol de Hue no perdona.</p>
{foto("2019-06-03-hue-ciudadela-arbol", "Sentado en una maceta gigante bajo un árbol podado en forma de sombrilla, junto a un estanque de lotos", "A la sombra de la sombrilla", vertical=True)}
<p class="remate">Murallas para proteger a un emperador. Hoy las cruzamos en pantalón corto y con la cámara colgada. Cómo cambian las cosas.</p>
"""


def cuerpo_capitulo_108():
    return f"""
<p>Me despido de Hue y de los chicos. Ahora toca bajar por la costa hasta Hoi An. Y para llegar, una experiencia nueva: el autobús nocturno vietnamita.</p>

{trayecto(["Hanói", "Hue", "Hoi An", "España"], 2, estoy=True)}

<h2>Dormir en un autobús</h2>
<p>No había visto nada igual en mi vida. En lugar de asientos, el autobús tiene literas: tres filas de camas reclinadas, dos pisos, cada uno con su manta y su hueco para meter las piernas. Te quitas los zapatos al subir, te tumbas y la carretera te va meciendo toda la noche. En España no los he visto nunca. Aquí son lo más normal del mundo.</p>
<p>Dormir, lo que se dice dormir, poco. Pero la experiencia la recomiendo.</p>

<h2>El timo de bienvenida</h2>
<p>Llego a Hoi An de madrugada, medio dormido. Y en la parada me esperan dos tipos con moto que se ofrecen a llevarme al hotel. Uno coge mi maleta y se la sube a su moto. El otro me lleva a mí. Hasta ahí, bien.</p>
<p>El problema es que no tenían ni idea de dónde estaba el hotel. Acabé yo poniendo el navegador del móvil y guiándoles. Y al llegar, les doy un billete, y se lo quedan. Me cobran más de cinco veces lo que vale el trayecto y no hay manera de que me devuelvan el cambio. Sonrisas, gestos de no entender y la maleta todavía en su moto.</p>
<p>Al final, lo dejas estar. Es la tasa del viajero cansado. Aprendes y sigues.</p>

<h2>El hotel</h2>
<p>Y entonces entro en el hotel, y se me olvida todo. Una habitación enorme con una cama de matrimonio blanca, paredes amarillas, cortinas oscuras y, en el baño, una bañera exenta de piedra blanca, con un abanico gigante colgado en la pared. Hasta me dejan un kimono de seda verde.</p>
{pareja(("2019-06-04-hoian-cama", "Una cama de matrimonio grande con sábanas blancas y cojines, pared amarilla con un panel blanco calado", "La cama", None), ("2019-06-04-hoian-banera", "Una bañera exenta de piedra blanca llenándose, con un gran abanico de bambú rojo en la pared", "La bañera", None))}
{pareja(("2019-06-04-hoian-kimono", "Selfie en el espejo con un kimono de seda verde, con la bañera y el abanico detrás", "Kimono de seda", None), ("2019-06-04-hoian-espuma", "Sonriendo dentro de la bañera llena de espuma hasta el cuello", "Después de un timo, espuma", None))}
<p>Después de semanas de hostels y literas, esto es un lujo. Y lo mejor: el precio. Un hotel así, en España, sería impensable para mí. Aquí cuesta lo que una noche de hostel en Australia. Tan a gusto estoy, que decido quedarme una noche más.</p>

<h2>Moto, playa y nada más</h2>
<p>Alquilo una moto y me dedico a lo que el cuerpo me pide: no hacer nada. Por la mañana, a la playa: kilómetros de arena blanca, sombrillas de paja, palmeras y un mar tranquilo y templado. Tumbona, gafas de sol y el ruido de las olas.</p>
{foto("2019-06-04-hoian-playa", "Una playa larga de arena blanca con sombrillas de paja, palmeras y el mar azul en calma", "La playa", ancha=True)}
{pareja(("2019-06-04-hoian-playa-2", "La orilla de la playa con bañistas, barcas redondas de bambú y una fila de sombrillas de paja", "Barcas redondas en la arena", None), ("2019-06-04-hoian-hamaca", "Selfie tumbado en una hamaca bajo una sombrilla de paja, con gafas de sol", "Modo descanso", None))}
<p>Y por la noche, en moto al centro, a cenar en restaurantes buenos por cuatro duros. Hoi An es eso: calma, comida rica y todo baratísimo.</p>
<p class="remate">Empezó con un timo. Terminó en una bañera de espuma. Hoi An sabe compensar.</p>
"""

def cuerpo_capitulo_109():
    return f"""
<p>Si Hoi An de día es calma, de noche es magia. En cuanto se pone el sol, el casco antiguo se llena de luz y de gente, y entiendes por qué todo el mundo habla de esta ciudad.</p>

{trayecto(["Hanói", "Hue", "Hoi An", "España"], 2, estoy=True)}

<h2>La ciudad de los farolillos</h2>
<p>Lo primero que ves son los farolillos. De seda, de todos los colores, colgando de los árboles, de los balcones, de cables que cruzan la calle. Se encienden todos a la vez y la ciudad se tiñe de naranja.</p>
{foto("2019-06-05-hoian-farolillos", "Farolillos de seda encendidos colgando de las ramas de un árbol de noche, sobre la entrada de una tienda", "Farolillos entre las ramas", vertical=True)}
<p>Desde una terraza en lo alto, se ve la calle principal del casco antiguo: casas bajas de fachadas amarillas, tejados de teja curva, tiendas abiertas, farolillos y un río de gente paseando sin prisa.</p>
{pareja(("2019-06-05-hoian-calle", "Una calle del casco antiguo vista desde arriba de noche, con casas amarillas de tejado de teja y gente paseando", "Casas amarillas", None), ("2019-06-05-hoian-calle-gente", "Una calle llena de gente y tiendas iluminadas vista desde un balcón de noche", "La calle, llena", None))}

<h2>El río de luces</h2>
<p>Y en el río, el espectáculo. Un puente iluminado en dorado, con arcos y farolillos rojos, y en el agua, los reflejos temblando de todos los colores. Barquitas llenas de velas, gente soltando farolillos de papel al río para pedir un deseo.</p>
{foto("2019-06-05-hoian-puente", "Un puente iluminado en dorado sobre el río de noche, con farolillos rojos y luces de colores reflejadas en el agua", "El río de las luces", ancha=True)}

<h2>Mercado nocturno</h2>
<p>Al lado del río, el mercado nocturno: puestos de recuerdos, farolillos para llevarse, cuencos, jabones, dulces de colores y vendedoras sentadas en taburetes de plástico, tomándose un té mientras esperan clientes.</p>
{foto("2019-06-05-hoian-mercado", "Un mercado nocturno con puestos de dulces, recuerdos y atrapasueños, una vendedora sentada en un taburete", "Mercado nocturno", vertical=True)}

<h2>La puerta de Ba Mu</h2>
<p>Y paseando, me encuentro con una puerta antigua, iluminada de dorado, con una ventana redonda en el centro, relieves de piedra y tejados curvos. Delante, un estanque que la refleja como un espejo. Una piedra con letras doradas me dice su nombre: la puerta del templo de Ba Mu.</p>
{pareja(("2019-06-05-hoian-bamu", "La puerta del templo de Ba Mu iluminada de noche, con una ventana redonda y relieves, reflejada en un estanque", "Reflejos dorados", None), ("2019-06-05-hoian-bamu-piedra", "Una piedra con el nombre de la puerta del templo de Ba Mu delante de la puerta iluminada", "La puerta de Ba Mu", None))}
<p class="remate">Hoi An no se visita. Se pasea de noche, despacio, con los ojos muy abiertos.</p>
"""


def cuerpo_capitulo_110():
    return f"""
<p>Último vuelo dentro de Vietnam. Desde el centro del país bajo hasta el sur, a Ho Chi Minh, la ciudad que todo el mundo sigue llamando Saigón. Voy a quedarme tres o cuatro noches. Y ya sé, desde el primer paseo, que van a saber a poco.</p>

{trayecto(["Hanói", "Hue", "Hoi An", "Saigón"], 3, estoy=True)}

<h2>La ciudad de las motos</h2>
<p>Si Hanói era caos, Saigón es caos con rascacielos. Torres de cristal, carteles publicitarios gigantes, cafeterías en cada esquina y, en cada rotonda, una marea de motos que no se detiene nunca. Gente con casco, niños con uniforme de colegio de paquete, sacos de mercancía atados al sillín. Cruzar la calle es un arte: caminas despacio, sin parar, y las motos te esquivan.</p>
{foto("2019-06-02-saigon-rotonda", "Una rotonda llena de motos y coches en el centro de Saigón, con una estatua en el centro, rascacielos y carteles publicitarios", "Una rotonda cualquiera", ancha=True)}

<h2>El hotel cápsula</h2>
<p>Y para dormir, algo nuevo: un hotel cápsula. La primera planta entera está llena de cápsulas, como pequeñas naves espaciales apiladas. El resto del edificio son habitaciones normales. Yo, por supuesto, elijo la cápsula.</p>
<p>Por dentro es una pasada. Paredes blancas que se iluminan de azul y morado, un panel de mandos con reloj digital, luz de lectura, enchufe USB, botón de emergencia y hasta un modo para dormir. Tele en la pared, una mesita para el portátil y una puerta redonda que se cierra como la escotilla de una nave. Me tumbo, estiro las piernas y me siento astronauta.</p>
{foto("2019-06-02-saigon-capsula-tele", "El interior de la cápsula iluminado de azul, con un panel de mandos, reloj digital y una tele en la pared", "La cabina de mando", ancha=True)}
{pareja(("2019-06-02-saigon-capsula-pies", "Tumbado en la cápsula con los pies estirados, la tele encendida y la escotilla redonda a un lado", "Modo astronauta", None), ("2019-06-02-saigon-capsula-portatil", "Un portátil abierto sobre la mesita de la cápsula, con la tele encendida detrás y todo iluminado de azul", "Oficina con luces de neón", None))}
<p>Y lo mejor está arriba. En la azotea, una piscina con vistas a la ciudad y un restaurante con desayuno bufé. Empezar el día con un café, un plato lleno y los rascacielos de Saigón alrededor. Así cualquiera.</p>
<p class="remate">Dormir en una nave espacial, desayunar en la azotea. Saigón ha empezado muy fuerte.</p>
"""

def cuerpo_capitulo_111():
    return f"""
<p>Saigón no solo son motos y rascacielos. Es, sobre todo, una ciudad con muchísima historia. Y en unas pocas manzanas del centro está casi toda. Así que estos días los dedico a caminar y a mirar.</p>

{trayecto(["Hanói", "Hue", "Hoi An", "Saigón"], 3, estoy=True)}

<h2>Un pedazo de Francia</h2>
<p>Lo primero que sorprende es lo francés que es todo. La catedral de Notre-Dame, de ladrillo rojo traído de Francia, con dos torres puntiagudas y un reloj en la fachada. Delante, una estatua de la Virgen sosteniendo el mundo, y un cielo gris que amenaza tormenta tropical.</p>
{foto("2019-06-04-saigon-catedral", "La catedral de Notre-Dame de Saigón, de ladrillo rojo con dos torres puntiagudas, y una estatua blanca de la Virgen delante bajo un cielo gris", "Notre-Dame de Saigón", vertical=True)}
<p>Justo al lado, la oficina central de correos. Por fuera, un palacio amarillo con ventanas verdes y un reloj enorme sobre la entrada. Por dentro, parece una estación de tren antigua: techos abovedados con arcos de hierro verde, columnas y, presidiendo la sala, un retrato gigante de Ho Chi Minh. Y sigue funcionando: la gente compra sellos y envía postales.</p>
{foto("2019-06-04-saigon-correos", "La fachada amarilla de la oficina central de correos, con ventanas verdes, un gran reloj sobre la entrada y la bandera de Vietnam", "La oficina de correos", ancha=True)}
{foto("2019-06-04-saigon-correos-dentro", "El interior de la oficina de correos con techos abovedados de arcos verdes y un gran retrato de Ho Chi Minh sobre un reloj", "Por dentro, una estación", ancha=True)}
<p>Y un poco más allá, la Ópera, con su gran arco en la fachada, estatuas de mujeres sosteniendo el balcón y ángeles en lo alto. Podría estar en París.</p>
{foto("2019-06-04-saigon-opera", "La Ópera de Saigón, un edificio de estilo francés con un gran arco en la fachada, estatuas y relieves", "La Ópera", ancha=True)}

<h2>El palacio donde acabó una guerra</h2>
<p>Después, el Palacio de la Reunificación. Un edificio blanco de los años sesenta, rodeado de césped y banderas rojas. Fue la sede del gobierno de Vietnam del Sur, y en 1975 los tanques entraron por su verja y la guerra terminó. Hoy se visita como un museo, con todo tal y como quedó.</p>
{foto("2019-06-04-saigon-palacio", "El Palacio de la Reunificación, un edificio blanco de cuatro plantas con una gran explanada de césped y banderas rojas", "El Palacio de la Reunificación", ancha=True)}

<h2>Un museo que no se olvida</h2>
<p>Y la visita más dura: el Museo de los Vestigios de la Guerra. Fuera hay aviones, tanques y helicópteros. Dentro, fotografías y testimonios de lo que vivió este país durante la guerra. No es un museo cómodo. Pero creo que hay que verlo para entender un poco mejor el país que llevo días recorriendo. Salgo en silencio y me quedo un rato sentado en la calle.</p>
{foto("2019-06-04-saigon-museo", "La fachada del Museo de los Vestigios de la Guerra con su nombre en letras doradas y un logo con una paloma", "Museo de los Vestigios de la Guerra", ancha=True)}
<p>Saigón tiene de todo: historia, ruido, calma, comida, cultura y una energía que engancha. De todas las ciudades de Vietnam, es la que más me ha gustado.</p>
<p class="remate">Llegué pensando que sería solo una escala. Me voy con ganas de volver.</p>
"""


def cuerpo_capitulo_112():
    return f"""
<p>Hoy toca excursión fuera de Saigón. A un par de horas al noroeste están los túneles de Cu Chi, una red enorme de galerías excavadas bajo tierra que se usó durante la guerra. Y para llegar, nada de autobús de mochileros: una furgoneta VIP.</p>

{trayecto(["Hanói", "Hue", "Hoi An", "Saigón"], 3, estoy=True)}

<h2>Mis compañeras de furgoneta</h2>
<p>En la furgoneta somos cuatro: yo y tres amigas que se conocieron en la universidad, una rusa y dos asiáticas, algo mayores que yo y simpatiquísimas. Desde el primer minuto me adoptan. Charlamos todo el camino, nos reímos, nos hacemos fotos unos a otros. Viajando solo, a veces la compañía aparece donde menos te la esperas.</p>

<h2>Un agujero en el suelo</h2>
<p>En el bosque, el guía, vestido de verde, se para en un claro cubierto de hojas secas. Aparta unas cuantas, levanta una tapa de madera camuflada y aparece un agujero rectangular. Diminuto. Del tamaño de una caja de zapatos grande. Por ahí entraban.</p>
<p>Y claro, me toca probar. Pie dentro, el otro. Me siento en el borde. Y empiezo a bajar.</p>
{pareja(("2019-06-05-cuchi-entrando", "Metiendo un pie en un agujero diminuto en el suelo del bosque, con el guía de uniforme verde y una de las viajeras sonriendo detrás", "Primer pie", None), ("2019-06-05-cuchi-sentado", "Sentado en el borde del agujero con una pierna dentro, entre las hojas secas", "A ver si quepo", None))}
{pareja(("2019-06-05-cuchi-metido", "Metido en el agujero hasta las rodillas, con las manos apoyadas en las hojas", "Cabe", None), ("2019-06-05-cuchi-tapa", "Asomando la cabeza desde el agujero sujetando la tapa cubierta de hojas sobre la cabeza", "Con la tapa en alto", None))}

<h2>Desaparecer</h2>
<p>Y luego, lo increíble. Bajo un poco más, otro poco, hasta que solo asoman los brazos sujetando la tapa. Y la cierro.</p>
{pareja(("2019-06-05-cuchi-casi", "Ya casi dentro del agujero, solo asoman la cabeza y los brazos con la tapa", "Bajando", None), ("2019-06-05-cuchi-brazos", "Solo se ven los brazos levantando la tapa y la coronilla", "Casi desaparecido", None))}
<p>Desde fuera, ya no se ve nada. Una rendija entre las hojas y, un momento después, ni eso: el suelo del bosque, lleno de hojas secas, como si allí no hubiera nadie. Y yo, ahí abajo, agachado en la oscuridad, con el corazón un poco acelerado.</p>
{pareja(("2019-06-05-cuchi-rendija", "La tapa cubierta de hojas casi cerrada, con una pequeña rendija oscura", "Una rendija", None), ("2019-06-05-cuchi-oculto", "El suelo del bosque cubierto de hojas secas sin rastro del agujero", "¿Dónde estoy?", None))}
<p>Ahí entiendes cómo funcionaba todo esto. Pasabas por encima y no veías nada. Debajo, kilómetros de túneles.</p>
<p>Y entonces, de golpe, levanto la tapa y salgo riendo, con hojas cayéndome por la cabeza. Las chicas aplauden. Yo me río de nervios.</p>
{foto("2019-06-05-cuchi-reaparece", "Riendo, saliendo del agujero con la tapa cubierta de hojas levantada sobre la cabeza", "Y reaparezco", ancha=True)}
<h2>Un campamento en el bosque</h2>
<p>El recorrido sigue por el bosque. Bajo una lona verde, figuras de guerrilleros a tamaño real: sombrero de ala, pañuelo de cuadros al cuello, sandalias hechas con neumáticos. Uno escribe en una libreta, otro descansa en una hamaca. Así vivían aquí, entre los árboles y bajo tierra.</p>
{foto("2019-06-05-cuchi-campamento", "Figuras de guerrilleros vestidos de verde con sombreros y pañuelos de cuadros, sentados bajo una lona en el bosque, uno en una hamaca", "El campamento", ancha=True)}
{pareja(("2019-06-05-cuchi-figura", "Agachado con mochila junto a la figura de una joven guerrillera con sombrero verde y trenzas, sentada en una hamaca", "Junto a una guerrillera", None), ("2019-06-05-cuchi-tanque", "De pie con la mano apoyada en un tanque oxidado bajo una lona en el bosque", "Un tanque abandonado", None))}
<p>Más allá, un tanque oxidado, con agujeros en el blindaje, que se quedó aquí para siempre. Y nuestro guía, un señor encantador que no paraba de contar historias, posando conmigo para el selfie.</p>
{foto("2019-06-05-cuchi-guia", "Selfie sonriendo con el guía del tour bajo una lona verde, con el tanque detrás", "Con nuestro guía", vertical=True)}

<h2>Las trampas</h2>
<p>El guía nos enseña también las trampas que se escondían en el suelo del bosque. Un trozo de césped que parece normal y que, con un palo, se abre en dos. Un agujero redondo con un cartel. No hace falta más explicación para entender por qué nadie caminaba aquí con tranquilidad.</p>
{pareja(("2019-06-05-cuchi-trampa-cesped", "El guía explicando una trampa camuflada bajo una alfombra de césped que se abre con un palo", "El suelo que se abre", None), ("2019-06-05-cuchi-trampa", "Un guía de uniforme verde junto a un agujero redondo en el suelo con un cartel de trampa", "Mejor no pisar", None))}

<h2>Bajo tierra</h2>
<p>Y luego, bajamos de verdad. Escaleras estrechas, una sala excavada en la tierra donde caben unas pocas personas y, desde allí, un túnel bajo y estrecho, iluminado solo por alguna vela. Hay que ir agachado, casi en cuclillas, con la espalda rozando el techo. Hace calor, huele a tierra húmeda y en pocos minutos entiendes que aquí abajo se vivía durante días.</p>
{foto("2019-06-05-cuchi-sala", "Una sala subterránea excavada en la tierra con varias personas del grupo, el guía de verde y una de mis compañeras subiendo por la escalera", "Una sala bajo tierra", ancha=True)}
{foto("2019-06-05-cuchi-tunel", "Un túnel estrecho y bajo excavado en la tierra, con el guía avanzando agachado y una vela al fondo", "El túnel", ancha=True)}
<p>Salir otra vez a la luz es un alivio. Y un respeto enorme por quienes pasaron años así.</p>

<h2>Papel de arroz y comida con amigas</h2>
<p>Al final del recorrido, algo más amable: una mujer preparando papel de arroz al fuego, extendiendo las láminas redondas sobre esteras de bambú para que se sequen.</p>
{foto("2019-06-05-cuchi-arroz", "Una mujer vestida de negro haciendo papel de arroz junto a un fogón, con láminas redondas secándose sobre esteras de bambú", "Papel de arroz", ancha=True)}
<p>Y para terminar, foto con mis compañeras de furgoneta y comida todos juntos. Rollitos, sopa, cerveza y risas. Habíamos empezado el día siendo desconocidos y lo acabamos brindando como amigos.</p>
{pareja(("2019-06-05-cuchi-grupo", "Con las tres viajeras de la furgoneta, dos sentadas y una de pie a mi lado, sonriendo", "Mis compañeras de furgoneta", None), ("2019-06-05-cuchi-comida", "Brindando con las tres compañeras en una mesa con mantel blanco llena de platos vietnamitas", "Brindis final", None))}
<p class="remate">Unos segundos bajo tierra bastaron para entender un poco más lo que vivió esta gente. Y el día, con mis tres amigas nuevas, todavía no había terminado.</p>
"""


def cuerpo_capitulo_113():
    return f"""
<p>Salimos de los túneles con barro en las zapatillas y el día todavía a medias. Y la furgoneta, en lugar de volver a Saigón, sigue hacia el sur: al delta del Mekong, donde el río más largo del sudeste asiático se abre en cientos de brazos antes de llegar al mar.</p>

{trayecto(["Saigón", "Cu Chi", "Delta del Mekong", "Saigón"], 2, estoy=True)}

<h2>En barco por el río</h2>
<p>Subimos a un barco que parece un salón flotante: sillones de madera tallados y barnizados, una mesita con cafés helados y tumbonas azules. El río es enorme, marrón, ancho como un lago, lleno de barcazas que van y vienen. Los cuatro, ya como si nos conociéramos de toda la vida.</p>
{foto("2019-06-05-mekong-barco", "Con mis tres compañeras sentados en sillones de madera tallada alrededor de una mesa con cafés helados, en un barco por el río", "Café helado en el Mekong", ancha=True)}

<h2>Abejas, frutas y un carro con poni</h2>
<p>En una de las islas del delta paramos en una granja de abejas. Una chica saca un panal lleno de abejas, cientos, y se lo acerca a la cara como si nada. Nosotros, mirándola a una distancia prudente.</p>
{pareja(("2019-06-05-mekong-abejas", "Una chica con blusa rosa sujetando un panal cubierto de abejas y mirándolo de cerca", "Sin miedo a las abejas", None), ("2019-06-05-mekong-fruta", "Sosteniendo un racimo enorme de frutos de palmera de agua, oscuros y en forma de estrella", "Una fruta rarísima", None))}
<p>Por el camino, un racimo enorme de frutos de palmera de agua, oscuros, duros, que parecen sacados de otro planeta. Y luego, para movernos entre las casas y los huertos, un carro con toldo tirado por un poni pequeñito, con plumas en la cabeza y una señora con sombrero cónico guiándolo.</p>
{pareja(("2019-06-05-mekong-carro", "Con mis tres compañeras sentados en un carro con toldo tirado por un poni, en una carretera entre vegetación", "Nuestro carruaje", None), ("2019-06-05-mekong-caballo", "Un poni enganchado a un carro con toldo y una mujer con sombrero cónico a su lado, junto a palmeras y carteles", "La conductora y su poni", None))}

<h2>Música bajo el techo de paja</h2>
<p>Después, en un merendero bajo un techo de paja, nos sirven té y frutas mientras una chica con un vestido tradicional rosa, un áo dài, canta canciones del sur acompañada por un hombre que toca una especie de guitarra de caja redonda. Una voz aguda, delicada, que no entiendo pero me llega.</p>
{foto("2019-06-05-mekong-musica", "Una cantante con un vestido tradicional rosa de flores junto a un músico que toca un instrumento de caja redonda bajo un techo de paja", "Canciones del sur", ancha=True)}

<h2>Canoa entre palmeras</h2>
<p>Y lo mejor para el final. Nos ponemos el sombrero cónico, subimos a una canoa larga y estrecha, de madera azul, y una señora, también con sombrero y con la cara tapada del sol, rema por canales cada vez más estrechos. A los lados, palmeras de agua que casi se tocan sobre nuestras cabezas. Agua color chocolate, silencio y risas.</p>
{foto("2019-06-05-mekong-canoa", "Selfie en una canoa estrecha por un canal entre palmeras, todos con sombreros cónicos, saludando", "Sombreros cónicos en la canoa", vertical=True)}
{foto("2019-06-05-mekong-canoa-2", "Selfie en la canoa con mis compañeras y el guía, con la barquera y el canal entre palmeras detrás", "Por los canales", vertical=True)}
<p class="remate">Empezamos la mañana bajo tierra y la terminamos sobre el agua. Y lo mejor del día no estaba en ningún mapa: eran las tres personas sentadas a mi lado.</p>
"""


def cuerpo_capitulo_114():
    return f"""
<p>Adiós, Vietnam. Casi dos semanas, de Hanói a Saigón, y me voy con la sensación de haberme dejado medio país por ver. Pero el calendario manda: en Valencia me esperan a mediados de junio y solo queda una parada antes de volver a casa. Tailandia.</p>
<p>Llegué ayer a Bangkok. Tres noches aquí y después, ya veremos. Es raro escribir esto, pero por primera vez en mucho tiempo el viaje tiene fecha de final.</p>

{trayecto(["Bali", "Singapur", "Vietnam", "Tailandia", "España"], 3, estoy=True)}

<h2>Pantalón largo y mucho oro</h2>
<p>Primera visita, la obligatoria: el Gran Palacio. Aquí no se entra en pantalón corto ni con los hombros al aire, así que voy de blanco de arriba abajo, con pantalón largo y el calor pegado a la espalda.</p>
<p>Y nada más cruzar la puerta, lo entiendes todo. Una estupa dorada que brilla como si tuviera luz propia, tejados verdes y naranjas que terminan en puntas curvadas, torres cubiertas de mosaicos. Parece que alguien haya pintado una ciudad entera con purpurina.</p>
{foto("2019-06-07-bangkok-palacio-patio", "Un patio del Gran Palacio con dos árboles podados en forma de cono, un pabellón blanco con tejados verdes y rojos y, detrás, una estupa dorada y dos torres", "La primera vista", ancha=True)}
{pareja(("2019-06-07-bangkok-palacio-chedi", "La gran estupa dorada en forma de campana, vista desde la escalera, con una puerta puntiaguda en el centro", "La estupa dorada", None), ("2019-06-07-bangkok-palacio-mondop", "Un edificio cubierto de columnas doradas con un tejado en forma de aguja y, al lado, una torre cubierta de mosaicos", "Columnas de oro", None))}
<p>La estupa, de cerca, impresiona todavía más. Una campana de oro enorme con una aguja que se pierde en el cielo. Al lado, un edificio entero sostenido por columnas doradas que parecen hechas de encaje.</p>

<h2>El Buda Esmeralda</h2>
<p>En el centro de todo está el templo más sagrado de Tailandia, el del Buda Esmeralda. Por fuera, columnas cubiertas de mosaicos azules y dorados, un tejado que parece que va a echar a volar y cientos de turistas con paraguas para protegerse del sol.</p>
{foto("2019-06-07-bangkok-palacio-esmeralda", "El templo del Buda Esmeralda, con columnas doradas y mosaicos de colores, tejados rematados en puntas doradas, palmeras y turistas con paraguas", "El templo del Buda Esmeralda", ancha=True)}
<p>Para entrar, zapatos fuera. Hay estanterías enteras llenas de zapatillas. Y una sombrilla con un mensaje que me hace gracia y me parece muy justo a la vez: «Buddha is not for decoration». Buda no es un adorno.</p>
<p>Dentro no se pueden hacer fotos, así que lo guardo en la memoria: un Buda pequeño, de jade verde, subido en lo alto de un altar dorado. Mucho más pequeño de lo que imaginaba. Y aun así, la gente se arrodilla en silencio delante de él como si fuera enorme. Lo visten con ropa distinta según la estación del año, y quien le cambia la ropa es el propio rey.</p>
{foto("2019-06-07-bangkok-palacio-yo", "De pie junto a un pequeño santuario dorado y azul, con el templo del Buda Esmeralda detrás y una sombrilla con el texto Buddha is not for decoration", "Antes de descalzarme")}

<h2>Un palacio europeo con sombrero tailandés</h2>
<p>Pasado el templo, empieza la parte de palacio de verdad. Y aquí viene la sorpresa: un edificio que parece sacado de una avenida de París, con columnas, balcones y ventanas en arco, pero con tejados tailandeses dorados encima. Como si a un palacio europeo le hubieran puesto un sombrero de aquí.</p>
{foto("2019-06-07-bangkok-palacio-chakri", "El salón del trono del Gran Palacio, un edificio blanco de estilo europeo con tres tejados tailandeses dorados terminados en agujas, y árboles podados en forma de bolas", "Europa abajo, Tailandia arriba", ancha=True)}
{pareja(("2019-06-07-bangkok-palacio-pabellones", "Pabellones con tejados naranjas, verdes y azules, árboles podados en forma de bolas y turistas con paraguas", "Árboles como bonsáis gigantes", None), ("2019-06-07-bangkok-palacio-dusit", "Un salón del trono blanco con tejados dorados y rojos, con andamios en un lateral, delante de un césped con un gran macetero", "Con andamios y todo", None))}
<p>Los jardines también tienen su cosa: árboles podados en forma de bolas, como bonsáis gigantes. Y un salón del trono blanco y dorado con andamios en un lateral. Hasta los palacios necesitan una mano de pintura.</p>

<h2>El guardia que no parpadea</h2>
<p>En la entrada del salón, elefantes de bronce a cada lado de la escalera. Y junto a una garita, un guardia real: uniforme blanco impecable, casco con adornos dorados, fusil a un lado y la mirada fija en algún punto del horizonte.</p>
{pareja(("2019-06-07-bangkok-palacio-elefante", "Una esquina del salón del trono con columnas, puertas negras y doradas y una estatua de bronce de un elefante en primer plano", "Elefantes en la escalera", None), ("2019-06-07-bangkok-palacio-guardia", "De pie junto a un guardia real vestido de blanco con casco y fusil, delante de su garita y una estatua de un elefante", "Firmes los dos", None))}
<p>Me pongo a su lado, con las manos a la espalda, intentando estar tan serio como él. No lo consigo. Él no mueve ni una pestaña.</p>
<p class="remate">Salgo del palacio con la cámara llena de oro y la sensación de que Bangkok acaba de empezar. Y a cinco minutos andando me espera un Buda tumbado que no cabe en ninguna foto.</p>
"""


def cuerpo_capitulo_115():
    return f"""
<p>Del Gran Palacio a Wat Pho se va andando: solo hay que bordear la muralla. Y por fuera no parece gran cosa. Un templo más, pienso. Hasta que entro en el salón alargado del fondo.</p>

<h2>Un Buda que no cabe en la foto</h2>
<p>Ahí está, tumbado de lado, con la cabeza apoyada en la mano. Mide 46 metros de largo y 15 de alto, y está cubierto entero de pan de oro. El salón está hecho a su medida, tan justo que las columnas casi le rozan y no hay forma de verlo entero de un vistazo.</p>
{foto("2019-06-07-bangkok-watpho-reclinado", "El Buda reclinado de Wat Pho visto a lo largo, un cuerpo dorado enorme tumbado de lado con la cabeza al fondo", "Tumbado de lado", ancha=True)}
<p>Lo intento de todas las maneras. Desde la cabeza, mirando hacia arriba, con la cara dorada apoyada en la mano y una sonrisa tranquila, como si estuviera a punto de quedarse dormido.</p>
{foto("2019-06-07-bangkok-watpho-cara", "La cara dorada del Buda reclinado vista desde abajo, apoyada sobre la mano, con el techo rojo y dorado detrás", "La cara, desde abajo", ancha=True)}
<p>Al final hago lo que hace todo el mundo: me rindo y me hago un selfie con su cabeza al fondo. Detrás, un cartel avisa de que cuidado con los carteristas. Hasta delante de Buda hay que vigilar la mochila.</p>
{foto("2019-06-07-bangkok-watpho-selfie", "Selfie con el Buda reclinado dorado detrás y un cartel que avisa de los carteristas", "Selfie con Buda", vertical=True)}

<h2>Descalzo delante de Buda</h2>
<p>Wat Pho es mucho más que el Buda tumbado. Es un laberinto de patios, salas y galerías. En una de ellas, un Buda sentado con varios discípulos dorados de espaldas, sentados frente a él, y flores rosas a los lados. Me descalzo, me siento en la alfombra con las piernas cruzadas, junto las manos y me quedo un momento así, en silencio.</p>
{foto("2019-06-07-bangkok-watpho-sentado", "Sentado con las piernas cruzadas y las manos juntas sobre una alfombra, delante de un gran Buda dorado con discípulos dorados de espaldas y flores rosas", "Un momento de calma", vertical=True)}
<p>En otro rincón, un pasillo estrecho con budas dorados en fila contra la pared, uno detrás de otro, y al fondo un pequeño altar con retratos antiguos, figuras doradas y ramos de flores frescas.</p>
{foto("2019-06-07-bangkok-watpho-altar", "Un pasillo con budas dorados sentados en fila contra la pared y, al fondo, un altar con retratos antiguos, figuras doradas y ramos de flores", "Budas en fila", ancha=True)}

<h2>Estupas de cerámica</h2>
<p>Fuera, en los patios, el templo cambia de color. Las estupas no son de oro, sino que están cubiertas de trocitos de cerámica que forman flores verdes, amarillas y azules. Desde lejos parecen bordadas. Hay decenas, de todos los tamaños, entre árboles y tejados naranjas.</p>
{foto("2019-06-07-bangkok-watpho-chedis", "Un grupo de estupas cubiertas de cerámica de colores con forma de flores, bajo un árbol y junto a un edificio de tejado naranja", "Estupas bordadas", ancha=True)}

<h2>El salón principal</h2>
<p>La última sala es la más solemne. Un Buda dorado sentado sobre un altar de varios pisos, bajo un parasol dorado, con las paredes pintadas de escenas antiguas, lámparas de cristal colgando del techo y flores rosas a sus pies. Aquí dentro el ruido de los turistas se apaga solo.</p>
{foto("2019-06-07-bangkok-watpho-ubosot", "Un Buda dorado sentado bajo un parasol dorado, sobre un altar de varios pisos con flores rosas y amarillas, con murales antiguos en la pared", "El salón principal", vertical=True)}
<p class="remate">Salgo de Wat Pho con los pies cansados y la cabeza llena de oro. Pero el día todavía no ha terminado: al otro lado del río me espera el Templo del Amanecer.</p>
"""


def cuerpo_capitulo_116():
    return f"""
<p>Wat Arun está justo enfrente de Wat Pho, pero en la otra orilla del río Chao Phraya. Así que toca cruzar el agua.</p>

<h2>Barcas de colores</h2>
<p>El río es ancho, marrón y no para quieto. Barcas alargadas, pintadas de rosa, verde y amarillo, con neumáticos colgando de los lados para no golpearse, van y vienen cargadas de gente. Y al fondo, en la otra orilla, la torre de Wat Arun, alta y blanca, por encima de todo lo demás.</p>
{foto("2019-06-07-bangkok-watarun-rio", "Wat Arun a la orilla del río Chao Phraya, con su gran torre blanca, y dos barcas alargadas de colores llenas de gente en primer plano", "Cruzando el Chao Phraya", ancha=True)}

<h2>Una torre de porcelana</h2>
<p>De lejos, la torre parece de piedra blanca. Pero cuando llegas a sus pies y miras hacia arriba, descubres que está cubierta de miles de trocitos de porcelana de colores formando flores, hojas y dibujos. Cada centímetro. Y entre terraza y terraza, figuras de demonios con los brazos en alto que parecen sostener la torre para que no se venga abajo.</p>
{foto("2019-06-07-bangkok-watarun-torre", "La torre de Wat Arun vista desde abajo, cubierta de porcelana de colores con dibujos de flores, con figuras de demonios sosteniendo una de las terrazas y gente asomada", "Mirando hacia arriba", vertical=True)}
<p>La gente sube por escaleras empinadísimas hasta las terrazas y se asoma entre los adornos. Desde abajo parecen diminutos.</p>

<h2>El último Buda del día</h2>
<p>Antes de irme, entro en el salón del templo. Un Buda dorado sentado, con una banda brillante cruzada sobre el pecho, delante de un arco puntiagudo rojo y verde. Dos lámparas de cristal a los lados y unas paredes blancas cubiertas de florecitas pintadas. Es más pequeño y más tranquilo que los que he visto antes, y quizá por eso me gusta tanto.</p>
{foto("2019-06-07-bangkok-watarun-buda", "Un Buda dorado sentado con una banda brillante sobre el pecho, delante de un arco rojo y verde, con dos lámparas de cristal y paredes blancas con flores pintadas", "Un Buda más tranquilo", vertical=True)}
<p class="remate">Tres templos en un día y la sensación de haber visto más oro que en toda mi vida. Me quedan pocos días en el sudeste asiático. Y mañana salgo de Bangkok de excursión.</p>
"""


def cuerpo_capitulo_117():
    return f"""
<p>Hoy toca salir de Bangkok. Excursión de un día hacia el norte, siguiendo el río, con tres paradas: un palacio de verano, un mercado flotante y las ruinas de Ayutthaya, la antigua capital. El día promete.</p>

{trayecto(["Bangkok", "Bang Pa-In", "Mercado flotante", "Ayutthaya", "Bangkok"], 1, estoy=True)}

<h2>El palacio de verano</h2>
<p>Bang Pa-In era el sitio donde los reyes de Siam venían a escapar del calor. Y se nota que tenían buen gusto. Jardines enormes, estanques tranquilos, puentes blancos y, en medio del agua, un pabellón tailandés dorado que parece flotar.</p>
{foto("2019-06-08-bangpain-pabellon", "Un pabellón tailandés dorado con tejado de colores en medio de un estanque, reflejado en el agua, con un edificio de columnas blancas detrás", "El pabellón sobre el agua", ancha=True)}
<p>Lo curioso es todo lo que lo rodea. Un edificio con columnas que parece un templo griego, otro blanco con arcos que podría estar en cualquier ciudad europea. Mezcla de estilos sin ningún complejo. Y yo, en vaqueros y camiseta, posando como si fuera de la familia real.</p>
{pareja(("2019-06-08-bangpain-barandilla", "Apoyado en una barandilla blanca de hierro forjado, con el pabellón dorado y un edificio blanco de estilo europeo reflejados en el estanque", "Con el pabellón detrás", None), ("2019-06-08-bangpain-buganvilla", "Apoyado en una balaustrada blanca junto a una buganvilla, con el pabellón dorado sobre el estanque detrás", "Entre buganvillas", None))}

<h2>Un faro a rayas y un palacio chino</h2>
<p>Seguimos paseando y el palacio sigue sorprendiendo. Una torre de vigilancia a rayas rojas y amarillas, con balcones de hierro, que parece un faro que se ha perdido tierra adentro.</p>
{foto("2019-06-08-bangpain-torre", "Una torre alta a rayas rojas y amarillas con balcones de hierro, sobre una base redonda con arcos, al final de un puente blanco", "Un faro sin mar", vertical=True)}
<p>Y un poco más allá, un palacio completamente chino: rojo, con tejados amarillos de cerámica y dragones subidos en cada esquina. En el mismo jardín, Tailandia, Europa y China. Como si el rey hubiera querido traerse el mundo entero a casa.</p>
{foto("2019-06-08-bangpain-chino", "Un palacio de estilo chino de dos pisos, rojo con tejados amarillos y dragones de cerámica en lo alto, rodeado de césped", "China en el jardín", ancha=True)}

<h2>Las tiendas son barcas</h2>
<p>Siguiente parada: el mercado flotante de Ayothaya. Casas de madera con techos de paja sobre el agua, puentes cubiertos de flores y canales de agua verdosa.</p>
<p>Aquí las tiendas son barcas. Una señora con blusa morada vende cocos desde su barca, bajo una sombrilla, sin moverse de la silla. Por debajo de los puentes pasan barcas con toldo llenas de gente, y en las orillas todo el mundo bebe, come y se hace fotos.</p>
{foto("2019-06-08-mercado-cocos", "Una mujer con blusa morada vendiendo cocos desde una barca de madera bajo dos sombrillas, junto a un puesto con techo de paja lleno de gente", "La tienda de cocos", ancha=True)}
{foto("2019-06-08-mercado-barca", "Una barca con toldo llena de turistas pasando bajo un puente de madera cubierto de flores, junto a casas con techo de paja", "Bajo el puente de flores", ancha=True)}
<p class="remate">Un palacio de reyes y un mercado sobre el agua. Y todavía faltaba lo mejor del día: una ciudad entera en ruinas.</p>
"""


def cuerpo_capitulo_118():
    return f"""
<p>Ayutthaya fue la capital de Siam durante más de cuatrocientos años. Una de las ciudades más ricas de Asia, con cientos de templos y palacios. Hasta que en 1767 el ejército birmano la arrasó. Lo que queda hoy son ruinas de ladrillo rojo repartidas por toda la ciudad. Y solo caminar entre ellas ya pone la piel de gallina.</p>

{trayecto(["Bangkok", "Bang Pa-In", "Mercado flotante", "Ayutthaya", "Bangkok"], 3, estoy=True)}

<h2>La cabeza entre las raíces</h2>
<p>Empezamos por Wat Mahathat y por la imagen más famosa de Ayutthaya. Junto a un muro de ladrillo, un árbol enorme con raíces que caen como cortinas. Y entre ellas, atrapada, una cabeza de Buda de piedra, con los ojos cerrados y una sonrisa tranquila, como si no le importara nada estar ahí.</p>
{foto("2019-06-08-ayutthaya-cabeza", "Una cabeza de Buda de piedra atrapada entre las raíces grises de un árbol, delante de un muro de ladrillo y sobre el césped", "Atrapada por el árbol", ancha=True)}
<p>Nadie sabe con seguridad cómo llegó hasta ahí. La teoría más repetida es que cayó durante la destrucción de la ciudad y que, con los años, el árbol creció a su alrededor hasta abrazarla. Para hacerte la foto hay una norma: no puedes quedar por encima de la cabeza de Buda. Así que me siento en el suelo, con las piernas cruzadas, más bajo que él.</p>
{foto("2019-06-08-ayutthaya-cabeza-yo", "Sentado con las piernas cruzadas delante de un árbol cuyas raíces rodean una cabeza de Buda de piedra", "Siempre por debajo de Buda", vertical=True)}

<h2>Budas sin cabeza</h2>
<p>El resto del templo cuenta la otra parte de la historia. Torres de ladrillo rojo a medio caer, con algún Buda todavía sentado en su sitio. Y por todas partes, budas sin cabeza. En fila contra un muro, uno detrás de otro, sobre los muros, en los rincones. Los invasores las cortaron, y muchas otras desaparecieron después, robadas.</p>
{foto("2019-06-08-ayutthaya-buda-prang", "Un Buda de piedra sentado delante de una torre de ladrillo rojo en ruinas, entre árboles", "Uno que conserva la cabeza", vertical=True)}
{foto("2019-06-08-ayutthaya-fila", "Una fila de budas de piedra sin cabeza sentados contra un muro de ladrillo, junto a un camino y estupas en ruinas", "En fila y sin cabeza", ancha=True)}
{pareja(("2019-06-08-ayutthaya-sin-cabeza", "Budas sin cabeza sobre muros de ladrillo en ruinas, junto a la base de una gran estupa", "Lo que queda", None), ("2019-06-08-ayutthaya-ruinas", "Restos de un gran templo de ladrillo derrumbado y una estupa alta en pie a la derecha", "Ladrillo y silencio", None))}
<p>Impresiona. Es como pasear por un sitio al que le arrancaron algo y nunca se lo devolvieron. Y aun así, alguien ha vestido a uno de los budas con una tela amarilla, como si siguiera siendo un templo vivo. Que lo es.</p>
{foto("2019-06-08-ayutthaya-buda-amarillo", "Un Buda de piedra oscura sentado, cubierto con una tela amarilla y dorada, delante de las ruinas de ladrillo", "Vestido de amarillo", ancha=True)}
{foto("2019-06-08-ayutthaya-prangs", "Tres torres de ladrillo rojo en ruinas con plantas creciendo en lo alto, entre árboles y césped", "Torres de ladrillo", ancha=True)}

<h2>Las tres estupas de los reyes</h2>
<p>Después, Wat Phra Si Sanphet. Era el templo del palacio real, el más importante de la ciudad. Y lo que queda son tres estupas grises enormes, en fila, con escaleras empinadísimas a los lados. Guardan las cenizas de tres reyes. Me quedo un rato quieto delante de ellas, con la mochila a la espalda, sin decir nada.</p>
{foto("2019-06-08-ayutthaya-chedis", "Las tres grandes estupas grises de Wat Phra Si Sanphet en fila, con escaleras a los lados, y una estupa de ladrillo rojo en primer plano", "Las tres estupas", ancha=True)}
{foto("2019-06-08-ayutthaya-yo-chedis", "De espaldas con la mochila, mirando las tres estupas grises entre árboles", "Sin palabras", ancha=True)}

<h2>Un Buda dorado para terminar</h2>
<p>Y justo al lado, el contraste: un salón rojo nuevo y, dentro, uno de los budas de bronce más grandes de Tailandia, dorado de arriba abajo, sentado con una mano sobre la rodilla. Después de un día entre ruinas, volver a ver un Buda entero, brillante, mirándote desde arriba, sienta bien.</p>
{foto("2019-06-08-ayutthaya-buda-dorado", "Un enorme Buda dorado sentado visto desde abajo, con una mano sobre la rodilla, dentro de un salón con techo rojo", "El gigante dorado", vertical=True)}
<p class="remate">Un palacio, un mercado y una ciudad en ruinas en un solo día. Mañana me despido de Bangkok. Y el viaje, aunque ya huele a final, todavía no ha terminado.</p>
"""


def cuerpo_capitulo_119():
    return f"""
<p>Adiós, Bangkok. Tres días de templos, oro y ruinas, y ahora toca lo contrario: nada que visitar, nada que madrugar. Vuelo al sur, a Krabi, para pasar mis últimas noches de viaje junto al mar. Las últimas. Todavía me cuesta escribirlo.</p>

{trayecto(["Bali", "Singapur", "Vietnam", "Bangkok", "Railay", "España"], 4, estoy=True)}

<h2>Solo se llega en barca</h2>
<p>Railay está en tierra firme, pero es como si fuera una isla: unas paredes de roca enormes la separan del resto de la costa y no hay carretera que llegue. Así que desde Krabi subo a una barca de madera estrecha, de las de cola larga, con un motor que hace un ruido infernal, y salimos a mar abierto.</p>
{foto("2019-06-09-railay-llegada", "La proa de una barca de madera con borde azul avanzando por agua verde hacia una costa de acantilados", "Rumbo a Railay", vertical=True)}
<p>Y entonces aparecen. Torres de roca caliza que salen directamente del agua, cubiertas de selva, con paredes naranjas, grises y negras que caen a pico sobre playas pequeñas. Voy mirando a un lado y a otro sin saber dónde poner los ojos.</p>
{foto("2019-06-09-railay-bahia", "Una bahía de agua verde con un gran peñasco de roca a la izquierda y una costa de selva y acantilados a la derecha", "Llegando a la bahía", ancha=True)}
{pareja(("2019-06-09-railay-pico", "Un peñasco de roca con paredes verticales sobre una ladera de selva, junto a una playa estrecha y agua verde", "Paredes de roca", None), ("2019-06-09-railay-acantilados", "Acantilados de roca caliza naranja y gris cubiertos de vegetación sobre una playa de arena y agua verde", "Selva sobre el mar", None))}

<h2>Mi última casa del viaje</h2>
<p>Esta vez nada de hostel ni de cápsulas: un resort para despedirme del viaje como se merece. Dejo la mochila y bajo directamente a la playa.</p>
<p>Arena blanca y fina, agua de color verde turquesa, barcas de cola larga varadas en la orilla y, al fondo, una montaña de roca gigantesca que parece que alguien ha dejado caer ahí por error. La gente camina por la orilla, se baña, se tumba. Nadie tiene prisa.</p>
{foto("2019-06-09-railay-playa", "La playa de Railay con arena blanca, barcas de cola larga en la orilla y una enorme pared de roca caliza cubierta de selva", "La playa de Railay", ancha=True)}
<p class="remate">Llevo meses moviéndome sin parar. Y aquí, por primera vez, no tengo ninguna gana de ir a ningún otro sitio.</p>
"""


def cuerpo_capitulo_120():
    return f"""
<p>Que no tenga ganas de ir a ningún sitio no significa que me vaya a quedar quieto. Hoy toca el tour de las cuatro islas: un día entero saltando de isla en isla por el mar de Andamán.</p>

<h2>Paredes que caen al mar</h2>
<p>Salimos bordeando la costa. Desde el agua, los acantilados son todavía más impresionantes: paredes verticales de cientos de metros, con estalactitas colgando como si fueran cera derretida, y la selva agarrada a cualquier saliente.</p>
{pareja(("2019-06-10-islas-acantilado", "Una gran pared de roca caliza cubierta de selva sobre una playa estrecha, vista desde el agua verde", "Desde el agua", None), ("2019-06-10-islas-costa", "Una costa de acantilados y selva con un peñasco alto a la izquierda, vista desde el agua", "Acantilados y selva", None))}

<h2>Una cueva con ofrendas muy particulares</h2>
<p>La primera parada es la playa de Phra Nang. A un lado, una roca enorme con una cueva abierta en la base y estalactitas que cuelgan hasta casi tocar el agua. La gente se baña justo debajo.</p>
{foto("2019-06-10-islas-cueva", "Una roca enorme con estalactitas colgando sobre el agua verde y la entrada de una cueva en la base, junto a una playa de arena", "La roca de Phra Nang", vertical=True)}
<p>Y dentro de la cueva, la sorpresa del día. Un santuario dedicado a una princesa del mar, lleno de ofrendas. Pero no son flores ni velas: son cientos de figuras de madera con forma fálica, de todos los tamaños y colores, decoradas con cintas. Los pescadores las dejan para pedir buena suerte en el mar, y quienes quieren tener hijos, para pedir fertilidad. Me quedo un rato mirando sin saber muy bien qué cara poner.</p>
{foto("2019-06-10-islas-ofrendas", "Un montón de ofrendas de madera de colores con cintas dentro de una cueva, alrededor de una roca", "Ofrendas para la princesa", vertical=True)}

<h2>Islotes de postal</h2>
<p>Desde la playa se ven dos islotes de roca en medio del mar, uno redondo y otro alto como una torre, con lanchas pasando por delante. Me meto en el agua y me quedo ahí, con el agua por el pecho, mirándolos.</p>
{foto("2019-06-10-islas-islotes", "Dos islotes de roca caliza cubiertos de selva en medio de un mar turquesa, con una lancha pasando por delante", "Dos islotes en el mar", ancha=True)}
{foto("2019-06-10-islas-selfie", "Selfie de perfil con gafas de sol, metido en el mar, con los dos islotes de roca detrás", "Con el agua por el pecho")}

<h2>En bañador y sin prisa</h2>
<p>El resto del día es eso: subir a la lancha, sentarme en la borda, dejar que el aire me seque, bajar en otra isla, nadar, volver a subir. Con el pelo lleno de sal y la piel cada vez más morena.</p>
{pareja(("2019-06-10-islas-lancha", "Sentado en la proa de una lancha en bañador, mirando hacia una isla cubierta de selva y agua transparente", "Mirando la isla", None), ("2019-06-10-islas-lancha-risa", "Sonriendo sentado en la borda de una lancha, en bañador, con una isla verde en el mar detrás", "Sin pensar en nada", None))}
{foto("2019-06-10-islas-isla", "Una isla de roca cubierta de selva en medio del mar, con una lengua de arena y otras montañas al fondo", "Una isla más", ancha=True)}
<p class="remate">Quedan pocos días para volver a España. Y por primera vez en todo el viaje, no estoy pensando en el siguiente destino. Estoy pensando en casa.</p>
"""


def cuerpo_capitulo_121():
    return f"""
<p>Penúltimo día en Tailandia. Mañana a estas horas estaré subido a un avión rumbo a España. Hacer la mochila por última vez se me ha hecho raro: cada cosa que meto tiene una historia de algún sitio del mundo.</p>

{trayecto(["Railay", "Krabi", "Bangkok", "España"], 1, estoy=True)}

<h2>Un templo blanco</h2>
<p>Antes de dejar el sur, una última excursión por Krabi. Y una última sorpresa: un templo completamente blanco, con tejados azules, en lo alto de una escalinata. Las barandillas son serpientes doradas con la boca abierta que bajan desde arriba, y a los lados, farolas blancas en fila como si fueran centinelas.</p>
{foto("2019-06-13-krabi-templo", "Una escalinata blanca con barandillas de serpientes doradas que sube hasta un templo blanco con tejado azul, entre farolas y árboles", "La escalinata de las serpientes", ancha=True)}
<p>Subo escalón a escalón, con calor y sin prisa. Arriba, el templo es todavía más blanco, lleno de columnas y adornos que parecen de azúcar. Me hago el último selfie del viaje con la camiseta de Nueva Zelanda. No es casualidad: ahí empezó todo.</p>
{foto("2019-06-13-krabi-selfie", "Selfie sonriendo con gafas de sol, mochila y camiseta de Nueva Zelanda delante de un templo blanco", "La camiseta de Nueva Zelanda", vertical=True)}

<h2>Última noche en Bangkok</h2>
<p>Por la tarde, vuelo de Krabi a Bangkok. Mi vuelo a casa sale de allí, así que paso la última noche del viaje en la misma ciudad donde empezó Tailandia. Cierro los ojos y repaso: Nueva Zelanda, Australia, Bali, Singapur, Vietnam, Tailandia. Más de año y medio.</p>
<p class="remate">Es la última noche que duermo lejos de casa. Y no sé si tengo más ganas de llegar o miedo a que se acabe.</p>
"""


def cuerpo_capitulo_122():
    return f"""
<p>Bangkok, Moscú, Madrid. Así de fácil se escribe. Así de largo se hace.</p>

{trayecto(["Bangkok", "Moscú", "Madrid", "Valencia"], 2, estoy=True)}

<h2>Una escala demasiado corta</h2>
<p>Vuelo con Aeroflot: primero de Bangkok a Moscú y, desde allí, a Madrid. La escala es corta, tan corta que llego al segundo avión casi sin respirar. Yo llego. Mi maleta, no.</p>
<p>Me entero en Madrid, delante de la cinta, viendo pasar maletas que no son la mía. No hubo tiempo de cambiarla de avión en Moscú. Después de más de año y medio dando la vuelta al mundo con ella, se queda en Rusia justo en el último tramo. No me lo podía haber escrito mejor.</p>

<h2>Barajas, viernes por la noche</h2>
<p>Pero da igual. Porque al cruzar la puerta de llegadas está mi familia esperándome. Un viernes por la noche, en Barajas, el mismo aeropuerto del que salí hace más de año y medio con una maleta envuelta en plástico y una carpeta llena de papeles. Abrazos largos, de los que no se olvidan. Sin maleta y con una sonrisa que no me cabía en la cara.</p>

<h2>Un fin de semana en casa</h2>
<p>El fin de semana es solo para ellos. Madrid en junio, con sol y calor. Una azotea con los tejados de la ciudad detrás, paseos por el parque, achuchar a los más pequeños de la familia. Después de tantos meses lejos, tenerlos delante otra vez es lo mejor del viaje entero.</p>
<p>Y sobre todo, mi padre. Cuando me fui, estaba pendiente de una llamada: la del trasplante de pulmón. Esa llamada llegó en enero de 2018, en vísperas de mi cumpleaños, conmigo en la otra punta del mundo. Salió bien, y se recuperó mucho más rápido de lo que nadie esperaba. Año y medio después, lo tengo delante, en una azotea de Madrid, sonriendo a la cámara. No hay paisaje en todo el viaje que se pueda comparar con eso.</p>
{foto("2019-06-15-madrid-azotea", "Selfie de cuatro personas, entre ellas mi padre, sonriendo en una azotea con los tejados de Madrid detrás", "Con mi padre, de vuelta en Madrid")}
{foto("2019-06-15-madrid-parque", "Con familia en un parque de Madrid, una mujer con un bebé en brazos y un chico con gafas, entre árboles", "En familia", vertical=True)}
<p>El domingo, vuelta a Barajas. Mi maleta ha llegado por fin de Moscú. La recojo como quien recoge a un viejo amigo que se ha retrasado.</p>

<h2>Un AVE a Valencia</h2>
<p>Y esa misma tarde, otra despedida. Cojo un AVE de Madrid a Valencia. Por la ventana pasan campos secos y amarillos que no se parecen en nada a los arrozales de Bali ni a las playas de Railay. En Valencia me espera Streamloots, una startup, un trabajo nuevo y una ciudad nueva.</p>
<p>Es curioso. Me fui buscando aventura en la otra punta del mundo, y la siguiente empieza a tres horas y media de casa.</p>
<p class="remate">Aquí termina mi Working Holiday. Gracias por haberla vivido conmigo, capítulo a capítulo. Ahora empieza otra historia.</p>
{posdata("Diciembre de 2026", "<p>Leyendo esto años después, me hace gracia lo tranquilo que subí a ese tren. Ni yo mismo sabía lo que estaba por llegar: los años en Valencia, la startup, todos los cambios que vinieron después… y hasta una pandemia que pararía el mundo entero. Pero esa ya es otra historia.</p>")}
"""


def cuerpo_mallorca_1():
    return f"""
<p>Hace siete meses bajaba de un AVE en Valencia con la mochila de la Working Holiday todavía a la espalda. Hoy tengo piso, rutina, oficina y un trabajo en una startup que me tiene la cabeza a mil. Y ayer cumplí 33. La vida, otra vez, con horarios.</p>
<p>Pero hay cosas que no cambian. Isa, mi amiga de Nueva Zelanda, la de <a href="/experiencias/por-la-izquierda-hasta-el-tongariro/">las carreteras por la izquierda</a> y la tienda de campaña comprada por el camino, vive ahora en Mallorca. Y me ha dicho que venga. No he necesitado que me lo dijera dos veces.</p>

{trayecto(["Valencia", "Palma"], 1, estoy=True)}

<h2>Como si no hubiera pasado el tiempo</h2>
<p>Hay amigos con los que el tiempo no cuenta. Dos años después de Auckland, nos sentamos a la mesa y es como si nos hubiéramos visto la semana pasada. Allí conozco también a Xisco, su pareja. Mallorquín, tranquilo y con un plan para esta tarde que todavía no me quiere contar.</p>
{pareja(("2020-01-24-mallorca-abrazo", "Abrazado a Isa, los dos riendo, en un salón", "Reencuentro", None), ("2020-01-24-mallorca-abrazo-2", "Isa abrazándome por el cuello, los dos con una sonrisa enorme", "Dos años después", None))}

<h2>Un castillo redondo</h2>
<p>Primera visita: el castillo de Bellver, en lo alto de un monte de pinos sobre Palma. Y la sorpresa es su forma. Es redondo. Una torre enorme separada del resto, unida al castillo solo por un arco de piedra, como si la hubieran dejado ahí de guardia.</p>
{foto("2020-01-24-mallorca-torre", "La torre del homenaje del castillo de Bellver, redonda y de piedra dorada, unida al castillo por un arco", "La torre que vigila", vertical=True)}
<p>Dentro, un patio circular con dos pisos de arcos, redondos abajo y góticos arriba, que parece un teatro romano en pequeño. Lo construyeron a principios del siglo XIV para los reyes de Mallorca, y es uno de los pocos castillos redondos de Europa. Más tarde se usó como prisión. En una de las paredes cuelga un cartel de Jovellanos, que pasó aquí unos años encerrado.</p>
{foto("2020-01-24-mallorca-patio", "El patio circular de Bellver, con arcos de medio punto abajo y arcos góticos con tréboles arriba", "El patio redondo", ancha=True)}
{pareja(("2020-01-24-mallorca-escalera", "Una escalera estrecha de piedra con barandillas que sube hacia una puerta en arco", "Subiendo a la terraza", None), ("2020-01-24-mallorca-escenario", "El patio de Bellver visto desde arriba, con un escenario montado entre los arcos", "Desde lo alto", None))}

<h2>Palma a mis pies</h2>
<p>Subimos por una escalera estrecha de piedra hasta la terraza. Y desde arriba, toda Palma: el puerto con los ferris y un crucero enorme amarrado, miles de mástiles en el muelle y, al fondo, la catedral asomando entre los tejados. El cielo está gris, de enero, pero la vista no necesita sol.</p>
{foto("2020-01-24-mallorca-bellver", "El patio circular del castillo de Bellver visto desde arriba, con la torre del homenaje y gente paseando por la terraza", "La terraza del castillo", vertical=True)}
{pareja(("2020-01-24-mallorca-puerto", "La bahía de Palma vista desde Bellver, con el puerto, ferris, un crucero y pinos en primer plano", "El puerto", None), ("2020-01-24-mallorca-palma", "Palma vista desde arriba, con el puerto deportivo lleno de veleros y la catedral al fondo", "La catedral entre los tejados", None))}

<h2>Dos vecinos curiosos</h2>
<p>Y entre plan y plan, por un camino entre olivos y muros de piedra seca, dos burros se acercan a la valla a ver quién pasa. Uno mete el hocico entre el alambre, el otro me mira de reojo. Mallorca también es esto: campo, piedra y calma.</p>
{foto("2020-01-24-mallorca-burros", "Dos burros marrones asomando el hocico por una valla de alambre sobre un muro de piedra, con olivos detrás", "Los vecinos", vertical=True)}
<p class="remate">Volver a ver a alguien de la otra punta del mundo, en una isla a un salto de casa. Y esta tarde, Xisco nos saca al mar.</p>
"""


def cuerpo_mallorca_2():
    return f"""
<p>El plan secreto de Xisco era este: tiene un velero. Y esta tarde, aunque el cielo sigue gris, salimos a navegar por la bahía de Palma.</p>

<h2>Entre mástiles</h2>
<p>El puerto deportivo es un bosque de mástiles. Cientos, uno al lado del otro, reflejándose en un agua tan quieta que parece un espejo. Subimos a bordo: cubierta de madera de teca, cabos enrollados, cojines azul marino y un ruido suave de drizas golpeando contra los palos.</p>
{foto("2020-01-25-mallorca-barco-jarcia", "De pie en la cubierta de un velero amarrado, visto entre cabos y la barandilla, con otros veleros detrás", "Subiendo a bordo")}
<p>Me voy directo a la proa, que es donde quería estar. Con la parka cerrada, porque enero en el mar es enero, y una sonrisa que no me quito en toda la tarde.</p>
{pareja(("2020-01-25-mallorca-barco-proa", "Sonriendo en la proa del velero amarrado, con parka y zapatillas rojas, entre mástiles", "En la proa", None), ("2020-01-25-mallorca-barco-mirando", "En la proa, con la mano en el estay, mirando hacia el puerto", "Listo para salir", None))}

<h2>Mar adentro</h2>
<p>Soltamos amarras y salimos despacio. El agua pasa de verde a gris, la ciudad se va haciendo pequeña y de repente estamos en mitad de la bahía, con el ruido del motor y nada más. Me agarro a un cabo, me apoyo en la barandilla y me dejo llevar.</p>
{pareja(("2020-01-25-mallorca-barco-navegando", "De pie en la cubierta navegando, agarrado a la barandilla, mirando el mar con el puerto al fondo", "Navegando", None), ("2020-01-25-mallorca-barco-cabo", "En la borda, sujetando un cabo con un brazo estirado, con el agua pasando al lado y edificios de Palma detrás", "Con el viento de cara", None))}
<p>Bordeamos la costa. Acantilados bajos de piedra clara, pinos agarrados a la roca y, encima, casas amarillas que miran al mar desde lo alto.</p>
{foto("2020-01-25-mallorca-acantilado", "Casas de color amarillo entre pinos y palmeras, en lo alto de un acantilado de piedra clara sobre el mar", "Casas sobre el acantilado", ancha=True)}

<h2>La catedral desde el mar</h2>
<p>Y lo mejor, para el final. Damos la vuelta y, desde el agua, aparece Palma entera, con la catedral por encima de todo. Desde aquí se entiende por qué la construyeron junto al mar: es lo primero que ves al llegar. Parece flotar sobre la ciudad.</p>
{foto("2020-01-25-mallorca-catedral", "La cubierta de un velero con la bahía en calma y, al fondo, la catedral de Palma sobre la ciudad", "La Seu, desde el agua", ancha=True)}

<h2>Entre toneles</h2>
<p>De vuelta en tierra, para cenar, Isa nos lleva a un sitio que no se parece a ningún otro: un local antiguo con toneles de madera gigantes en las paredes, más altos que una persona, numerados y con las tablas agrietadas por los años. Encima de la mesa, caracoles, un plato de carne con patatas y pimiento, alioli y unas cañas. Y nosotros, poniéndonos al día de dos años en una noche.</p>
{foto("2020-01-24-mallorca-celler", "Selfie sonriendo con Isa en una mesa con caracoles, un plato de carne con patatas y cañas, delante de un tonel de madera gigante", "Cena entre toneles", ancha=True)}

<p class="remate">Un día con amigos, un castillo, un barco y una cena entre toneles. A veces el mejor viaje no está en la otra punta del mundo. Está a un salto de casa.</p>
{posdata("Diciembre de 2026", "<p>Leyéndolo ahora, esta escapada tiene otro sabor. Fue la última escapada tranquila de una vida que estaba a punto de dar un giro. En marzo llegó la pandemia y nos encerró a todos en casa. Ese mismo año me quedé sin trabajo en Streamloots y empecé un máster en marketing digital en la UCJC. 2020 fue un año duro. Pero eso, mejor contarlo poco a poco.</p>")}
"""


CUERPOS_VIAJES.update({"mallorca-un-reencuentro-de-nueva-zelanda": cuerpo_mallorca_1,
                       "mallorca-la-bahia-de-palma-en-velero": cuerpo_mallorca_2})


def cuerpo_costa_2020():
    return f"""
<p>Hace unos meses no podíamos salir de casa. Hoy, con la mascarilla en el bolsillo y el depósito lleno, cojo el coche en Valencia y bajo hacia el sur por la costa. No es Nueva Zelanda ni Bali. Pero después de esta primavera, un día de playa sabe a viaje largo.</p>

{trayecto(["Valencia", "Gandía", "Altea", "Calpe", "Valencia"], 1, estoy=True)}

<h2>Gandía, con Jon y María</h2>
<p>Primera parada: Gandía, donde Jon y María están pasando unos días de vacaciones. Nos vemos en la piscina de su hotel, con un DJ pinchando bajo una sombrilla y un mural enorme de mosaico en la pared. Los pies en el agua, el sol pegando fuerte y la sensación rara y bonita de volver a algo que se parece a la normalidad.</p>
{foto("2020-07-23-costa-piscina", "Sentado de espaldas en el borde de una piscina azul, con un DJ y un escenario detrás y un mural de mosaico en la pared", "Los pies en el agua")}
<p>Y luego, lo que manda en esta tierra: arroz. Una cazuela de hierro que acabamos rebañando, bogavante y vino blanco frío. Comemos sin prisa, con la sobremesa larga de los que llevan meses sin verse.</p>
{foto("2020-07-23-costa-comida", "Selfie sonriendo con Jon y María en una mesa con una cazuela de arroz casi vacía, bogavante y copas de vino, junto a una ventana", "Arroz con amigos", ancha=True)}

<h2>Altea, blanca y azul</h2>
<p>Por la tarde seguimos hacia el sur, hasta Altea. Desde la carretera ya se ve lo más bonito del pueblo: la iglesia en lo alto, con sus cúpulas de tejas azules y blancas brillando por encima de las casas encaladas.</p>
<p>Abajo, el paseo marítimo. Una pasarela de madera, palmeras, una playa de cantos blancos y un agua turquesa con más olas de lo que esperaba. Me siento en la barandilla, con la mascarilla puesta, porque en este verano la mascarilla también sale en las fotos.</p>
{pareja(("2020-07-23-costa-paseo-mascarilla", "Sentado en la barandilla del paseo de Altea con mascarilla negra, con el mar turquesa y una montaña al fondo", "El verano de las mascarillas", None), ("2020-07-23-costa-paseo-mascarilla-2", "Primer plano con mascarilla negra sentado frente a la playa de cantos y el mar", "Con el mar detrás", None))}
<p>Me la quito un momento para la foto de verdad. El viento me despeina, el mar hace ruido sobre las piedras y, al fondo, una montaña cae directa al agua.</p>
{foto("2020-07-23-costa-paseo", "Sentado en la barandilla del paseo marítimo de Altea, con la playa de cantos, el mar turquesa, palmeras y una montaña al fondo", "El paseo de Altea", ancha=True)}
<p>Y mirando hacia el otro lado, en el horizonte, la silueta inconfundible del Peñón de Ifach, el gigante de roca de Calpe. Nuestra siguiente parada.</p>
{foto("2020-07-23-costa-paseo-ifach", "Sonriendo con gorra hacia atrás, sentado en la barandilla del paseo, con el Peñón de Ifach en el horizonte", "El Peñón, al fondo", vertical=True)}

<h2>La bahía desde arriba</h2>
<p>Para terminar el día, Calpe. Y en lugar de bajar a la playa, subimos. Calles empinadas entre pinos, tejados de teja vieja y, de repente, la costa entera a nuestros pies: urbanizaciones blancas entre el verde, la playa dibujando una curva y la montaña cerrando la bahía. Arriba, palmeras y un mar que, a esta hora, se vuelve azul oscuro.</p>
{foto("2020-07-23-costa-mirador-palmera", "Una palmera en primer plano sobre una ladera con pinos y casas, y el mar azul hasta el horizonte", "Azul hasta el horizonte", vertical=True)}
{pareja(("2020-07-23-costa-mirador-espaldas", "De espaldas con mascarilla, mirando la bahía con la ciudad, los pinos y una montaña sobre el mar", "Mirando la bahía", None), ("2020-07-23-costa-mirador-sentado", "Sentado en un muro junto a un tejado, mirando la costa y el mar desde lo alto", "Sin prisa por bajar", None))}
<p>Me siento en un muro y me quedo ahí hasta que la luz empieza a bajar. Luego, coche y vuelta a Valencia, ya de noche.</p>
<p class="remate">Este año me ha enseñado que un viaje no se mide en kilómetros. A veces basta con un día, unos amigos y el mar al lado.</p>
"""


CUERPOS_VIAJES["gandia-altea-y-calpe-un-dia-de-verano"] = cuerpo_costa_2020


def cuerpo_garganta_2021():
    return f"""
<p>Si alguien me hubiera dicho hace dos años, saliendo de Railay con la piel morena y un trabajo esperándome en Valencia, cómo iba a ser este año, no me lo habría creído.</p>
<p>2020 se lo llevó casi todo por delante. La pandemia, el encierro, el trabajo que se acabó. Y después, este último año: proyectos propios que arrancaban con ilusión y se quedaban por el camino, currículums enviados a ofertas que nunca contestaban, días que se parecían demasiado unos a otros. No lo cuento para dar pena. Lo cuento porque es verdad, y porque este diario siempre ha sido así.</p>
<p>Lo mejor que me dejó ese año fue el máster en marketing digital. Y, sobre todo, la gente que conocí allí. Así que cuando Irene, Cintia, Juan y Alberto propusieron alquilar una casa rural en la sierra, dije que sí sin pensarlo.</p>

{trayecto(["Madrid", "Garganta de los Montes"], 1, estoy=True)}

<h2>Una casa en la sierra</h2>
<p>Garganta de los Montes es un pueblo pequeño de la sierra norte de Madrid, en el valle del Lozoya. Casas de piedra oscura con tejados de teja, muros de piedra seca entre prados verdes y montes alrededor. Abril todavía tiene los árboles a medio vestir y el cielo cambia de gris a azul cada media hora.</p>
{foto("2021-04-24-garganta-camino", "Un camino de tierra junto a un muro de piedra seca y un prado verde, con un árbol sin hojas y el pueblo de casas de piedra y tejados rojos al fondo", "Llegando al pueblo", vertical=True)}
<p>Nuestra casa, a las afueras: blanca, de una planta, con tejado de teja, dos chimeneas, un porche con un banco de madera y un trozo de campo delante. Nada lujoso. Justo lo que hacía falta.</p>
{foto("2021-04-24-garganta-casa", "Una casa rural blanca de una planta con tejado de teja, dos chimeneas, un porche con un banco de madera y césped delante", "Nuestra casa", ancha=True)}

<h2>Terraza en la plaza</h2>
<p>Lo mejor de esos días no fue ningún monumento. Fue sentarnos en la terraza de la plaza, al lado de la iglesia, con el sol de primavera calentando por fin. Mascarilla puesta para llegar y quitada para la caña, que así era la vida en 2021.</p>
{pareja(("2021-04-24-garganta-mascarilla", "Sentado en una terraza con mascarilla blanca y chaqueta gris, delante de una iglesia de piedra con soportales", "Así era 2021", None), ("2021-04-24-garganta-terraza-yo", "Sonriendo con gafas de sol en la terraza, con los arcos de piedra de la iglesia detrás", "Sin mascarilla, por fin", None))}
<p>Horas de charla sin mirar el reloj. De marketing, claro, que para eso nos conocimos. Pero también de lo que no estaba saliendo, de lo que queríamos hacer, de lo que daba miedo. Con gente que estaba en el mismo punto que yo, todo pesaba un poco menos.</p>
{foto("2021-04-24-garganta-terraza-amigos", "Dos amigos sentados en la terraza de un restaurante de piedra en la plaza del pueblo, uno riendo y otro pensativo con gafas redondas", "Charlas sin reloj", ancha=True)}
{pareja(("2021-04-24-garganta-terraza-amiga", "Una amiga con gafas de sol sonriendo en una terraza con sillas rojas y un muro de piedra detrás", "Sol de abril", None), ("2021-04-24-garganta-abrazo", "Dos amigas abrazadas con los ojos cerrados y una sonrisa, en la terraza", "Abrazos que hacían falta", None))}

<h2>Piedra y campanas</h2>
<p>Paseamos por el pueblo y por los caminos de alrededor. A las afueras, una ermita pequeña de piedra con una campana en lo alto y un porche con bancos de granito, rodeada de campo. Silencio absoluto.</p>
{foto("2021-04-24-garganta-ermita", "Una ermita de piedra con espadaña y campana, cruz en lo alto, tejado de teja y un porche con columnas y bancos de granito", "La ermita", vertical=True)}
<p>Y antes de irnos, la foto de grupo delante de la iglesia, con su torre de piedra y su reloj. Los cinco abrazados, sonriendo de verdad. Es de esas fotos que miras años después y te recuerdan quién estuvo cuando las cosas no iban bien.</p>
{foto("2021-04-24-garganta-grupo-iglesia", "Los cinco abrazados y sonriendo delante de la torre de piedra con reloj de la iglesia, en la escalinata", "Los cinco", ancha=True)}
<p class="remate">No fue el viaje más lejano ni el más espectacular. Pero en mitad del año más difícil, unos días con amigos en una casa en la sierra fue exactamente lo que necesitaba para acordarme de que las cosas, tarde o temprano, vuelven a salir.</p>
"""


CUERPOS_VIAJES["garganta-de-los-montes-una-casa-rural-entre-amigos"] = cuerpo_garganta_2021


def cuerpo_xativa_2021():
    return f"""
<p>Hace ocho meses, en una casa rural de la sierra de Madrid, escribía que las cosas, tarde o temprano, vuelven a salir. Pues empiezan a salir.</p>
<p>En enero conocí en Demium a un grupo de gente que, como yo, andaba dándole vueltas a montar algo propio. Los proyectos de aquella época no llegaron lejos, pero la gente se quedó. Y ahora tengo trabajo: soy el CMO de Arcadina, una empresa que está en Lanzadera, la aceleradora de Valencia. Después de tanto tiempo llamando a puertas, por fin una se ha abierto de par en par.</p>
<p>Así que este domingo de diciembre, con el cielo azul y la pandemia dándonos un poco más de margen, cogemos el coche y nos vamos a Xàtiva. Somos cuatro: Alberto, que viene de aquella época de Demium; Blanca, su mujer, a la que conocimos gracias a él; Amaia, del mismo mundo emprendedor, y yo.</p>

{trayecto(["Valencia", "Xàtiva"], 1, estoy=True)}

<h2>Un castillo que ocupa toda una sierra</h2>
<p>El castillo de Xàtiva no es un castillo. Son dos, el Menor y el Mayor, unidos por murallas que trepan por el lomo de la montaña como una serpiente de piedra. Desde abajo ya impresiona: torres almenadas, un pino solitario agarrado a la roca y una bandera ondeando en lo más alto.</p>
{foto("2021-12-05-xativa-castillo", "El castillo de Xàtiva sobre una colina rocosa, con sus murallas almenadas, un pino y una bandera, bajo un cielo azul", "La primera vista", ancha=True)}
<p>Subimos con la mascarilla puesta, entre ruinas y caminos empedrados, parando cada pocos metros. No por el cansancio, sino porque cada recodo pide una foto.</p>
{pareja(("2021-12-05-xativa-subiendo", "Caminando con mascarilla junto a Alberto y Blanca por un camino de piedra del castillo", "Subiendo", None), ("2021-12-05-xativa-escalones", "Alberto y Blanca sentados en unos escalones de ladrillo al sol, con mascarilla", "Un descanso al sol", None))}

<h2>Fotos con castillo de fondo</h2>
<p>En una de las terrazas, con el castillo Mayor detrás, nos turnamos la cámara. Una foto para cada uno, como si fuéramos turistas en nuestra propia tierra. Que lo somos.</p>
{pareja(("2021-12-05-xativa-yo", "Sonriendo con forro polar gris delante del castillo de Xàtiva", "Con el castillo detrás", None), ("2021-12-05-xativa-yo-perfil", "De perfil, sonriendo, con las murallas del castillo y los montes de fondo", "Otra más", None))}
{pareja(("2021-12-05-xativa-alberto-blanca", "Alberto y Blanca sonriendo con el castillo y las montañas detrás", "Alberto y Blanca", None), ("2021-12-05-xativa-amaia", "Amaia con chaqueta naranja sonriendo delante del castillo y los tejados", "Amaia", None))}

<h2>Un canal entre palmeras</h2>
<p>Dentro del recinto aparece un rincón que no esperaba: un jardín con palmeras y un canal de agua estrecho y largo que corre entre dos bordillos de ladrillo. Lo justo para que Amaia y yo hagamos el tonto: cada uno en un borde, cogidos de la mano por encima del agua, intentando no caernos.</p>
{pareja(("2021-12-05-xativa-canal", "Amaia y yo cogidos de la mano, cada uno en un borde de un canal de agua entre palmeras", "Cada uno en su orilla", None), ("2021-12-05-xativa-canal-baile", "Amaia levantando una pierna y yo inclinado hacia ella, cogidos de la mano sobre el canal", "Casi al agua", None))}
{foto("2021-12-05-xativa-canal-sentado", "Sentado sonriendo en el borde de ladrillo del canal de agua, con la mascarilla colgando del brazo", "Un rato al sol")}

<h2>Piedras con siglos</h2>
<p>Más arriba, el castillo se vuelve ruina. Arcos de piedra a medio caer, muros con hierba creciendo en las juntas y una muralla altísima que se ha comido el tiempo. Aquí no hay jardín ni barandilla: solo piedra, sol y silencio.</p>
{foto("2021-12-05-xativa-ruinas", "Arcos de piedra en ruinas entre la hierba, al pie de una muralla alta de piedra dorada", "Arcos que resisten", vertical=True)}

<h2>Todo a los pies</h2>
<p>Y desde lo alto, la recompensa. A un lado, los montes cubiertos de pinos y un valle lleno de casas entre el verde. Al otro, Xàtiva entera, con la torre y la cúpula de su gran iglesia destacando entre los tejados.</p>
{pareja(("2021-12-05-xativa-valle", "Un valle verde con casas entre pinos y montañas al fondo, visto desde el castillo", "Hacia la sierra", None), ("2021-12-05-xativa-ciudad", "La ciudad de Xàtiva vista desde arriba, con una gran iglesia de torre y cúpula entre los tejados", "Xàtiva a los pies", None))}
<p>Y mirando hacia atrás, la imagen que explica este sitio: la muralla bajando por la cresta de la montaña, los patios, las escalinatas y los dos castillos unidos sobre la llanura. Parece una pequeña muralla china en plena Comunidad Valenciana.</p>
{foto("2021-12-05-xativa-muralla", "La muralla del castillo de Xàtiva recorriendo la cresta de la montaña, con escalinatas, torres y el castillo Mayor al fondo", "La muralla sobre la sierra", vertical=True)}
{foto("2021-12-05-xativa-selfie", "Selfie de los cuatro sonriendo en lo alto del castillo, con la llanura y los montes detrás", "Los cuatro, arriba del todo", ancha=True)}

<h2>Sentado en un cañón</h2>
<p>Antes de bajar, un último capricho: un cañón viejo de hierro apuntando al valle. Me subo encima, miro hacia el castillo y me doy cuenta de que estoy sonriendo sin motivo. O con todos los motivos.</p>
{pareja(("2021-12-05-xativa-canon-espaldas", "Sentado en un cañón de hierro, mirando hacia el castillo sobre la colina", "Mirando atrás", None), ("2021-12-05-xativa-canon", "Sonriendo sentado sobre un cañón de hierro, con el castillo y los montes detrás", "Por fin, sonriendo", None))}
<p class="remate">Hace un año no sabía hacia dónde iba. Hoy tengo trabajo, amigos que entienden lo que es empezar de cero y un domingo de sol en lo alto de un castillo. Por fin, estoy levantando cabeza.</p>
"""


CUERPOS_VIAJES["xativa-un-castillo-para-levantar-cabeza"] = cuerpo_xativa_2021


def cuerpo_javea_2022():
    return f"""
<p>Hay viajes que se cuentan por kilómetros. Este se cuenta por personas. Mis padres, mi abuela, mi hermano y yo, juntos una semana entera en Jávea, la última de septiembre. Cuando el verano ya se ha ido de las playas pero no del todo del cielo.</p>
<p>Alquilamos dos apartamentos: en uno, mis padres con mi abuela; en el otro, mi hermano y yo. Cerca, pero cada uno con su espacio. La fórmula perfecta para que una semana en familia salga bien.</p>

{trayecto(["Valencia", "Jávea"], 1, estoy=True)}

<h2>Atardecer en la azotea</h2>
<p>Lo mejor del apartamento era la azotea. Tejados de teja vieja, casas blancas y, al fondo, el mar y los montes que cierran la bahía. A última hora de la tarde la luz se vuelve dorada y todo, hasta las paredes desconchadas, parece bonito.</p>
{foto("2022-09-24-javea-azotea", "De pie con gafas de sol en una azotea blanca al atardecer, con los tejados de Jávea y el mar detrás", "La azotea", vertical=True)}
<p>Allí arriba nos hicimos el selfie de la semana: mi hermano, mi madre y yo, con la torre de piedra del pueblo detrás y el sol de cara. Los tres con cara de no saber muy bien hacia dónde mirar. Pero juntos.</p>
{foto("2022-09-24-javea-familia", "Selfie con mi hermano y mi madre en una azotea al atardecer, con una torre de piedra almenada detrás", "Mi hermano, mi madre y yo", ancha=True)}

<h2>Cenas frente al puerto</h2>
<p>Las noches eran para cenar mirando al mar. Una terraza de madera junto al puerto, el faro verde al final del espigón, un velero fondeado y el cielo cambiando de color cada minuto. Mi madre, tranquila, con la mirada perdida en el agua. Pocas veces la he visto tan en paz.</p>
{foto("2022-09-24-javea-madre", "Mi madre sentada en una terraza de madera junto al mar al atardecer, con el puerto, un faro verde y un velero detrás", "Mi madre, frente al puerto", ancha=True)}

<h2>La playa en septiembre</h2>
<p>Y entre cena y cena, paseos por la playa. Cantos redondos, el agua quieta, el paseo de palmeras casi vacío y los montes al fondo. En septiembre Jávea es otra: sin prisas, sin gente, solo el ruido del mar.</p>
{foto("2022-09-24-javea-playa", "Panorámica de la playa de Jávea al atardecer, con cantos, el paseo de palmeras, un velero y los montes al fondo", "La bahía al caer la tarde", ancha=True)}
<p class="remate">Viví año y medio en la otra punta del mundo echando de menos a esta gente. Una semana con ellos, sin prisa, vale más que cualquier billete de avión.</p>
"""


CUERPOS_VIAJES["javea-una-semana-en-familia"] = cuerpo_javea_2022


def cuerpo_peniscola_2022():
    return f"""
<p>Puente de diciembre. Amaia, la de las fotos sobre el canal de agua en el castillo de Xàtiva, propone un plan sencillo: coger el coche, subir por la costa y pasar el día en Peníscola. A la vuelta, cada uno a su casa. Sin maletas, sin reservas, sin complicaciones.</p>

{trayecto(["Valencia", "Peníscola"], 1, estoy=True)}

<h2>Un pueblo blanco sobre una roca</h2>
<p>Peníscola es un pueblo entero subido a una roca que se mete en el mar, rodeado de murallas. Calles estrechas que suben y bajan, casas blancas con puertas azules y balcones de hierro llenos de macetas. En verano debe ser imposible caminar por aquí. En diciembre, y con este cielo gris, es casi nuestro.</p>
{foto("2022-12-06-peniscola-calle", "Paseando por una calle estrecha y empinada de casas blancas con balcones de hierro y macetas, con un abrigo marrón", "Calles blancas", vertical=True)}

<h2>La muralla sobre el mar</h2>
<p>Lo que más impresiona es el borde. Las murallas de piedra caen directamente sobre el acantilado, y encima, las casas blancas, las terrazas con sombrillas y un pino solitario asomado al vacío. Abajo, el mar en calma, del mismo color que el cielo.</p>
{foto("2022-12-06-peniscola-muralla", "La muralla de piedra de Peníscola sobre un acantilado, con casas blancas, terrazas y un pino asomado al mar en calma", "Al borde del acantilado", vertical=True)}

<h2>El puerto desde arriba</h2>
<p>Desde lo alto se ve todo: los tejados rojos apiñados, la torre del campanario, el puerto con sus barcas y el espigón que se mete en el agua dibujando un zigzag. Al otro lado de la bahía, los edificios de la costa desaparecen poco a poco en la niebla. No se distingue dónde acaba el mar y dónde empieza el cielo.</p>
{foto("2022-12-06-peniscola-tejados", "Los tejados rojos y las casas blancas de Peníscola desde arriba, con el puerto, el espigón y la bahía bajo la niebla", "Tejados rojos y niebla", vertical=True)}
{foto("2022-12-06-peniscola-espigon", "El espigón del puerto de Peníscola desde arriba, con escalones, un tejado rojo alargado, barcas amarradas y la costa al fondo entre la niebla", "El espigón", vertical=True)}

<h2>Un paseo por la playa</h2>
<p>Para terminar, bajamos a la playa. Arena, olas pequeñas y una luz blanca y rara, como si el sol intentara atravesar la niebla sin conseguirlo. Camino por la orilla con las manos en los bolsillos, sin pensar en nada. Amaia dispara la cámara.</p>
{foto("2022-12-06-peniscola-playa", "Caminando por la orilla de la playa con las manos en los bolsillos, mirando al suelo, con el mar y la niebla detrás", "Entre la niebla", vertical=True)}
<p class="remate">No hizo sol en todo el día. Y no importó nada. Algunos sitios no necesitan cielo azul para ser bonitos. Solo buena compañía y ganas de caminar.</p>
"""


CUERPOS_VIAJES["peniscola-un-dia-entre-la-niebla"] = cuerpo_peniscola_2022


def cuerpo_mascarat_2023():
    return f"""
<p>Abril de 2023. Este curso he empezado el doctorado en la UCJC, y entre los artículos, las lecturas y mi trabajo en Arcadina, los días se me llenan solos. El trabajo va bien, pero hace semanas que noto algo: ganas de cambio. Todavía no sé hacia dónde. Solo sé que lo necesito.</p>
<p>Así que cuando Alberto y Blanca, los mismos del <a href="/experiencias/xativa-un-castillo-para-levantar-cabeza/">castillo de Xàtiva</a>, proponen bajar a Altea a pasar el domingo, digo que sí antes de que terminen la frase.</p>

{trayecto(["Valencia", "Altea"], 1, estoy=True)}

<h2>Por el fondo del barranco</h2>
<p>El plan no es la playa, sino lo que hay escondido a un paso de ella: un barranco seco que se abre entre la sierra y el mar. Bajamos al cauce, entre piedras blancas y adelfas, y de repente las paredes empiezan a cerrarse. Primero a lo lejos. Luego a los lados. Luego tan cerca que podría tocarlas las dos a la vez.</p>
{foto("2023-04-02-mascarat-caminando", "Caminando con sudadera blanca por el fondo de un barranco estrecho, entre altas paredes de roca iluminadas por el sol", "Entre paredes de roca", vertical=True)}
<p>Ahí abajo el sol entra a trozos, rebota en la roca y la vuelve dorada. Hay un bloque de piedra enorme atascado entre las dos paredes, colgado sobre nuestras cabezas, y más arriba, muy arriba, una pasarela metálica cruzando la grieta. Miras hacia arriba y te sientes pequeño. Muy pequeño.</p>
{foto("2023-04-02-mascarat-grieta", "Vista hacia arriba desde el fondo de una grieta estrecha, con una roca encajada entre las paredes y una pasarela metálica cruzando el cielo", "Una roca suspendida", vertical=True)}

<h2>Tres puentes, uno encima de otro</h2>
<p>Y entonces llega la imagen del día. El barranco se abre un poco y, al levantar la vista, aparecen tres puentes cruzándolo a la vez, uno detrás de otro. El primero, de piedra, con un arco enorme. A través de él, uno blanco de hormigón con arcos pequeños. Y al fondo, uno de hierro. Tres épocas distintas, tres formas de cruzar el mismo vacío, todas encajadas en un trozo de cielo azul.</p>
{foto("2023-04-02-mascarat-puentes", "Tres puentes superpuestos cruzando un barranco de roca anaranjada bajo un cielo azul intenso", "Tres puentes", vertical=True)}

<h2>Pequeñas cosas del camino</h2>
<p>A la vuelta, sin prisa, me fijo en lo pequeño. Una torre de piedras que alguien ha apilado en equilibrio sobre una roca y que yo completo con una más. Y un árbol cargado de flores amarillas, como pompones, colgando sobre el sendero.</p>
{pareja(("2023-04-02-mascarat-piedras", "Una torre de seis piedras apiladas en equilibrio sobre una roca, con las paredes del barranco y el cielo azul detrás", "En equilibrio", None), ("2023-04-02-mascarat-mimosa", "Ramas de un árbol con hojas largas y flores amarillas en forma de pompón sobre un sendero", "Flores amarillas", None))}
<p class="remate">Esa torre de piedras me acompañó todo el camino de vuelta. Cada piedra encima de la anterior, sin caerse. Algo así estaba intentando hacer yo: colocar bien la siguiente pieza.</p>
"""


CUERPOS_VIAJES["altea-un-barranco-bajo-tres-puentes"] = cuerpo_mascarat_2023


def cuerpo_loalto_2023():
    return f"""
<p>Hay cumpleaños que se celebran con tarta y otros que se celebran con vino. El de Iñigo es de los segundos. Así que este 12 de junio salimos de Valencia hacia el interior: Iñigo, Pablo, Alberto, Blanca, Lucho y yo. Destino, una bodega en Venta del Moro, ya en tierras de Utiel-Requena.</p>

{trayecto(["Valencia", "Venta del Moro"], 1, estoy=True)}

<h2>Una finca en lo alto</h2>
<p>La bodega se llama LoAlto, y el nombre no es casualidad: la finca, Casa Lo Alto, está sobre una colina a unos 750 metros de altitud. Alrededor, unas 150 hectáreas donde se mezclan viñedos, almendros y pinar mediterráneo. Llegamos con el sol de junio pegando fuerte y el campo en su mejor momento: las cepas recién vestidas de verde sobre una tierra roja que casi brilla.</p>
{foto("2023-06-12-loalto-pinos", "Un viñedo de hileras verdes sobre tierra rojiza visto entre pinos altos, con una pequeña caseta blanca almenada", "Viñas entre pinos", ancha=True)}
<p>Bajamos andando hacia las viñas por un camino de tierra. A un lado, una caseta blanca con almenas, como un castillo en miniatura, con un mapa de la finca pintado en la pared: cada parcela de un color, cada color una variedad.</p>
{pareja(("2023-06-12-loalto-caminando", "El grupo bajando por un camino de tierra hacia el viñedo, junto a una caseta blanca almenada", "Camino de las viñas", None), ("2023-06-12-loalto-caseta", "Una caseta blanca con almenas y un mapa de colores de la finca Casa Lo Alto en la pared", "El mapa de la finca", None))}

<h2>Cepas con historia</h2>
<p>Nos para la guía al borde del viñedo y empieza a contar. Que aquí se trabaja en ecológico, que se interviene lo mínimo, que cada parcela da un vino distinto. Nosotros escuchamos con los brazos cruzados y el sol en la nuca, mirando unas cepas viejas, bajas y retorcidas, que parecen esculturas.</p>
{pareja(("2023-06-12-loalto-guia", "La guía explicando al grupo junto a un talud con pinos", "Atentos a la guía", None), ("2023-06-12-loalto-mirando", "El grupo de espaldas mirando el viñedo de cepas verdes sobre tierra roja", "Mirando las viñas", None))}
{foto("2023-06-12-loalto-cepa", "Una cepa vieja de tronco retorcido con hojas verdes y racimos pequeños, sobre tierra roja", "Una cepa vieja", vertical=True)}
<p>Y antes de seguir, la foto de grupo. Los seis en fila, con el viñedo detrás bajando hasta el pinar. Gafas de sol, camisas blancas y cara de domingo, aunque fuera lunes.</p>
{foto("2023-06-12-loalto-grupo", "Los seis amigos de pie y abrazados delante de un viñedo de cepas viejas sobre tierra roja, con pinos al fondo", "Los seis", ancha=True)}

<h2>Dentro de la bodega</h2>
<p>De la luz del campo pasamos a la penumbra de la nave. Fuera, barricas viejas tumbadas en fila y medias barricas convertidas en maceteros con rosas. Dentro, una fila de depósitos de acero numerados, relucientes, y al fondo las barricas apiladas.</p>
{pareja(("2023-06-12-loalto-barricas", "Barricas de madera tumbadas sobre grava, con maceteros hechos de media barrica con rosas, delante de una nave", "Barricas al sol", None), ("2023-06-12-loalto-depositos", "Una fila de depósitos de acero inoxidable numerados dentro de una nave, con una escalera apoyada y barricas al fondo", "Los depósitos", None))}
<p>Lo que más me llama la atención son unos depósitos distintos: cuadrados, de hormigón, uno gris y otro negro, junto a uno de acero y una gran tina de madera. Cada material, nos explican, le da algo diferente al vino.</p>
{foto("2023-06-12-loalto-hormigon", "Un depósito de acero, dos depósitos cuadrados de hormigón gris y negro y una tina de madera dentro de la bodega", "Acero, hormigón y madera", ancha=True)}

<h2>La cata</h2>
<p>Y para terminar, lo mejor. Una sala con ventanales enormes que miran a los viñedos y a las sierras del fondo, una mesa larga de madera ya preparada con copas, patatas, frutos secos y unas tostas. Nos sentamos, se abren las botellas y empieza la cata.</p>
{foto("2023-06-12-loalto-mesa", "Una mesa larga de madera preparada para la cata, con copas, cuencos y tostas, junto a ventanales con vistas al campo", "La mesa preparada", vertical=True)}
<p>Blancos, tintos, risas y brindis por Iñigo. La última vez que me senté así en una bodega fue en <a href="/experiencias/blenheim-entre-vinedos/">Marlborough, en Nueva Zelanda</a>, con una copa en la mano y la otra punta del mundo alrededor. Esta vez estaba a una hora de casa. Y supo igual de bien.</p>
{foto("2023-06-12-loalto-cata", "Los seis amigos sonriendo alrededor de la mesa de cata con copas de vino y tres botellas, delante de un ventanal con vistas", "Brindis por Iñigo", ancha=True)}
<p class="remate">Un cumpleaños, seis amigos y una finca en lo alto. Hay celebraciones que no necesitan nada más.</p>
"""


CUERPOS_VIAJES["loalto-un-cumpleanos-entre-vinedos"] = cuerpo_loalto_2023


def cuerpo_javea_2023():
    return f"""
<p>Un mes después de brindar por Iñigo <a href="/experiencias/loalto-un-cumpleanos-entre-vinedos/">entre viñedos</a>, toca otro cumpleaños: el de Alberto. Y si aquel fue de tierra roja y vino, este es de mar. Volvemos a Jávea, donde estuve con mi familia el septiembre pasado, pero esta vez para verla desde el agua.</p>
<p>Somos cinco: Alberto, Blanca, Pablo, Romana y yo. Un barco, una nevera, gafas de bucear y todo el día por delante.</p>

{trayecto(["Valencia", "Jávea"], 1, estoy=True)}

<h2>Fondeados en una cala</h2>
<p>Salimos del puerto y bordeamos la costa hasta encontrar una cala. Acantilados de roca clara cubiertos de pinos, alguna casa blanca asomada arriba del todo, una cueva abierta en la pared y un agua de un azul turquesa que parece de otro mar. No somos los únicos: hay lanchas fondeadas por todas partes, alguien remando en una tabla de pádel. Es julio y medio Mediterráneo ha tenido la misma idea.</p>
<p>Echamos el ancla y al agua. Gafas, tubo, aletas y a mirar peces entre las rocas. Volvemos a subir al barco mojados, salados y sonriendo, que es exactamente como tiene que acabar un baño así.</p>
{foto("2023-07-15-javea-barco", "Los cinco amigos en bañador en la proa del barco, con un acantilado cubierto de pinos y el mar turquesa detrás", "En la proa, después del baño", ancha=True)}
{foto("2023-07-15-javea-barco-2", "Los cinco amigos mojados y sonriendo en la cubierta, con aletas y gafas de bucear, en una cala con barcos fondeados y acantilados", "Aletas, gafas y sal", ancha=True)}
<p class="remate">Feliz cumpleaños, Alberto. No se me ocurre mejor forma de celebrarlo que con los amigos, el mar y un día entero sin prisa.</p>
"""


CUERPOS_VIAJES["javea-un-cumpleanos-en-el-mar"] = cuerpo_javea_2023


def cuerpo_moraig_2023():
    return f"""
<p>Si el verano pasado fue de familia y el mes pasado de barco, agosto es de calas. Alberto, Romana y yo bajamos otra vez hacia la costa de Alicante, esta vez a una que llevaba tiempo queriendo conocer: Cala Moraig, en Benitatxell, a un paso de Jávea.</p>

{trayecto(["Valencia", "Cala Moraig"], 1, estoy=True)}

<h2>Desde arriba</h2>
<p>La primera vista es desde la carretera que baja serpenteando entre pinos. Y te paras, claro. Abajo, una lengua de cantos blancos llena de sombrillas de colores; al lado, una pared de roca dorada que cae a pico; y al fondo, un peñasco enorme que se mete en el mar como la proa de un barco. El agua, en la orilla, es de un turquesa casi irreal, y unos metros más allá se vuelve azul marino.</p>
{foto("2023-08-01-moraig-vista", "Cala Moraig desde arriba: una playa de cantos con sombrillas al pie de acantilados y un gran peñasco sobre el mar azul", "Cala Moraig, desde el camino", vertical=True)}

<h2>Entre rocas y agua</h2>
<p>Abajo no hay arena, hay piedras. Grandes, blancas, calientes. Me siento en una, con el acantilado detrás y el mar delante, y me quedo un buen rato así, mirando las boyas amarillas y las lanchas que pasan. El agua está tan clara que se ve el fondo desde la orilla.</p>
{foto("2023-08-01-moraig-rocas", "Sentado en una roca con gafas de sol junto al mar turquesa, con un gran acantilado y la costa detrás", "Con el acantilado de fondo", vertical=True)}

<h2>Una cerveza para cerrar</h2>
<p>Después de la playa, a comer. Una terraza con sombrillas blancas junto a una piscina, el monte lleno de casas al fondo y una jarra de cerveza fría que entra como si fuera agua. No hace falta más.</p>
{foto("2023-08-01-moraig-cerveza", "Bebiendo una jarra de cerveza en una terraza junto a una piscina, con sombrillas blancas y un monte con casas detrás", "La mejor cerveza del verano", vertical=True)}
<p class="remate">Cinco veranos en Valencia y todavía me sorprende lo que tengo a un par de horas de casa. Esta costa no se acaba nunca.</p>
"""


CUERPOS_VIAJES["cala-moraig-agua-turquesa-bajo-el-acantilado"] = cuerpo_moraig_2023


def cuerpo_benidorm_2023():
    return f"""
<p>Finales de septiembre. Mis padres y mi abuela están pasando unos días en Benidorm y me escapo a estar con ellos. Un año después de <a href="/experiencias/javea-una-semana-en-familia/">aquella semana en Jávea</a>, otra vez la familia junta frente al mar. Y otra vez, mi padre a mi lado, caminando por el paseo como si aquella llamada de enero de 2018 fuera de otra vida.</p>

{trayecto(["Valencia", "Benidorm"], 1, estoy=True)}

<h2>El balcón sobre el mar</h2>
<p>El ritual de cada tarde es el mismo: subir al casco antiguo, a la punta que separa las dos playas, y esperar al atardecer en el Balcón del Mediterráneo. Un mirador de balaustradas blancas colgado de una roca sobre el agua, con una rosa de los vientos dibujada en el suelo. Allí se junta medio Benidorm, y todos miran hacia el mismo sitio.</p>
{foto("2023-09-25-benidorm-balcon", "El Balcón del Mediterráneo, un mirador de balaustradas blancas sobre una roca con una rosa de los vientos en el suelo, lleno de gente al atardecer", "El Balcón del Mediterráneo", vertical=True)}
{foto("2023-09-25-benidorm-mirador", "La plaza del mirador con una pérgola de madera sobre columnas blancas con azulejos azules, llena de gente y con el cielo rosa del atardecer", "Esperando al atardecer", ancha=True)}

<h2>Dos playas, una ciudad</h2>
<p>A un lado, la playa de Levante: una curva larguísima de arena con los rascacielos en fila detrás y el paseo encendiéndose con guirnaldas de luces. El cielo se pone rosa, el mar se queda quieto y Benidorm, que de día parece una ciudad de vacaciones más, al atardecer se vuelve otra cosa.</p>
{foto("2023-09-25-benidorm-levante", "La playa de Levante de Benidorm al atardecer, con los rascacielos y el paseo iluminado, el mar en calma y el cielo rosa", "Levante, al caer el sol", ancha=True)}
<p>Al otro lado, el puerto, una calita pequeña al pie de la roca y la playa de Poniente, con las torres recortadas contra unas nubes enormes y una montaña con el pico entre la niebla al fondo.</p>
{pareja(("2023-09-25-benidorm-malpas", "Una cala pequeña al pie del acantilado, con el puerto, el espigón y los rascacielos de Poniente bajo un cielo de nubes al atardecer", "La cala junto al puerto", None), ("2023-09-25-benidorm-poniente", "El espigón del puerto y la playa de Poniente con los rascacielos y una montaña al fondo bajo nubes grises", "Poniente y las nubes", None))}

<h2>Una parada con sabor a chocolate</h2>
<p>Una mañana nos acercamos a la fábrica de chocolates Valor, a un paso de Benidorm. En la puerta, un camión de reparto antiguo, rojo y dorado, de los de hace un siglo. No me pude resistir a la foto.</p>
{foto("2023-09-25-benidorm-valor", "Apoyado en un camión de reparto antiguo rojo con el logo de Chocolates Valor, delante de un edificio de cristal con banderas", "El camión de Valor", vertical=True)}

<h2>La decisión</h2>
<p>Pero lo que de verdad me llevo de estos días no sale en ninguna foto. Llevaba meses con la sensación de que necesitaba un cambio, de que había llegado el momento de dejar de trabajar para otros y empezar algo propio. Y aquí, paseando con mis padres, mirando el mar por las tardes, lo decidí: me doy de alta como autónomo y arranco AGIL Growth, mi propia consultora de estrategia de marketing. Sin dejar el doctorado en la UCJC, que sigue su curso.</p>
<p>Da vértigo. Pero es el mismo vértigo que sentí en Barajas en 2017 con una maleta envuelta en plástico. Y aquello salió bien.</p>
<p class="remate">Hay decisiones que se toman en una oficina. Y otras que se toman en un mirador, con tu familia al lado, viendo cómo se pone el sol.</p>
"""


CUERPOS_VIAJES["benidorm-la-decision-frente-al-mar"] = cuerpo_benidorm_2023


def cuerpo_albarracin_2023():
    return f"""
<p>Hace dos años, en <a href="/experiencias/xativa-un-castillo-para-levantar-cabeza/">el castillo de Xàtiva</a>, escribía que estaba empezando a levantar cabeza. Hoy puedo decir algo más: las cosas están saliendo. Hace unos días me confirmaron que me conceden el contrato predoctoral en la UCJC. Tres años dedicados a la investigación, a la tesis, a lo que de verdad quiero hacer. Todavía me lo repito para creérmelo.</p>
<p>Así que el puente de diciembre lo celebramos subiendo a la sierra de Teruel. Somos cuatro: Pablo, Romana, Alberto y yo. Destino: Albarracín.</p>

{trayecto(["Valencia", "Albarracín"], 1, estoy=True)}

<h2>Un pueblo de color rosa</h2>
<p>Albarracín aparece de golpe, encaramado a una roca que el río ha ido rodeando durante siglos. Casas altas de color rosa y teja, balcones de madera que casi se tocan por encima de las calles, y por encima de todo, la torre de la catedral con su chapitel de azulejos azules y blancos. El sol de diciembre, bajo y frío, lo tiñe todo de un tono cálido que no se parece a nada.</p>
{foto("2023-12-08-albarracin-sol", "El sol sobre Albarracín, con casas rosadas en primer plano y la torre de la catedral recortada contra el monte", "La primera vista", vertical=True)}
{foto("2023-12-08-albarracin-arco", "La torre de la catedral con su chapitel de azulejos enmarcada por un arco de piedra, con casas rosadas y tejados delante", "La catedral, a través de un arco", vertical=True)}

<h2>Perderse por las calles</h2>
<p>Aquí no hay calles rectas. Todo sube, baja y gira. Escaleras de piedra que no sabes adónde llevan, faroles de hierro colgados de las esquinas, una panadería con la puerta en arco y una parra con las últimas hojas amarillas del otoño trepando por la fachada. Te paras cada pocos metros, no por cansancio, sino porque cada rincón pide una foto.</p>
{pareja(("2023-12-08-albarracin-farol", "Una calle estrecha y empinada con un farol de hierro, casas de color ocre y rosa, balcones de madera y una parra amarilla", "Faroles y balcones", None), ("2023-12-08-albarracin-escalera", "Una escalera de piedra entre casas altas de piedra y rosa, con un rosal y ropa tendida en un balcón", "Calles que suben", None))}

<h2>Las murallas sobre el monte</h2>
<p>Por encima del pueblo, las murallas trepan por la ladera como una cremallera de piedra hasta una torre en lo más alto. Abajo, las casas se agolpan junto al río, y al fondo, el cañón se abre entre paredes de roca.</p>
{foto("2023-12-08-albarracin-murallas", "Panorámica de Albarracín con las casas rosadas, la calle principal y las murallas subiendo por el monte hasta una torre", "Las murallas", ancha=True)}
<p>Subimos por el camino hasta lo alto. Junto a una torre de ladrillo de otra iglesia, con su tejadillo rojo, el pueblo entero se despliega a los pies: la catedral, los tejados, la vega del río con los chopos desnudos y la carretera serpenteando.</p>
{foto("2023-12-08-albarracin-torre", "Una torre de ladrillo con tejadillo rojo junto a un camino, con la catedral, el pueblo y el monte al fondo bajo un cielo de nubes", "La otra torre", vertical=True)}
{pareja(("2023-12-08-albarracin-yo-torre", "Sonriendo con chaqueta negra en lo alto del pueblo, con la catedral y la torre de ladrillo detrás", "En lo alto", None), ("2023-12-08-albarracin-mirando-torre", "De espaldas mirando la torre de ladrillo y la catedral al atardecer", "Mirando el pueblo", None))}
{foto("2023-12-08-albarracin-grupo", "Los cuatro amigos sonriendo en lo alto del pueblo, con la torre de ladrillo, la catedral y el monte detrás", "Los cuatro", vertical=True)}

<h2>El atardecer</h2>
<p>Seguimos subiendo hasta los restos de la muralla. Me siento en una piedra con las piernas colgando y me quedo mirando. Abajo, Albarracín se va tiñendo de rosa y naranja. Arriba, un cielo lleno de nubes que se encienden por los bordes. No hablo. No hace falta.</p>
{foto("2023-12-08-albarracin-desde-arriba", "Albarracín visto desde lo alto al atardecer, con los tejados, la catedral y las paredes del cañón", "El pueblo a los pies", vertical=True)}
{pareja(("2023-12-08-albarracin-sentado", "Sentado de perfil en una roca de la muralla, mirando el atardecer sobre el pueblo", "Sin prisa", None), ("2023-12-08-albarracin-sentado-espaldas", "Sentado de espaldas en la muralla, mirando el pueblo y las nubes doradas", "Viendo caer el sol", None))}
{foto("2023-12-08-albarracin-panoramica", "Panorámica del atardecer sobre Albarracín, con el valle, el pueblo y el sol entre las nubes", "Se pone el sol", ancha=True)}
{foto("2023-12-08-albarracin-catedral-nubes", "El pueblo con la catedral bajo un cielo de nubes oscuras atravesado por la luz", "Última luz", vertical=True)}

<h2>Un vermú para celebrarlo</h2>
<p>Ya de noche, bajamos a entrar en calor en un bar con paredes de piedra, mantel de periódico y un cartel de azulejos que celebraba sus veinticinco años: La Parroquia. Vermú, vino, patatas y risas. Y en algún momento, levanto el vaso y brindo por lo mío: por tres años de investigación por delante.</p>
{foto("2023-12-08-albarracin-bar", "Selfie de los cuatro amigos sonriendo en un bar con paredes de piedra, vasos y una botella sobre la mesa y un cartel de azulejos detrás", "Brindis en La Parroquia", ancha=True)}
<p class="remate">Hubo años en que todo costaba. Este diciembre, desde lo alto de una muralla, por primera vez en mucho tiempo, sentí que el camino iba por donde yo quería.</p>
"""


CUERPOS_VIAJES["albarracin-cuando-las-cosas-empiezan-a-salir"] = cuerpo_albarracin_2023


def cuerpo_chelva_2024():
    return f"""
<p>Primer domingo de febrero. El año ha empezado con mucho trabajo por delante: la tesis, AGIL Growth, mil cosas a la vez. Así que, para coger aire, un plan sencillo: coche, una hora y poco hacia el interior y un pueblo que tenía apuntado desde hacía tiempo. Chelva.</p>

{trayecto(["Valencia", "Chelva"], 1, estoy=True)}

<h2>Una iglesia que no cabe en la plaza</h2>
<p>Lo primero que te encuentras es la iglesia. Una fachada de piedra dorada llena de columnas y hornacinas, una torre de campanario de colores con un reloj enorme y, delante, una fuente de piedra con tres pisos que no para de echar agua. Para un pueblo de este tamaño, parece una catedral.</p>
{foto("2024-02-04-chelva-iglesia", "La fachada barroca de piedra de la iglesia de Chelva, con su torre de colores y un reloj, y una fuente de piedra de varios pisos delante bajo el cielo azul", "La iglesia y su fuente", vertical=True)}
<p>Dentro, la sorpresa: un retablo de madera clara tallado hasta el último centímetro, con columnas retorcidas, santos y angelitos, bajo una bóveda pintada de rosa y gris. Me quedo un rato mirando hacia arriba, con el cuello torcido.</p>
{foto("2024-02-04-chelva-retablo", "Un gran retablo de madera clara tallada con columnas salomónicas, santos y una virgen iluminada, bajo una bóveda decorada", "El retablo", vertical=True)}

<h2>Calles azules</h2>
<p>Y luego, perderse. Chelva tiene varios barrios antiguos, cada uno con su historia, y lo que más se recuerda de todos es el color. Casas blancas con los zócalos, las puertas y las ventanas pintadas de azul intenso, balcones de hierro, cuestas que suben y bajan y, al fondo de cada calle, el monte.</p>
{foto("2024-02-04-chelva-calle-azul", "Una calle estrecha en cuesta con casas blancas de zócalos y ventanas azules, balcones de hierro y el monte al fondo", "Azul y blanco", vertical=True)}
{pareja(("2024-02-04-chelva-yo-calle", "Sonriendo en una calle de casas blancas y azules, con balcones de hierro y el monte al fondo", "Pillado sonriendo", None), ("2024-02-04-chelva-yo-mirando", "Mirando hacia arriba junto a una fachada blanca con puerta y ventanas azules y balcones de hierro", "Mirando hacia arriba", None))}
<p>Hay fachadas que son pequeños museos: macetas colgadas, azulejos con santos, una herradura, un farol de hierro, cestos de esparto, contraventanas de madera vieja. Cada vecino decora su trozo de calle a su manera.</p>
{foto("2024-02-04-chelva-fachada", "Una fachada blanca decorada con macetas colgadas, azulejos, un farol, contraventanas de madera y cestos de esparto", "Cada casa, un museo", vertical=True)}
{pareja(("2024-02-04-chelva-ermita", "Una pequeña ermita de color azul con espadaña y campana, un porche de tejas sobre columnas de piedra y una puerta en arco", "La ermita azul", None), ("2024-02-04-chelva-plaza", "Una placita de suelo de ladrillo con una estrella dibujada, entre casas blancas y muros de adobe", "Rincones", None))}
{foto("2024-02-04-chelva-ganchillo", "Un pasadizo cubierto con vigas de madera vieja y una guirnalda de banderines de ganchillo de colores", "Banderines de ganchillo", ancha=True)}
{foto("2024-02-04-chelva-calle-amarilla", "Una calle en cuesta con casas de zócalos amarillos y blancos, una rampa con barandilla y faroles", "Más cuestas", ancha=True)}

<h2>El pueblo del agua</h2>
<p>Si algo tiene Chelva, es agua. Por las calles van apareciendo carteles de la Ruta del Agua, y en cada esquina hay una fuente: una encalada de blanco y azul con su caño corriendo, otra metida en un hueco de la roca con su pozo de piedra, un lavadero con la fecha pintada en rojo, «Año 1947».</p>
{pareja(("2024-02-04-chelva-fuente", "Una fuente encalada de blanco con el borde azul y un caño del que cae agua, junto a una fachada ocre con plantas", "Agua en cada esquina", None), ("2024-02-04-chelva-pozo", "Un pozo de piedra con un arco de hierro dentro de un hueco excavado en la roca", "El pozo en la roca", None))}
{foto("2024-02-04-chelva-lavadero", "Un lavadero blanco con una pila de agua verde, un caño y la inscripción Año 1947 pintada en rojo, junto a un muro de piedra", "El lavadero de 1947", ancha=True)}
<p>En un rincón, un banco de madera entre dos naranjos cargados de fruta, apoyado contra la roca viva. Me siento, estiro los brazos y me quedo un rato al sol, sin hacer nada.</p>
{foto("2024-02-04-chelva-banco", "Sentado en un banco de madera con los brazos estirados, entre dos naranjos con naranjas y una pared de roca detrás", "Entre naranjos")}

<h2>Fuera del pueblo</h2>
<p>Por la tarde, hacia el río. El paisaje cambia de golpe: laderas de tierra roja y amarilla con pinos agarrados al borde, y abajo, entre paredes de roca, una poza de agua verde turquesa tan quieta que parece un espejo.</p>
{foto("2024-02-04-chelva-barranco", "Laderas de tierra roja y amarilla con estratos de roca y pinos, bajo un cielo azul", "Tierra roja", ancha=True)}
{foto("2024-02-04-chelva-poza", "Una poza de agua verde turquesa entre grandes paredes de roca, con un pequeño salto de agua al fondo y cañas en la orilla", "La poza", ancha=True)}
<p>En la roca, un túnel excavado a mano, estrecho y alargado, que se pierde en la oscuridad. Y siguiendo la orilla, una fila de chopos desnudos inclinados sobre el agua, con la última luz del día volviéndolo todo azul.</p>
{pareja(("2024-02-04-chelva-tunel", "La boca de un túnel estrecho excavado en roca clara que se adentra en la oscuridad", "Un túnel en la roca", None), ("2024-02-04-chelva-rio", "El río junto a una fila de chopos desnudos e inclinados al atardecer, con el monte detrás", "El río al caer la tarde", None))}
<p class="remate">A una hora de Valencia, un pueblo azul, mil fuentes y un río entre la roca. Hay domingos que recargan las pilas para todo un mes.</p>
"""


CUERPOS_VIAJES["chelva-azul-blanco-y-agua"] = cuerpo_chelva_2024


def cuerpo_anna_2024():
    return f"""
<p>Un mes y medio después de <a href="/experiencias/chelva-azul-blanco-y-agua/">Chelva</a>, otro domingo de agua. Esta vez, Anna: un pueblo pequeño de la Canal de Navarrés, a una hora de Valencia, famoso por algo que no esperas encontrar tan cerca de casa. Cascadas.</p>

{trayecto(["Valencia", "Anna"], 1, estoy=True)}

<h2>Bajando hacia el agua</h2>
<p>El cielo amanece gris, de los que amenazan pero no cumplen. Empezamos a bajar por un sendero de tierra clara, con la mochila en la mano, entre pinos y matorral. A un lado, las ruinas de una vieja construcción de piedra, sin tejado y cubierta de hiedra, como si el monte se la estuviera comiendo poco a poco. Y desde abajo, cada vez más fuerte, el ruido del agua.</p>
{foto("2024-03-24-anna-camino", "De espaldas con sudadera verde agua bajando por un sendero de tierra entre vegetación, con unas ruinas cubiertas de hiedra a un lado y un monte de pinos al fondo bajo un cielo gris", "El sendero", vertical=True)}

<h2>La primera cascada</h2>
<p>Y de repente, ahí está. Una cortina de agua que cae desde lo alto de una pared de roca y tierra roja, cubierta de musgo, hiedra y cañas. Abajo, una poza que hierve de espuma y piedras redondeadas por el agua. Me acerco hasta donde me deja la roca, apoyo un pie y me quedo mirando hacia arriba. El agua salpica hasta aquí.</p>
{pareja(("2024-03-24-anna-cascada-cerca", "De espaldas frente a una cascada que cae sobre una poza, entre rocas y vegetación", "Frente al agua", None), ("2024-03-24-anna-cascada-roca", "Con un pie apoyado en una roca, mirando hacia arriba una cascada alta junto a una pared cubierta de vegetación", "Mirando hacia arriba", None))}
<p>Para verla desde otro ángulo hay que meterse entre ramas y troncos caídos, pisando roca mojada. Desde ahí, la cascada se ve enmarcada por el bosque, como si estuvieras espiándola.</p>
{foto("2024-03-24-anna-ramas", "De pie sobre una roca mojada mirando la cascada, enmarcado por ramas y un tronco caído", "Entre las ramas", vertical=True)}

<h2>Agua turquesa y gente colgando</h2>
<p>Un poco más allá, la imagen del día. Una pared enorme tapizada de helechos y musgo, con dos chorros de agua cayendo a la vez sobre una poza de un turquesa que parece imposible. Y arriba del todo, en el borde, un grupo de barranquistas con casco y neopreno preparando las cuerdas para bajar en rápel por la cascada. Yo, desde la roca de abajo, prefiero mirar.</p>
{foto("2024-03-24-anna-cascada", "Una cascada doble cayendo por una pared cubierta de musgo y helechos sobre una poza turquesa, conmigo de espaldas sobre una roca", "La cascada doble", vertical=True)}
{foto("2024-03-24-anna-barranquistas", "Barranquistas con casco preparando las cuerdas en lo alto de una cascada, mientras la miro desde una roca abajo", "Rápel en la cascada", vertical=True)}
<p>Antes de irnos, la foto de grupo: tres amigos, cada uno con un bastón de caña recogido por el camino, delante del agua. Parecemos peregrinos.</p>
{foto("2024-03-24-anna-grupo", "Tres amigos sonriendo con bastones de caña delante de una cascada y una poza clara", "Con bastón y todo", vertical=True)}
<p class="remate">Nueva Zelanda me enseñó a buscar cascadas en la otra punta del mundo. Anna me recordó que a veces las tienes a una hora de casa.</p>
"""


CUERPOS_VIAJES["anna-cascadas-entre-el-verde"] = cuerpo_anna_2024


def cuerpo_tamraght_2024():
    return f"""
<p>La última vez que me subí a un avión para salir de España fue en Bangkok, en junio de 2019, con la maleta a punto de perderse en Moscú. Desde entonces: una pandemia, un despido, proyectos que no salieron, un trabajo nuevo, otro cambio, una empresa propia y un doctorado. Casi cinco años sin cruzar una frontera.</p>
<p>Hasta hoy. Una semana en Marruecos, del 4 al 11 de abril. Y la primera parada la tengo clara: el mar.</p>

{trayecto(["Valencia", "Tamraght"], 1, estoy=True)}

<h2>Un hostel con vistas al Atlántico</h2>
<p>Me he cogido un hostel en Tamraght, un pueblo pequeño de la costa atlántica, al norte de Agadir, que vive del surf. Barato, cerca de la playa y con un desayuno incluido que, solo por eso, ya merece la pena. Es como volver a tener veinticinco años y la mochila al hombro, pero con algo más de calma.</p>
<p>Desde lo alto del pueblo se ve todo: edificios de color arena con balcones azules, un trozo de matorral seco, la carretera que corre paralela a la costa y, al fondo, el océano, gris azulado bajo un cielo lleno de nubes.</p>
{foto("2024-04-05-tamraght-panoramica", "Panorámica desde lo alto de Tamraght: edificios de color arena, una carretera, casas blancas entre palmeras y el océano Atlántico al fondo bajo un cielo nublado", "Tamraght desde arriba", ancha=True)}
<p>Hacia el interior, las colinas secas, salpicadas de arganes, con hileras de casas blancas nuevas colgadas de la ladera. Esta costa está creciendo deprisa.</p>
{foto("2024-04-05-tamraght-colinas", "Colinas secas salpicadas de árboles bajos, con hileras de casas blancas y edificios de color arena en la ladera, y un campo verde delante", "Las colinas", ancha=True)}

<h2>Una playa sin final</h2>
<p>He venido con una idea: hacer surf. Desde aquel primer intento en <a href="/experiencias/mi-primera-ola-en-piha/">Piha</a> y aquella tarde en <a href="/experiencias/surf-en-bondi-beach/">Bondi</a>, las olas me tenían pendiente una revancha. Y esta costa es de las mejores para intentarlo.</p>
<p>La playa es enorme. Arena dorada que se pierde a lo lejos, una duna protegida con vallas de madera, un tamarisco solitario doblado por el viento y una roca oscura en mitad de la orilla. Las olas rompen en filas largas, una detrás de otra, y el agua se llena de gente con tablas.</p>
{foto("2024-04-05-tamraght-dunas", "Una playa enorme de arena dorada con una valla de madera sobre la duna, un tamarisco y una roca en la orilla", "La duna", ancha=True)}
{pareja(("2024-04-05-tamraght-socorrista", "Una torre de socorrista de madera sobre la arena, con el mar brillando al sol detrás", "La torre del socorrista", None), ("2024-04-05-tamraght-orilla", "La orilla con la arena mojada brillante, gente bañándose y surfistas entre las olas, y un promontorio de roca al fondo", "Surfistas en el agua", None))}
<p>Por la tarde, el sol se cuela entre una bruma fina y deja el mar como si fuera de plata. Dos personas se meten en el agua y se quedan ahí, pequeñísimas, frente a un océano que no se acaba.</p>
{foto("2024-04-05-tamraght-sol", "El sol tras una bruma blanca sobre el mar, con reflejos plateados en el agua y dos bañistas a lo lejos", "Mar de plata", ancha=True)}

<h2>El primer atardecer</h2>
<p>Y para cerrar el primer día completo, el atardecer. El cielo se vuelve naranja, el sol baja redondo y perfecto hacia el horizonte y su reflejo se estira sobre la arena mojada. Alguien pasea por la orilla. Un niño corre hacia las olas. Yo me quedo mirando, con esa sensación que no tenía desde hacía años: la de estar lejos de casa y sentirme exactamente donde quiero estar.</p>
{foto("2024-04-05-tamraght-atardecer", "El sol bajando sobre el Atlántico en un cielo naranja, con su reflejo en la arena mojada y una persona caminando por la playa", "El primer atardecer", vertical=True)}
<p class="remate">Cinco años después, otra vez en la carretera. Y mañana, Agadir.</p>
"""


CUERPOS_VIAJES["marruecos-tamraght-olas-y-un-hostel-junto-al-mar"] = cuerpo_tamraght_2024


def cuerpo_agadir_2024():
    return f"""
<p>Hoy cambio la playa de Tamraght por la ciudad. Agadir está a un paso, al sur, y tiene una forma muy clara de presentarse: desde arriba.</p>

{trayecto(["Tamraght", "Agadir", "Tamraght"], 1, estoy=True)}

<h2>La kasbah en lo alto</h2>
<p>Sobre un monte que domina toda la ciudad está la kasbah de Agadir Oufella. Una muralla blanca, almenada, con contrafuertes enormes y una puerta en arco al fondo de una cuesta empedrada. En la explanada de delante, un par de camellos tumbados con mantas de colores esperan a que algún turista se anime a subir. El cielo, blanco de calima, lo vuelve todo un poco irreal.</p>
{foto("2024-04-06-agadir-kasbah", "La muralla blanca almenada de la kasbah de Agadir Oufella sobre una explanada empedrada, con camellos tumbados y turistas paseando", "La muralla de la kasbah", ancha=True)}
<p>Esta kasbah es casi todo lo que quedó de la ciudad vieja. En 1960 un terremoto destruyó Agadir en cuestión de segundos, y la ciudad se levantó de nuevo un poco más al sur. Por eso abajo todo es nuevo, ancho y blanco.</p>

<h2>La bahía a los pies</h2>
<p>Y desde el mirador, la recompensa. Una bahía enorme en forma de media luna, con una playa de arena dorada que se pierde en el horizonte, la ciudad blanca detrás y, justo debajo, el puerto deportivo con sus casas de tejados rojos y los veleros amarrados.</p>
{foto("2024-04-06-agadir-bahia", "La bahía de Agadir desde lo alto de la kasbah: una playa curva de arena dorada, la ciudad blanca y el puerto deportivo con casas de tejados rojos", "La bahía de Agadir", ancha=True)}
{pareja(("2024-04-06-agadir-yo-muro", "Sentado sonriendo en el muro de piedra del mirador, con la bahía de Agadir detrás", "En el mirador", None), ("2024-04-06-agadir-yo-mirando", "Sentado en el muro mirando hacia la bahía y la ciudad", "Mirando la bahía", None))}
<p>Hacia el otro lado, el puerto pesquero. Cientos de barcos apretados unos contra otros, naves industriales, diques que se meten en el mar. Uno de los puertos de pesca más importantes del país, y desde aquí arriba parece una maqueta.</p>
{foto("2024-04-06-agadir-puerto", "El puerto pesquero de Agadir desde arriba, con cientos de barcos amarrados, diques y naves bajo un cielo de calima", "El puerto pesquero", ancha=True)}

<h2>Mezquitas y zoco</h2>
<p>Ya abajo, en la ciudad, la gran mezquita. Un minarete alto y estrecho, con celosías talladas en piedra, y una puerta de herradura enmarcada en azulejos verdes. Me quedo en la escalinata mientras los fieles entran descalzos.</p>
{pareja(("2024-04-06-agadir-minarete", "Un minarete alto con celosías de piedra tallada junto a la fachada decorada de una mezquita", "El minarete", None), ("2024-04-06-agadir-mezquita-yo", "De pie ante la escalinata de una mezquita con una gran puerta de herradura enmarcada en azulejos verdes, mientras dos hombres entran", "En la puerta de la mezquita", None))}
<p>Y después, el zoco. Primero una plaza con palmeras, otra mezquita de minarete claro y puestos de ropa extendidos por el suelo, con gente regateando bajo el sol. Luego, bajo un techo azul de celosías, pasillos interminables de chilabas, camisetas de fútbol, telas brillantes y un río de gente que no para.</p>
{foto("2024-04-06-agadir-mezquita-mercado", "Una plaza con palmeras y un minarete claro, con puestos de ropa en el suelo y mucha gente comprando", "La plaza del mercado", vertical=True)}
{foto("2024-04-06-agadir-zoco", "Un pasillo cubierto del zoco con techo azul de celosías, tiendas de ropa y telas de colores a los lados y mucha gente caminando", "El zoco", ancha=True)}

<h2>La playa al final del día</h2>
<p>Para terminar, bajo a la playa. A esta hora está casi vacía: arena lisa, cientos de gaviotas descansando, las casas blancas del puerto deportivo encendidas de rosa con la última luz. Y en el monte, sobre la ladera, la kasbah que he visitado por la mañana, con las letras gigantes en árabe que se ven desde toda la ciudad.</p>
{foto("2024-04-06-agadir-playa-monte", "La playa de Agadir casi vacía con gaviotas sobre la arena, edificios blancos y el monte de la kasbah con letras gigantes en la ladera", "La kasbah, desde la playa", ancha=True)}
{foto("2024-04-06-agadir-playa-marina", "Gaviotas en la arena de la playa frente a los edificios blancos del puerto deportivo, iluminados de rosa al caer la tarde", "Gaviotas y luz rosa", ancha=True)}
<p class="remate">Una ciudad que se levantó de cero después de perderlo todo. Algo sé yo de eso.</p>
"""




CUERPOS_VIAJES["marruecos-agadir-desde-la-kasbah"] = cuerpo_agadir_2024


def cuerpo_marrakech_2024():
    return f"""
<p>No podía irme de Marruecos sin ver Marrakech. Está a unas cuatro horas de Agadir, así que contraté una excursión de un día en autobús. Salida temprano, mucho paisaje seco por la ventanilla y una parada en el camino que no esperaba.</p>

{trayecto(["Agadir", "Marrakech", "Agadir"], 1, estoy=True)}

<h2>Cabras en los árboles</h2>
<p>En mitad de la nada, el autobús se detiene junto a un campo de tierra roja salpicado de arganes. Y en uno de ellos, lo que parece un montaje: una docena de cabras subidas a las ramas, en equilibrio, como si fueran frutos. Unas comen hojas, otras miran al horizonte, otras simplemente están ahí, a tres metros del suelo, tan tranquilas.</p>
{foto("2024-04-09-marrakech-cabras-arbol", "Un argán a contraluz con una docena de cabras subidas a sus ramas", "Cabras en un argán", ancha=True)}
<p>Las cabras trepan a los arganes para comerse sus frutos, y de esos frutos sale el aceite de argán, uno de los grandes tesoros de esta región. Aunque, siendo sinceros, en esta parada también hay algo de espectáculo para turistas. Abajo, el resto del rebaño descansa a la sombra.</p>
{pareja(("2024-04-09-marrakech-cabras-rama", "Tres cabras a contraluz de pie sobre una rama larga de argán", "En equilibrio", None), ("2024-04-09-marrakech-cabras-suelo", "Un rebaño de cabras a la sombra de un argán en un campo de tierra roja", "El resto del rebaño", None))}

<h2>La Koutoubia</h2>
<p>Llegamos a Marrakech con un cielo azul intenso, sin una nube. Y lo primero que aparece es la Koutoubia: un minarete de piedra rojiza de casi setenta metros, con ventanas de arcos tallados y una franja de azulejos verdes arriba del todo. Lleva más de ocho siglos siendo el punto más alto de la ciudad, y ningún edificio de la medina puede superarlo.</p>
{pareja(("2024-04-09-marrakech-koutoubia", "El minarete de la Koutoubia, alto y de piedra rojiza, bajo un cielo azul intenso, con palmeras y una plaza delante", "La Koutoubia", None), ("2024-04-09-marrakech-koutoubia-sol", "El minarete de la Koutoubia con el sol justo encima y el muro de la mezquita a un lado", "A contraluz", None))}
<p>Al lado, una explanada llena de bases de columnas de ladrillo, cortadas a ras de suelo. Son los restos de una primera mezquita que se levantó aquí y se derribó porque estaba mal orientada hacia La Meca. Encima, alfombras verdes enrolladas a medio quitar.</p>
{foto("2024-04-09-marrakech-koutoubia-ruinas", "Bases de columnas de ladrillo en una explanada junto al muro de la mezquita, con alfombras verdes sobre el suelo", "Lo que queda de la primera mezquita", ancha=True)}

<h2>Perderse en la medina</h2>
<p>Y luego, la medina. Calles estrechas de paredes rosas y ocres, cables por todas partes, gente, motos, puestos de frutos secos y especias, telas colgando de cada toldo. Es imposible ir en línea recta: el grupo avanza en fila y el guía va señalando cosas que se pierden entre el ruido.</p>
{foto("2024-04-09-marrakech-zoco-calle", "Una calle de la medina llena de gente, con puestos de ropa y frutos secos y edificios rosas", "La medina", ancha=True)}
<p>Hay rincones que te paran en seco. Una pequeña zawiya de color salmón, con su cúpula y una puerta verde bajo un tejadillo de tejas verdes, mientras un hombre escribe con tiza en árabe sobre la pared. Una puerta de herradura con un alero de madera tallada y un zócalo de azulejos verdes y blancos. Un callejón donde solo se ven paredes naranjas, una ventana de madera y la sombra de los cables.</p>
{foto("2024-04-09-marrakech-zawiya", "Una pequeña zawiya de color salmón con cúpula y puerta verde bajo un tejadillo de tejas verdes, y un hombre escribiendo en árabe con tiza en la pared", "Escribir en la pared", ancha=True)}
{pareja(("2024-04-09-marrakech-puerta", "Una puerta en arco de herradura con un alero de madera tallada, tejas verdes y un zócalo de azulejos verdes y blancos", "Una puerta de la medina", None), ("2024-04-09-marrakech-callejon", "Un callejón de paredes naranjas y ocres con una ventana de madera y la sombra de los cables", "Paredes naranjas", None))}

<h2>Los zocos</h2>
<p>Los zocos son otro mundo. Pasillos cubiertos con celosías de madera por donde la luz entra a rayas, alfombras colgadas, pufs de cuero apilados hasta el techo, lámparas, cerámica y cuadros de colores con la Koutoubia, camellos y jinetes. Un vendedor espera sentado en su silla, sin prisa, mirando el móvil. Aquí todo se regatea.</p>
{pareja(("2024-04-09-marrakech-zoco-cubierto", "Un pasillo del zoco cubierto por una celosía de madera, con alfombras, cuadros y pufs de cuero apilados y mucha gente", "Bajo la celosía", None), ("2024-04-09-marrakech-zoco-cuadros", "Un puesto de cuadros de colores en una calle del zoco, con turistas caminando hacia un arco", "Cuadros para turistas", None))}

<h2>Un cuscús y la gran plaza</h2>
<p>Para comer, lo que tocaba: un cuscús en plato de barro, con calabaza, zanahoria, calabacín, garbanzos y cebolla caramelizada por encima. De esos platos que te reconcilian con cualquier caminata.</p>
{foto("2024-04-09-marrakech-cuscus", "Un plato de barro de cuscús con calabaza, zanahoria, calabacín, garbanzos y cebolla caramelizada", "Cuscús", ancha=True)}
<p>Y antes de volver al autobús, la plaza Jemaa el-Fna. Por la tarde todavía está a medio montar: toldos verdes de los puestos de zumo de naranja, montañas de cestos de esparto, un aguador con su sombrero de colores. Dicen que por la noche se llena de humo, música y puestos de comida. Me quedo con las ganas de verlo.</p>
{foto("2024-04-09-marrakech-jemaa", "La plaza Jemaa el-Fna por la tarde, con toldos verdes de los puestos, cestos de esparto y gente paseando", "Jemaa el-Fna", ancha=True)}
{foto("2024-04-09-marrakech-koutoubia-tarde", "La Koutoubia al final de la tarde, con la muralla rosa, palmeras y un autobús en primer plano", "Despedida de la Koutoubia", ancha=True)}
<p class="remate">Un solo día en Marrakech no da para nada. Pero da para saber que tengo que volver.</p>
"""


CUERPOS_VIAJES["marruecos-marrakech-la-ciudad-roja"] = cuerpo_marrakech_2024


def cuerpo_tamraght_despedida_2024():
    return f"""
<p>Último día completo en Marruecos. Mañana toca volver a casa, así que hoy no hay excursión ni autobús. Solo Tamraght, el mar y ganas de quedarme un poco más.</p>

{trayecto(["Tamraght", "Agadir", "Marrakech", "Tamraght", "Valencia"], 3, estoy=True)}

<h2>La revancha con las olas</h2>
<p>Antes de contar el último día, una cuenta pendiente. El lunes, la víspera de Marrakech, por fin hice lo que había venido a hacer: surf. Mi historia con las tablas viene de lejos: mi <a href="/experiencias/mi-primera-ola-en-piha/">primera ola en Piha</a>, en Nueva Zelanda, y otra tarde peleándome con el agua en <a href="/experiencias/surf-en-bondi-beach/">Bondi</a>. Desde entonces, cinco años sin pisar una.</p>
<p>Neopreno negro, una tabla verde de espuma bastante más alta que yo y las olas rompiendo blancas en la orilla. No voy a contar cuántas veces me caí ni cuánta agua salada tragué. La foto con el pulgar hacia arriba lo dice todo.</p>
{foto("2024-04-08-surf-tabla", "Con neopreno negro y el pulgar hacia arriba junto a una tabla de surf verde clavada en la arena, con las olas y unas rocas detrás", "El día de surf", vertical=True)}

<h2>Mirar las olas desde arriba</h2>
<p>Hoy, en cambio, me toca mirar. Subo al acantilado que hay sobre la playa, me siento en la tierra con las rodillas dobladas y me quedo un buen rato viendo el agua. Hay decenas de surfistas tumbados sobre sus tablas esperando la ola buena y al fondo un promontorio de roca cierra la playa.</p>
{foto("2024-04-10-tamraght-surfistas", "Decenas de surfistas en el agua esperando las olas, con un promontorio de roca al fondo, vistos desde lo alto de una duna", "Esperando la ola", ancha=True)}
{pareja(("2024-04-10-tamraght-sentado", "Sentado en lo alto del acantilado, de perfil, mirando el mar con surfistas en el agua", "Sentado sobre el acantilado", None), ("2024-04-10-tamraght-perfil", "De perfil con gafas de sol, apoyado en un muro del paseo junto a la playa, con el mar y los surfistas detrás", "Con el mar de frente", None))}
<p>Es curioso. En Nueva Zelanda, con veintitantos, quería estar siempre en el agua. Ahora disfruto casi más viéndolos desde aquí arriba.</p>

<h2>Un paseo hacia el pueblo</h2>
<p>Después, un paseo por el camino que va de la playa al pueblo, entre adelfas en flor, tamariscos y plantas que aguantan la sal. Al fondo, Tamraght: casas de colores amontonadas en la ladera, con las colinas secas detrás. Camino despacio, con las manos en los bolsillos y la mochila a la espalda, sin ninguna prisa por llegar.</p>
{pareja(("2024-04-10-tamraght-paseo", "Caminando de frente por un sendero entre adelfas y plantas, con las casas de colores de Tamraght al fondo", "De vuelta al pueblo", None), ("2024-04-10-tamraght-paseo-espaldas", "De espaldas con una mochila azul caminando por el sendero hacia el pueblo", "Sin prisa", None))}

<h2>Té a la menta</h2>
<p>Y para terminar el día, el salón del hostel. Un sofá bajo que rodea la habitación, cojines rojos con flecos y lentejuelas, telas de rayas amarillas y azules, una mesa de madera octogonal y, encima, una tetera de plata con un vaso de té a la menta. Abro el portátil un rato, porque AGIL Growth no se para, y luego lo cierro, me tumbo y me quedo así, sin hacer nada.</p>
{pareja(("2024-04-10-tamraght-te", "Sonriendo sentado con las piernas cruzadas en un sofá marroquí, con el portátil, una tetera de plata y un vaso de té en la mesa", "Trabajo con té", None), ("2024-04-10-tamraght-te-relajado", "Recostado en el sofá marroquí entre cojines rojos, con el portátil cerrado y la tetera en la mesa", "Ya no trabajo más", None))}
<p class="remate">Una semana. Cinco años esperándola y se ha pasado en un suspiro. Pero me vuelvo con algo que había perdido por el camino: las ganas de volver a salir ahí fuera.</p>
"""


CUERPOS_VIAJES["marruecos-tamraght-surf-y-despedida"] = cuerpo_tamraght_despedida_2024


def cuerpo_sagunto_2024():
    return f"""
<p>Hace diez días volvía de <a href="/experiencias/marruecos-tamraght-olas-y-un-hostel-junto-al-mar/">Marruecos</a> con ganas de seguir moviéndome. Así que este sábado, plan sencillo con mi amigo Alberto: media hora hacia el norte, hasta Sagunto.</p>

{trayecto(["Valencia", "Sagunto"], 1, estoy=True)}

<h2>Un castillo que no se acaba</h2>
<p>Desde abajo ya se ve que esto no es un castillo cualquiera. Las murallas almenadas recorren toda la cresta del monte, casi un kilómetro de piedra dorada subiendo y bajando sobre la roca, con cuevas abiertas en la ladera y torres que asoman por encima.</p>
{foto("2024-04-20-sagunto-castillo", "Las murallas almenadas del castillo de Sagunto recorriendo la cresta de un monte de roca y matorral, bajo un cielo azul", "Murallas sobre la cresta", ancha=True)}
<p>Aquí arriba ha pasado de todo. Íberos, romanos, musulmanes, cristianos y hasta las tropas de Napoleón. Y antes que todos ellos, Aníbal, que en el año 219 antes de Cristo sitió la ciudad durante meses y prendió la mecha de la segunda guerra púnica. Cada pueblo dejó su capa de piedra encima de la anterior.</p>
{pareja(("2024-04-20-sagunto-yo-muro", "De pie con gorra y polo azul marino sobre un muro de piedra, con el castillo en lo alto del monte detrás", "Con el castillo detrás", None), ("2024-04-20-sagunto-yo-sentado", "Sentado en un muro de piedra sonriendo, con las murallas y una cueva en la roca al fondo", "Un descanso entre ruinas", None))}

<h2>Por la cresta</h2>
<p>Subimos y caminamos por dentro del recinto, por explanadas de tierra y roca entre murallas, escaleras de piedra y torres a medio caer. Hace sol de primavera, sopla un poco de aire y a un lado, siempre, el mar.</p>
{foto("2024-04-20-sagunto-muralla", "Un camino de tierra entre murallas de piedra que sube hacia una torre en lo alto del castillo, con el mar al fondo", "Camino de la torre", vertical=True)}
{foto("2024-04-20-sagunto-panoramica", "Vista desde lo alto del castillo de Sagunto: murallas, patios, el pueblo a un lado, la huerta y el mar al fondo", "Todo el castillo, y el mar", ancha=True)}

<h2>El pueblo a los pies</h2>
<p>Desde el mirador, Sagunto entero: tejados de teja, la iglesia grande en medio del casco antiguo, una cúpula de azulejos azules y, más allá, un mar verde de naranjos que llega hasta la costa. Me apoyo en la barandilla y me quedo un rato mirando.</p>
{foto("2024-04-20-sagunto-pueblo", "Sagunto visto desde el castillo, con el casco antiguo de tejados de teja, una gran iglesia, la huerta de naranjos y el mar al fondo", "Sagunto desde arriba", ancha=True)}
{foto("2024-04-20-sagunto-mirador", "De espaldas con gorra y mochila azul, apoyado en la barandilla del mirador sobre el pueblo y la huerta", "En el mirador", vertical=True)}

<h2>Un teatro romano con tejado</h2>
<p>Al bajar, la sorpresa del día: el teatro romano. Las gradas originales siguen ahí, de piedra gastada, pero alrededor se levanta una escena nueva de ladrillo claro, enorme, con balcones, columnas antiguas encajadas en la pared y un tejado de madera que cuelga por encima del escenario. La restauración se hizo en los años noventa y dio muchísimo que hablar: hay quien la ve como una obra maestra y quien como un sacrilegio. Yo, de pie en medio, entiendo a los dos.</p>
{foto("2024-04-20-sagunto-teatro-yo", "Sonriendo con gorra apoyado en una barandilla del teatro romano, con la escena de ladrillo y el tejado de madera detrás", "La escena nueva", ancha=True)}
{pareja(("2024-04-20-sagunto-teatro-gradas", "Caminando por las gradas curvas del teatro romano, con las gradas antiguas de piedra al fondo y la escena de ladrillo a un lado", "Entre gradas", None), ("2024-04-20-sagunto-teatro-columna", "De pie en la barandilla bajo el tejado de madera, junto a una columna romana encajada en la escena", "Bajo el tejado", None))}
<p class="remate">Dos mil años de historia a media hora de casa. Después de Marruecos pensaba que me costaría volver a la rutina. Con planes así, cuesta un poco menos.</p>
"""


CUERPOS_VIAJES["sagunto-un-castillo-de-un-kilometro"] = cuerpo_sagunto_2024


def cuerpo_portaventura_2024():
    return f"""
<p>Hay planes que no necesitan justificación. El último fin de semana de julio, con el calor apretando en serio, Héctor, Manuela y yo nos vamos a PortAventura, en Salou. Dos días para hacer cola, gritar, mojarse y volver a tener quince años.</p>

{trayecto(["Valencia", "Salou"], 1, estoy=True)}

<h2>Empapados en el Far West</h2>
<p>Empezamos por lo más sensato con este calor: el agua. En la zona del Far West, entre rocas rojas que imitan un cañón del Oeste, nos subimos a una barca redonda de los rápidos. Al principio, todo sonrisas y gafas de sol. Diez minutos después, ni una parte del cuerpo seca. Y nadie se queja.</p>
{foto("2024-07-27-portaventura-rapidos", "Tres amigos sonriendo con gafas de sol en una barca redonda de los rápidos, bajo una pasarela de madera y con rocas rojas detrás", "Antes de mojarnos", vertical=True)}
<p>Repetimos con otra atracción de agua, esta vez entre paredes de bambú, y el selfie lo dice todo: Héctor con el pulgar arriba, Manuela riéndose y yo con cara de no querer bajarme.</p>
{foto("2024-07-27-portaventura-selfie", "Selfie de tres amigos con gafas de sol en una atracción de agua, uno con el pulgar hacia arriba", "Pulgar arriba", vertical=True)}

<h2>Ferrari Land</h2>
<p>Al lado del parque está Ferrari Land, y desde lejos ya se ve por qué: una torre roja y blanca altísima, con una montaña rusa que sube en vertical hasta el cielo. Es la Red Force, de las más altas y rápidas de Europa. Me hago la foto bajo el arco de la entrada, con las manos a la espalda y la cara de quien todavía no ha decidido si va a subirse.</p>
{foto("2024-07-27-portaventura-ferrari-land", "De pie bajo el arco rojo de la entrada de Ferrari Land, con la montaña rusa roja y blanca y una torre al fondo", "La entrada de Ferrari Land", vertical=True)}
<p>Dentro, una Italia en miniatura: calles con fachadas de pueblo italiano, un deportivo rojo reluciente dentro de una urna de cristal y, detrás, una réplica del Coliseo de Roma, con sus arcos de piedra blanca y una parte de ladrillo rojo a la vista. Ver un Coliseo a media hora de Tarragona tiene su gracia.</p>
{pareja(("2024-07-27-portaventura-ferrari-coche", "Un deportivo Ferrari rojo dentro de una urna de cristal, con arcos de piedra al fondo", "Rojo Ferrari", None), ("2024-07-27-portaventura-coliseo", "La réplica del Coliseo vista desde abajo, con arcos de piedra blanca y una parte de ladrillo rojo bajo el cielo azul", "Un Coliseo en Salou", None))}
<p class="remate">Después de tantos meses de tesis, clientes y madrugones, un fin de semana de atracciones con amigos es la mejor terapia que conozco.</p>
"""


CUERPOS_VIAJES["portaventura-un-fin-de-semana-de-atracciones"] = cuerpo_portaventura_2024


def cuerpo_lisboa1_2024():
    return f"""
<p>Hay viajes que se organizan en un mes y otros que se organizan en una tarde. Este es de los segundos. Alberto y yo salimos de Madrid con cinco días por delante y un plan muy poco detallado: Lisboa, Sintra, Cascais y lo que vaya saliendo.</p>

{trayecto(["Madrid", "Lisboa"], 1, estoy=True)}

<h2>Avenida abajo</h2>
<p>Empezamos por arriba, por la Avenida da Liberdade, y la bajamos sin prisa: aceras de piedra blanca y negra, hoteles con fachadas de otra época y, al final, la plaza de los Restauradores con su obelisco en medio.</p>
{pareja(("lisboa-avenida-palace", "Sentado en un banco delante de la fachada clásica del hotel Avenida Palace", "Primera parada", None), ("lisboa-restauradores-yo", "Sentado con gafas de sol en la plaza de los Restauradores, con el obelisco detrás", "Restauradores", None))}

<h2>La Glória</h2>
<p>Al lado de la plaza arranca la primera cuesta de verdad, y para subirla Lisboa tiene truco: el Elevador da Glória, un funicular amarillo que funciona desde el siglo XIX. Sube la calle casi en vertical, entre paredes llenas de grafitis, y baja otro igual en sentido contrario. Hacemos fotos hasta que nos aprendemos el horario.</p>
{foto("lisboa-gloria-3", "El funicular amarillo de la Glória subiendo una calle empinada entre fachadas con grafitis", "El Elevador da Glória", vertical=True)}
{pareja(("lisboa-gloria", "El funicular amarillo de la Glória visto de frente en la parada de abajo", "Esperando turno", None), ("lisboa-gloria-2", "El funicular de la Glória aparcado en la calle, con árboles detrás", "Amarillo Lisboa", None))}

<h2>El Rossio</h2>
<p>Después, el Rossio: una plaza enorme con el suelo de ondas en blanco y negro y dos fuentes de bronce que no paran de echar agua. Con el calor de agosto, quedarse un rato al lado es casi obligatorio.</p>
{foto("lisboa-rossio-fuente-2", "Delante de una de las fuentes de bronce del Rossio, con los edificios de la plaza detrás", "Las fuentes del Rossio", ancha=True)}

<h2>Hierro y ruinas</h2>
<p>Unas calles más allá aparece el Elevador de Santa Justa, una torre de hierro de principios del siglo XX metida entre los edificios de la Baixa, como un ascensor que alguien olvidó en la calle. Y arriba, asomando por encima de los tejados, los arcos sin techo del Convento do Carmo, que se quedó así tras el terremoto de 1755.</p>
{pareja(("lisboa-santa-justa", "El Elevador de Santa Justa, una torre de hierro entre edificios de la Baixa", "Santa Justa", None), ("lisboa-carmo", "Una calle de Lisboa subiendo hacia el barrio alto", "Cuesta arriba", None))}
<p class="remate">Primera tarde y ya me duelen las piernas. Lisboa se camina en vertical. Mañana, más.</p>
"""


def cuerpo_lisboa2_2024():
    return f"""
<p>Segundo día y segunda camiseta. Hoy toca la Lisboa de postal: la que baja hasta el río y la que se va por la orilla hasta Belém.</p>

<h2>Rua Augusta</h2>
<p>La Rua Augusta es la calle peatonal de la Baixa, recta como una regla, y termina en un arco triunfal enorme. Al cruzarlo se abre de golpe la Praça do Comércio: tres lados de soportales amarillos, la estatua a caballo del rey José I en el centro y el cuarto lado abierto entero al Tajo. Todo esto se reconstruyó después del terremoto de 1755, y se nota: es una plaza pensada para impresionar al que llega por el río.</p>
{pareja(("lisboa-augusta", "La Rua Augusta llena de gente, con el arco triunfal al fondo", "Rua Augusta", None), ("lisboa-arco-2", "El arco de la Rua Augusta visto desde abajo, entre dos edificios amarillos", "El arco", None))}
{foto("lisboa-comercio-yo", "De pie en la Praça do Comércio, con la estatua ecuestre de José I detrás", "Praça do Comércio", vertical=True)}

<h2>El Tajo</h2>
<p>Al otro lado de la plaza, el río. Tan ancho que parece mar. Dos columnas de piedra salen del agua en el Cais das Colunas y, al fondo, el puente 25 de Abril, rojo, con el Cristo Rei vigilando desde la otra orilla.</p>
{foto("lisboa-tejo-puente", "Junto al Tajo, con el puente 25 de Abril al fondo", "El Tajo y el puente", ancha=True)}

<h2>Belém</h2>
<p>Seguimos la orilla hasta Belém, de donde salían las carabelas. La Torre de Belém es más pequeña de lo que imaginaba, pero tiene algo de castillo de cuento: piedra blanca labrada, balcones y garitas, metida en el agua desde el siglo XVI.</p>
{pareja(("lisboa-belem", "La Torre de Belém de piedra blanca bajo el cielo azul", "La Torre de Belém", None), ("lisboa-belem-yo", "Sentado en un muro delante de la Torre de Belém", "Un descanso", None))}
{foto("lisboa-tejo-sentado", "Sentado al borde del muelle mirando el Tajo, con el puente al fondo", "Mirando el río", ancha=True)}

<h2>La calle rosa y la noche</h2>
<p>De vuelta en el centro, la Pink Street: una calle del Cais do Sodré pintada de rosa entera, suelo incluido, llena de bares y terrazas. Paramos a comer, luego un café con algo dulce, y para terminar el día, la Sé, la catedral, iluminada de noche como una fortaleza.</p>
{pareja(("lisboa-pink-street", "La Pink Street, una calle con el suelo pintado de rosa y terrazas a los lados", "Pink Street", None), ("lisboa-se", "La catedral de Lisboa iluminada de noche", "La Sé de noche", None))}
<p class="remate">Dos días y ya tengo claro que Lisboa se disfruta mejor sin mapa. Mañana cambiamos de paisaje: Sintra.</p>
"""


def cuerpo_sintra_2024():
    return f"""
<p>Hoy salimos de Lisboa. Sintra está a un paso, en una sierra cubierta de bosque donde los reyes y los millonarios del siglo XIX se construyeron sus caprichos. Y caprichos es la palabra.</p>

{trayecto(["Lisboa", "Sintra", "Lisboa"], 1, estoy=True)}

{foto("sintra-alberto-yo", "Con Alberto en un camino de Sintra, con un palacio de torres asomando entre los árboles", "Alberto y yo, listos")}

<h2>La Quinta da Regaleira</h2>
<p>Primera parada: la Quinta da Regaleira, una finca de principios del siglo XX llena de símbolos, jardines y pasadizos. El palacio parece una tarta gótica de piedra gris, pero lo mejor está en el jardín.</p>
{foto("sintra-palacio-arboles", "El palacio de la Quinta da Regaleira, de torres góticas, asomando entre los árboles", "El palacio", ancha=True)}
<p>El pozo iniciático. No es un pozo de agua: es una torre invertida, una escalera en espiral que baja nueve pisos hacia el fondo de la tierra, con columnas y barandillas de piedra. Desde abajo, mirando hacia arriba, el círculo de cielo se ve pequeñísimo.</p>
{pareja(("sintra-pozo-espiral", "La escalera en espiral del pozo iniciático, vista desde arriba", "Hacia abajo", None), ("sintra-pozo-arriba", "El pozo iniciático visto desde el fondo, con el círculo de cielo arriba", "Hacia arriba", None))}
<p>Del fondo del pozo salen túneles excavados en la roca, oscuros y húmedos, que acaban saliendo junto a una cascada y un lago. Es como un juego de pistas a escala real.</p>
{pareja(("sintra-tunel-yo", "De pie en un túnel de roca iluminado, en la Quinta da Regaleira", "Los túneles", None), ("sintra-cascada-yo", "Sentado en una roca junto a la cascada de la Quinta da Regaleira", "La salida", None))}

<h2>El Palacio da Pena</h2>
<p>Después subimos a lo más alto: el Palacio da Pena. Amarillo, rojo, cúpulas, almenas, azulejos y un tritón de piedra sobre una puerta. Es como si alguien hubiera mezclado todos los estilos de la historia en un solo edificio, y aun así funciona.</p>
{foto("sintra-pena-cupulas", "El Palacio da Pena, amarillo y rojo, con sus cúpulas bajo un cielo azul", "El Palacio da Pena", ancha=True)}
{pareja(("sintra-reloj", "La torre roja del reloj del Palacio da Pena", "La torre del reloj", None), ("sintra-triton", "La puerta del tritón, con la figura de piedra labrada y azulejos", "El tritón", None))}
<p>Entre los arcos de las terrazas, la sierra entera: bosque hasta el horizonte y, sobre otra cresta, las murallas del Castelo dos Mouros subiendo y bajando por las rocas.</p>
{pareja(("sintra-arcos-sentado", "Sentado entre los arcos de una terraza del Palacio da Pena, con el valle detrás", "Entre arcos", None), ("sintra-mouros-yo", "Sentado en un muro de la Pena, con el Castelo dos Mouros en la cresta del fondo", "El castillo de los moros", None))}

<h2>De vuelta, el Carmo</h2>
<p>Volvemos a Lisboa con el sol bajando, y aún nos queda energía para subir al Carmo. Desde la terraza, entre las ruinas del convento, los tejados naranjas, el castillo encendido por la última luz y el Tajo al fondo.</p>
{foto("lisboa-castillo-atardecer", "Los tejados de Lisboa al atardecer, con el castillo de São Jorge en lo alto", "Atardecer desde el Carmo", ancha=True)}
{pareja(("lisboa-mirador-yo", "Sentado en un mirador de Lisboa al atardecer", "Último rato", None), ("lisboa-carmo-ruinas", "Las ruinas góticas del Convento do Carmo, sin techo", "Las ruinas del Carmo", None))}
<p class="remate">Un pozo, un palacio de cuento y un atardecer. Mañana, el mar: Cascais.</p>
"""


def cuerpo_cascais_2024():
    return f"""
<p>Penúltimo día. Hoy toca costa: Cascais, el antiguo pueblo de pescadores donde veraneaban los reyes de Portugal, a la salida del Tajo hacia el Atlántico.</p>

{trayecto(["Lisboa", "Cascais", "Lisboa"], 1, estoy=True)}

<h2>La Boca do Inferno</h2>
<p>Lo primero, la Boca do Inferno. Un acantilado de roca oscura que el mar ha ido mordiendo hasta abrir cuevas y un arco enorme. Hoy el agua está tranquila, turquesa, pero se ve por qué se llama así: los días de temporal, las olas entran en la cueva y salen disparadas.</p>
{foto("cascais-cuevas", "Acantilados de roca con cuevas en la base y el mar turquesa, en la Boca do Inferno", "La Boca do Inferno", ancha=True)}
{pareja(("cascais-boca-sentado", "Sentado en el muro de piedra del mirador, con los acantilados y una cueva detrás", "En el mirador", None), ("cascais-alberto", "Con Alberto sobre las rocas, con los acantilados detrás", "Alberto y yo", None))}
<p>Desde el mirador, la costa sigue hacia el oeste en acantilados rojizos, con un faro blanco en la punta.</p>
{foto("cascais-costa-faro", "La costa rocosa de Cascais con acantilados rojizos y un faro blanco a lo lejos", "Hacia el faro", ancha=True)}

<h2>El faro de rayas azules</h2>
<p>De vuelta hacia el pueblo, el faro de Santa Marta: una torre cuadrada de azulejos blancos y rayas azules, con la linterna roja arriba, sobre una calita donde la gente se baña entre las rocas.</p>
{pareja(("cascais-faro-arbol", "El faro de Santa Marta, a rayas azules, visto entre las ramas de un árbol sobre una cala", "Santa Marta", None), ("cascais-faro", "El faro de Santa Marta visto desde abajo, con su linterna roja", "Rayas azules", None))}
<p>Y no me resisto: al agua. Fría, transparente y en calma, perfecta para el calor de agosto.</p>
{foto("cascais-bano", "Bañándome en el agua verde y transparente de una cala de Cascais, junto a las rocas", "Al agua", vertical=True)}

<h2>El pueblo</h2>
<p>Terminamos en la playa del centro, llena de toallas y sombrillas, y en la plaza del ayuntamiento, con el suelo de ondas blancas y negras y la estatua de un rey en el medio.</p>
{pareja(("cascais-playa-yo", "Sentado en el muro del paseo sobre la playa de Cascais, con el puerto detrás", "La playa", None), ("cascais-plaza", "La plaza de Cascais con el suelo de ondas blancas y negras y una estatua en el centro", "La plaza", None))}
<p class="remate">Vuelta a Lisboa. Pero el día todavía no ha terminado.</p>
"""


def cuerpo_castelo_2024():
    return f"""
<p>Llegamos de Cascais con la tarde avanzada, y para la última tarde en Lisboa no queríamos otra cosa que ver la ciudad desde lo más alto: el Castelo de São Jorge.</p>

<h2>Subiendo por la Sé</h2>
<p>El camino pasa por delante de la Sé, la catedral que dos noches antes habíamos visto iluminada. De día es aún más fortaleza que iglesia: dos torres almenadas, un rosetón y los cables del tranvía cruzando por delante.</p>
{foto("castelo-se-dia", "La catedral de Lisboa, con sus dos torres almenadas, y los cables del tranvía cruzando el cielo", "La Sé, de día", vertical=True)}
<p>Arriba, la entrada al castillo: un puente de piedra sobre el foso y las murallas almenadas brillando con la luz de la tarde.</p>
{foto("castelo-entrada", "El puente de piedra y las murallas almenadas de la entrada del Castelo de São Jorge", "La entrada", vertical=True)}

<h2>Lisboa a los pies</h2>
<p>Y desde las murallas, lo que habíamos venido a buscar. Toda Lisboa: los tejados naranjas de la Baixa, la Praça do Comércio abierta al río, el Tajo lleno de veleros y, al fondo, el puente 25 de Abril y el Cristo Rei.</p>
{foto("castelo-panoramica", "Lisboa vista desde el castillo: tejados, la Praça do Comércio, el Tajo, el puente y el Cristo Rei", "Lisboa desde el castillo", ancha=True)}
{pareja(("castelo-yo-3", "Sentado en el muro del castillo, sonriendo, con Lisboa y el río detrás", "En el muro", None), ("castelo-espaldas", "De espaldas mirando la Baixa y el Tajo desde el castillo", "Mirando el río", None))}
<p>Las murallas se recorren por escaleras de piedra sin barandilla, y por una ventana gótica se ve un trozo de ciudad como si fuera un cuadro.</p>
{pareja(("castelo-ventana", "Una ventana gótica en la muralla del castillo que enmarca los tejados de Lisboa", "Una ventana", None), ("castelo-bandera", "La bandera de Portugal ondeando sobre las almenas del castillo", "La bandera", None))}

<h2>El sol cae</h2>
<p>Y entonces el sol empieza a bajar. Nos sentamos en las escaleras de la muralla, con decenas de personas haciendo lo mismo, y vemos cómo todo se vuelve naranja: los tejados, el río, el puente, que se queda en silueta.</p>
{foto("castelo-sube", "Subiendo las escaleras de la muralla con mochila, el sol bajando sobre los tejados de Lisboa", "La hora dorada", vertical=True)}
{pareja(("castelo-alberto", "Con Alberto en la muralla del castillo, el sol del atardecer detrás", "Alberto y yo", None), ("castelo-fotografo", "De espaldas haciendo una foto al sol poniéndose sobre Lisboa", "La foto", None))}
{foto("castelo-puente", "El puente 25 de Abril y las grúas del puerto en silueta, con el cielo naranja del atardecer", "El puente, al final", ancha=True)}
<p>De noche, para despedirnos, un bar de esos con escaleras estrechas y luz amarilla, y una copa de vino para brindar por el viaje.</p>
{foto("castelo-bar", "Bajando unas escaleras estrechas en un bar con luz cálida y una copa de vino en la mano", "La última copa", vertical=True)}
<p class="remate">Cinco días, una ciudad de cuestas y tres atardeceres. Lisboa no se ve: se sube.</p>
"""


def cuerpo_valladolid_2024():
    return f"""
<p>Hace tiempo que tenía pendiente visitar a mi hermano en Valladolid, donde vive ahora. Y el puente de diciembre era la excusa perfecta: tres días, tres ciudades castellanas. Empezamos por la suya.</p>

{trayecto(["Valladolid", "Salamanca", "León"], 0, estoy=True)}

<h2>Una fachada para mirar despacio</h2>
<p>La primera parada es la iglesia de San Pablo, con una de esas fachadas que obligan a parar: piedra labrada de arriba abajo, santos, escudos, arcos y encajes, todo en gótico de finales del siglo XV. Con el sol de invierno de cara, la piedra se pone dorada.</p>
{foto("2024-12-valladolid-san-pablo", "La fachada de piedra labrada de la iglesia de San Pablo, con el cielo azul", "San Pablo", vertical=True)}
{pareja(("2024-12-valladolid-san-pablo-yo", "Delante de la portada labrada de San Pablo, con abrigo marrón", "Frente a la portada", None), ("2024-12-valladolid-patio", "Caminando por un patio de columnas retorcidas y arcos de piedra", "Columnas retorcidas", None))}
<p>Al lado está el antiguo Colegio de San Gregorio, hoy museo de escultura, con un patio de columnas retorcidas que parece que se van a desenroscar.</p>

<h2>La Plaza Mayor encendida</h2>
<p>De noche, la Plaza Mayor se transforma. Un árbol de luces gigante, el ayuntamiento cubierto de lazos rojos y luces blancas, casetas de Navidad y la gente paseando con el frío en la cara. Diciembre de verdad.</p>
{foto("2024-12-valladolid-plaza-noche", "De noche en la Plaza Mayor, con el árbol de luces y el ayuntamiento iluminado", "La Plaza Mayor en Navidad", vertical=True)}
<p>Y para terminar, unas risas con amigos en un bar.</p>
{foto("2024-12-valladolid-amigos", "Selfie sonriendo con cuatro amigos en un bar", "La noche")}
<p class="remate">Primer día del puente. Mañana, Salamanca.</p>
"""


def cuerpo_salamanca_2024():
    return f"""
<p>Segundo día del puente. Mi hermano y yo cogemos el coche hacia el sur: Salamanca, la ciudad de la piedra que brilla.</p>

<h2>La Plaza Mayor</h2>
<p>Empezamos por la Plaza Mayor, que para muchos es la más bonita de España. Cuatro lados cerrados de arcos y balcones, piedra de color miel y, delante del ayuntamiento, un árbol de Navidad gigante con bolas doradas.</p>
{pareja(("2024-12-salamanca-plaza-arbol", "La Plaza Mayor de Salamanca con un árbol de Navidad gigante delante del ayuntamiento", "El árbol", None), ("2024-12-salamanca-plaza-yo", "De pie en la Plaza Mayor con abrigo marrón, con el ayuntamiento detrás", "En la plaza", None))}

<h2>Conchas y torres</h2>
<p>Bajando hacia las catedrales, dos edificios frente a frente: la Casa de las Conchas, con la fachada cubierta de conchas de piedra, y la Clerecía, con sus torres barrocas enormes. Dentro, un claustro de piedra dorada con un pozo en el centro, y un aula con el techo de yeso blanco labrado hasta el último rincón.</p>
{foto("2024-12-salamanca-clerecia", "La fachada de la Clerecía con sus torres barrocas y, a la derecha, la Casa de las Conchas", "La Clerecía y la Casa de las Conchas", vertical=True)}
{pareja(("2024-12-salamanca-patio-yo-2", "Junto al pozo de piedra del claustro de la Clerecía, con la fachada dorada detrás", "El claustro", None), ("2024-12-salamanca-aula-magna", "El techo de yeso blanco labrado de un aula, con pinturas y escudos", "Mirar hacia arriba", None))}
<p>Y lo mejor: subir a las torres. Arriba sopla el viento, pero la vista lo vale: los tejados rojos, las catedrales con su cúpula, los campanarios y, al fondo, el campo hasta el horizonte.</p>
{foto("2024-12-salamanca-catedral", "Las catedrales de Salamanca vistas desde lo alto de una torre", "Las catedrales desde arriba", vertical=True)}
{pareja(("2024-12-salamanca-hermano", "Con mi hermano en lo alto de una torre, con la catedral detrás", "Mi hermano y yo", None), ("2024-12-salamanca-san-esteban", "Vista desde la torre sobre los tejados de Salamanca, con el convento de San Esteban", "Tejados rojos", None))}

<h2>La Catedral Nueva</h2>
<p>Para terminar, dentro de la Catedral Nueva: bóvedas altísimas, nervios de piedra que se cruzan como estrellas y un órgano dorado colgado en la pared.</p>
{foto("2024-12-salamanca-catedral-dentro", "La nave de la Catedral Nueva de Salamanca, con bóvedas altas y un órgano dorado", "La Catedral Nueva", vertical=True)}
<p class="remate">Salamanca de día, con sol de invierno, es otra cosa. Mañana, la última: León.</p>
"""


def cuerpo_leon_2024():
    return f"""
<p>Último día del puente. Hoy, hacia el norte: León. Y en León hay una cosa que ver por encima de todas.</p>

<h2>La Pulchra Leonina</h2>
<p>La catedral. Gótica, de estilo francés, con dos torres y un rosetón enorme, y una fama muy concreta: tiene tanta vidriera que parece hecha más de luz que de piedra. Con la luz de la tarde, la fachada se pone naranja.</p>
{foto("2024-12-leon-catedral", "La fachada de la catedral de León, con su rosetón y la torre iluminada por el sol de la tarde", "La catedral de León", vertical=True)}
<p>Dentro se entiende todo. Las paredes casi desaparecen: son vidrieras de colores de arriba abajo, azules, rojas, verdes, con santos y escenas que el sol proyecta en las columnas. Y al fondo, el retablo mayor, dorado, con tablas pintadas.</p>
{foto("2024-12-leon-vidrieras", "El interior de la catedral de León, con las vidrieras de colores sobre el retablo mayor", "Una catedral de luz", vertical=True)}
{foto("2024-12-leon-retablo", "El retablo mayor de la catedral de León, dorado y con escenas pintadas", "El retablo")}

<h2>El claustro</h2>
<p>Salimos al claustro, tranquilo y silencioso, con arcos góticos y la catedral asomando por encima con su rosetón y sus pináculos.</p>
{pareja(("2024-12-leon-hermano", "Con mi hermano en el claustro, con el rosetón de la catedral detrás", "Mi hermano y yo", None), ("2024-12-leon-claustro", "El claustro de la catedral de León con arcos góticos y la torre al fondo", "El claustro", None))}

<h2>Gaudí en León</h2>
<p>Y antes de irnos, una sorpresa que no esperaba: la Casa Botines, un edificio de Gaudí. Nada que ver con el Gaudí de Barcelona: aquí es un palacio de piedra gris con torres puntiagudas en las esquinas, como un castillo del norte.</p>
{foto("2024-12-leon-botines", "La Casa Botines de Gaudí en León, de piedra gris con torres puntiagudas en las esquinas", "La Casa Botines", ancha=True)}
<p class="remate">Tres días, tres ciudades y un hermano al que no veía desde hacía tiempo. Los mejores puentes son estos.</p>
"""


CUERPOS_VIAJES.update({
    "lisboa-tranvias-amarillos-y-cuestas": cuerpo_lisboa1_2024,
    "lisboa-de-la-baixa-a-belem": cuerpo_lisboa2_2024,
    "sintra-pozos-tuneles-y-palacios": cuerpo_sintra_2024,
    "cascais-la-boca-del-infierno": cuerpo_cascais_2024,
    "lisboa-atardecer-en-el-castillo": cuerpo_castelo_2024,
    "valladolid-luces-de-navidad": cuerpo_valladolid_2024,
    "salamanca-piedra-dorada": cuerpo_salamanca_2024,
    "leon-la-catedral-de-luz": cuerpo_leon_2024,
})


def cuerpo_cracovia1_2025():
    return f"""
<p>Hay viajes que son míos y viajes que son de otro. Este es de mi padre. Lleva años diciéndome que quería ver Cracovia, y no es casualidad: los dos somos muy fans de la Segunda Guerra Mundial, de los libros, los documentales y las conversaciones que se alargan en la sobremesa. Así que aquí estamos, los dos, en Polonia.</p>
<p>Hoy toca día completo y lo hemos repartido en dos free tours: por la mañana, la ciudad vieja y el Wawel; por la tarde, el barrio judío y el gueto.</p>

<h2>Una torre al final de la calle</h2>
<p>Empezamos por la calle Floriańska, la que entraba a la ciudad desde la antigua puerta de la muralla. Al fondo, cerrando la calle, la torre de ladrillo de la basílica de Santa María, con su aguja verde y dorada.</p>
{foto("2025-04-09-cracovia-florianska", "La calle Floriańska llena de gente, con la torre de ladrillo de la basílica de Santa María al fondo", "La calle Floriańska", vertical=True)}

<h2>La plaza del mercado</h2>
<p>La calle desemboca en la Rynek Główny, la plaza del mercado, una de las plazas medievales más grandes de Europa. Terrazas con sombrillas blancas, edificios de colores y un sol de primavera que todavía no calienta mucho. Mi padre saca el móvil y se pone a hacer fotos como un turista más.</p>
{foto("2025-04-09-cracovia-plaza-padre", "Mi padre haciendo fotos en la plaza del mercado de Cracovia, con terrazas y un edificio rosa detrás", "Mi padre, fotógrafo", ancha=True)}
<p>En un lado de la plaza, la basílica de Santa María. Sus dos torres son distintas, y una de ellas estaba cubierta de andamios. La guía nos cuenta la leyenda: dos hermanos construyeron una torre cada uno, y el de la más baja, por envidia, mató al otro. Y nos cuenta también lo del trompetista: cada hora, desde la torre más alta, suena una melodía que se corta de golpe a la mitad, en recuerdo de un vigía al que una flecha alcanzó mientras tocaba la alarma.</p>
{foto("2025-04-09-cracovia-mariacki", "La basílica de Santa María, con una torre de ladrillo con aguja y la otra cubierta de andamios", "Santa María", vertical=True)}

<h2>El mercado de los paños</h2>
<p>En el centro de la plaza, la Sukiennice, la lonja de los paños: un edificio largo con soportales, donde hace siglos se vendían telas y hoy se venden ámbar, recuerdos y figuritas de madera. Fuera, un pintor enseña sus dibujos de la ciudad.</p>
{pareja(("2025-04-09-cracovia-sukiennice", "Los soportales de la lonja de los paños, con un puesto de dibujos de Cracovia delante", "Los soportales", None), ("2025-04-09-cracovia-sukiennice-dentro", "El pasillo interior de la lonja, lleno de puestos y lámparas de globo", "Dentro de la lonja", None))}
<p>Y en uno de los arcos, si sabes dónde mirar, cuelga un cuchillo oxidado. Dicen que es el que usó el hermano envidioso de las torres. Al lado, pintado en la bóveda, el escudo de la ciudad.</p>
{pareja(("2025-04-09-cracovia-cuchillo", "Un cuchillo oxidado colgado de una cadena en un arco de la lonja", "El cuchillo de la leyenda", None), ("2025-04-09-cracovia-escudo", "El escudo de Cracovia pintado en una bóveda, sobre un farol de hierro", "Kraków", None))}
<p>En la plaza hay más cosas: la estatua del poeta Adam Mickiewicz, punto de encuentro de media ciudad, y una enorme cabeza de bronce tumbada en el suelo, con los ojos vendados, del escultor Igor Mitoraj.</p>
{pareja(("2025-04-09-cracovia-mickiewicz", "El monumento a Adam Mickiewicz en la plaza del mercado", "Mickiewicz", None), ("2025-04-09-cracovia-cabeza", "Una gran cabeza de bronce tumbada sobre un pedestal, con la lonja de los paños detrás", "La cabeza de Mitoraj", None))}

<h2>La universidad de Copérnico</h2>
<p>Unas calles más allá, el Collegium Maius, el edificio más antiguo de la Universidad Jagellónica, que se fundó en el siglo XIV. Por aquí estudió Copérnico. El patio es de ladrillo rojo, con arcos góticos, un balcón de piedra y un reloj en la pared. Como profesor, me quedo un rato más de la cuenta.</p>
{foto("2025-04-09-cracovia-collegium", "El patio del Collegium Maius, de ladrillo rojo, con arcos góticos y un balcón de piedra", "El Collegium Maius", ancha=True)}
<p>Mi padre, mientras, aprovecha para descansar un rato en una de las mesitas de los soportales.</p>
{foto("2025-04-09-cracovia-padre", "Mi padre sentado con gafas de sol y gorro junto a una puerta antigua de hierro verde", "Un descanso", vertical=True)}

<h2>Camino del Wawel</h2>
<p>Bajamos hacia la colina del Wawel por los Planty, el parque que rodea la ciudad vieja donde antes estaba la muralla. Por el camino, un edificio de ladrillo rojo con torreta que parece un castillo, y un banco con dos señores de bronce charlando: son Banach y Nikodym, dos matemáticos que se conocieron, según cuentan, discutiendo de números en un banco de este parque.</p>
{pareja(("2025-04-09-cracovia-seminario", "Un edificio neogótico de ladrillo rojo con una torreta de cobre verde", "Ladrillo rojo", None), ("2025-04-09-cracovia-banco", "Dos estatuas de bronce de hombres sentados en un banco, conversando", "Los matemáticos", None))}

<h2>El Wawel</h2>
<p>Y arriba, el Wawel: el castillo y la catedral donde se coronaron y se enterraron los reyes de Polonia durante siglos. Desde abajo ya impone, con las torres verdes asomando por encima de la muralla de ladrillo.</p>
{foto("2025-04-09-cracovia-wawel-abajo", "La catedral del Wawel vista desde abajo, sobre la colina y la muralla de ladrillo", "La colina del Wawel", vertical=True)}
<p>La catedral es una mezcla de todo: torres de ladrillo, cúpulas negras, campanarios verdes y una capilla con la cúpula dorada, la de Segismundo, que brilla con el sol.</p>
{foto("2025-04-09-cracovia-wawel-catedral", "La catedral del Wawel con torres de ladrillo, cúpulas y la cúpula dorada de la capilla de Segismundo", "La catedral del Wawel", ancha=True)}
<p>Dentro del castillo, un patio renacentista de tres pisos de arcos y columnas. Y aquí la guía cuenta la parte que mi padre estaba esperando: durante la ocupación alemana, el Wawel fue la residencia de Hans Frank, el gobernador nazi de esta parte de Polonia. Los reyes en un piso, la guerra en otro. Mi padre escucha sin perder palabra.</p>
{pareja(("2025-04-09-cracovia-wawel-patio", "El patio renacentista del castillo del Wawel, con tres pisos de arcos", "El patio del castillo", None), ("2025-04-09-cracovia-wawel-edificio", "Un edificio de ladrillo con torre redonda en el recinto del Wawel, con césped delante", "El recinto", None))}
<p>Desde la muralla, el río Vístula, con barcos amarrados, un puente, una noria y un globo blanco al otro lado.</p>
{foto("2025-04-09-cracovia-vistula", "El río Vístula desde el Wawel, con un puente, barcos amarrados, una noria y un globo blanco", "El Vístula", ancha=True)}
<p class="remate">Una mañana de reyes, leyendas y una guerra que asoma en cada rincón. Y lo más duro está por llegar: por la tarde, el barrio judío y el gueto.</p>
"""


CUERPOS_VIAJES["cracovia-la-ciudad-de-los-reyes"] = cuerpo_cracovia1_2025


def cuerpo_cracovia2_2025():
    return f"""
<p>Después del Wawel bajamos hacia el sur. El cielo se ha cerrado de golpe, y el castillo, que por la mañana brillaba al sol, ahora se ve gris encima de su muralla de ladrillo.</p>
{foto("2025-04-09-cracovia-wawel-nubes", "El castillo del Wawel bajo un cielo nublado, sobre la muralla almenada de ladrillo rojo", "El Wawel, ya nublado", ancha=True)}

<h2>Una cruz con una palabra</h2>
<p>Al pie de la colina, junto a una iglesia pequeña de tejado rojo, hay una cruz de madera con una palabra que mi padre reconoce antes de que nadie diga nada: Katyn. En la primavera de 1940, la policía secreta soviética asesinó a unos veintidós mil polacos, la mayoría oficiales, en el bosque de Katyn y en otros lugares. Durante décadas, Moscú culpó a los alemanes, y hasta 1990 no reconoció la verdad. Por eso la cruz lleva esas dos fechas.</p>
{pareja(("2025-04-09-cracovia-katyn", "Una cruz de madera con la inscripción Katyn 1940-1990 junto a una iglesia de tejado rojo", "Katyn, 1940-1990", None), ("2025-04-09-cracovia-katyn-yo", "De pie en la plaza con abrigo oscuro, con la cruz de Katyn a un lado", "Un momento de pausa", None))}

<h2>Comida en Kazimierz</h2>
<p>Para comer cruzamos a Kazimierz, el antiguo barrio judío, y entramos en Starka, un restaurante con contraventanas rojas y una pizarra que anuncia los pierogi de la casa. Yo me pido una pechuga de pollo rellena con patata asada, puré de remolacha y zanahorias. Necesitábamos sentarnos un rato.</p>
{pareja(("2025-04-09-cracovia-starka", "La fachada del restaurante Starka, con contraventanas rojas y una pizarra con pierogi", "Starka", None), ("2025-04-09-cracovia-comida", "Un plato de pechuga de pollo rellena con patata asada, puré de remolacha y verduras", "La comida", None))}

<h2>El barrio judío</h2>
<p>Por la tarde, segundo free tour. Antes de la guerra vivían en Cracovia unos sesenta y cinco mil judíos, y Kazimierz era el corazón de esa vida: sinagogas, escuelas, tiendas y talleres. Hoy el barrio está lleno de bares y galerías, pero si te fijas, la historia sigue en cada fachada.</p>
{foto("2025-04-09-cracovia-joselewicza", "Una calle de Kazimierz con fachadas antiguas oscurecidas y un árbol en flor rosa", "Calles de Kazimierz", ancha=True)}
<p>La calle Szeroka es más una plaza alargada que una calle. En un lado, carteles de tiendas antiguas pintados sobre contraventanas de madera azul: una mercería, un ultramarinos, un carpintero, una sastrería. Al lado, terrazas y restaurantes de cocina judía.</p>
{pareja(("2025-04-09-cracovia-szeroka", "Carteles de tiendas antiguas sobre contraventanas de madera azul en la calle Szeroka", "Carteles de otra época", None), ("2025-04-09-cracovia-hamsa", "Un edificio de ladrillo y piedra con terrazas de sombrillas blancas en Szeroka", "La calle Szeroka", None))}
<p>En medio, un memorial: una roca bajo una cúpula de hierro con la estrella de David, en recuerdo de los sesenta y cinco mil judíos de Cracovia y alrededores asesinados por los nazis. Encima, montones de piedrecitas. La guía nos explica la tradición: en las tumbas judías no se dejan flores, se dejan piedras.</p>
{foto("2025-04-09-cracovia-nissenbaum", "Una roca con una placa en memoria de los judíos de Cracovia, bajo una cúpula de hierro con la estrella de David, con piedras encima", "Piedras en lugar de flores", vertical=True)}
<p>Mi padre se pone en la puerta de la sinagoga Remuh, una de las más antiguas de la ciudad. Detrás está su cementerio, con lápidas blancas entre la hierba y un árbol en flor.</p>
{pareja(("2025-04-09-cracovia-padre-remuh", "Mi padre con gafas de sol y gorro en la entrada de la sinagoga Remuh", "Mi padre, en la Remuh", None), ("2025-04-09-cracovia-cementerio", "El viejo cementerio judío con lápidas blancas entre la hierba y un árbol en flor", "El cementerio", None))}
<p>Junto al muro, en un banco de bronce, está sentado Jan Karski, con la mano en la barbilla. Fue un correo de la resistencia polaca que entró a escondidas en el gueto de Varsovia y viajó a Londres y Washington para contar a los aliados lo que estaba pasando con los judíos. Le escucharon, pero casi nadie le creyó.</p>
{foto("2025-04-09-cracovia-karski", "La estatua de bronce de Jan Karski sentado en un banco, pensativo, junto a un muro", "Jan Karski", ancha=True)}

<h2>Un patio de película</h2>
<p>Luego, un patio escondido entre dos calles, con balcones corridos, guirnaldas de bombillas y una escalera de cemento. Según nos cuenta la guía, aquí rodó Spielberg escenas de <em>La lista de Schindler</em>. Para mi padre y para mí, que la hemos visto no sé cuántas veces, esto es como pisar un plató. Foto obligatoria en la escalera, primero yo y luego él.</p>
{foto("2025-04-09-cracovia-patio", "Un pasaje de Kazimierz con balcones corridos y un arco, lleno de turistas y galerías", "El patio", ancha=True)}
{pareja(("2025-04-09-cracovia-escalera-yo", "De pie junto a una escalera de cemento con barandilla de hierro en el patio", "Yo, en la escalera", None), ("2025-04-09-cracovia-escalera-padre", "Mi padre apoyado en la barandilla de la misma escalera", "Mi padre, en la escalera", None))}
{foto("2025-04-09-cracovia-corpus-christi", "La basílica gótica del Corpus Christi, de ladrillo rojo, en Kazimierz", "Corpus Christi", vertical=True)}

<h2>Al otro lado del río</h2>
<p>Para llegar al gueto hay que cruzar el Vístula. Lo hacemos por una pasarela con figuras de acróbatas de bronce colgadas de los cables, como si hicieran equilibrios sobre el agua. Al otro lado está Podgórze. En marzo de 1941, los nazis encerraron aquí a los judíos de Cracovia, en unas pocas manzanas rodeadas por un muro.</p>
{pareja(("2025-04-09-cracovia-pasarela", "Figuras de acróbatas de bronce colgadas de los cables de una pasarela sobre el Vístula", "Los acróbatas", None), ("2025-04-09-cracovia-vistula-nubes", "El Vístula desde la pasarela, con barcos amarrados y un puente al fondo bajo el cielo gris", "El Vístula", None))}
<p>Las calles del gueto siguen ahí, con fachadas desconchadas y ladrillo a la vista.</p>
{foto("2025-04-09-cracovia-jozefinska", "Un edificio antiguo con la fachada desconchada en la esquina de las calles Józefińska y Krakusa, junto a un mural", "Calles del gueto", ancha=True)}

<h2>Las sillas vacías</h2>
<p>Y el final del tour: la plaza de los Héroes del Gueto. Una plaza abierta y gris, llena de sillas de bronce vacías, separadas unas de otras. Aquí reunían a la gente antes de deportarla, y cuando liquidaron el gueto, en marzo de 1943, la plaza se quedó llena de muebles y maletas que nadie volvió a recoger. Las sillas son eso: los que no volvieron.</p>
{foto("2025-04-09-cracovia-sillas", "Sillas de bronce vacías repartidas por la plaza de los Héroes del Gueto", "Plaza de los Héroes del Gueto", ancha=True)}
<p>Nos hacemos una foto los dos, uno a cada lado de una silla. Sobre el asiento, alguien ha dejado piedras y unas flores.</p>
{foto("2025-04-09-cracovia-sillas-padre", "Mi padre y yo, uno a cada lado de una silla de bronce con piedras y flores sobre el asiento", "Mi padre y yo", vertical=True)}
<p class="remate">Mi padre llevaba años leyendo sobre todo esto. Hoy lo hemos caminado juntos, calle a calle. Hay cosas que se entienden de otra manera cuando las pisas. Mañana, Auschwitz.</p>
"""


CUERPOS_VIAJES["cracovia-kazimierz-y-el-gueto"] = cuerpo_cracovia2_2025


def cuerpo_auschwitz_2025():
    return f"""
<p>Hoy es el día que mi padre llevaba años esperando. No es un día para disfrutar, y los dos lo sabemos. Pero es el que le da sentido a todo el viaje.</p>
<p>Salimos temprano en el coche de alquiler que recogimos en el aeropuerto al llegar, y en algo más de una hora estamos en Oświęcim, el pueblo al que los alemanes le cambiaron el nombre por otro que hoy conoce todo el mundo: Auschwitz. Entramos con un grupo y un guía, cada uno con su auricular colgado del cuello.</p>

{trayecto(["Cracovia", "Auschwitz", "Birkenau", "Cracovia"], 1, estoy=True)}

<h2>Arbeit macht frei</h2>
<p>La entrada es la que has visto mil veces en fotos y documentales: una verja de hierro y, encima, las letras curvadas que dicen <em>Arbeit macht frei</em>, «el trabajo os hará libres». Pasar por debajo no se parece a nada. Hay sol, hay árboles, hay gente. Y aun así se te encoge algo dentro.</p>
{foto("2025-04-10-auschwitz-arbeit", "La puerta de Auschwitz con el letrero de hierro Arbeit macht frei, un árbol sin hojas y gente entrando", "Arbeit macht frei", vertical=True)}

<h2>Bloques de ladrillo</h2>
<p>Lo primero que sorprende es lo normal que parece. Calles rectas, árboles, edificios de ladrillo de dos plantas con su número junto a la puerta. Eran cuarteles del ejército polaco antes de la guerra. En 1940 los alemanes los convirtieron en campo de concentración, y hoy muchos de esos bloques son el museo.</p>
{pareja(("2025-04-10-auschwitz-bloque-14", "El bloque 14 de Auschwitz, de ladrillo rojo, entre árboles sin hojas", "El bloque 14", None), ("2025-04-10-auschwitz-padre-bloque", "Mi padre de espaldas, con auricular, delante de un bloque de ladrillo con un panel informativo", "Mi padre, escuchando", None))}

<h2>Lo que dejaron</h2>
<p>Dentro de los bloques está lo más difícil. Una foto enorme de 1944: mujeres y niños con la estrella amarilla, recién bajados del tren, esperando la selección. Y una maqueta blanca de uno de los crematorios de Birkenau, con cientos de figuritas que bajan a una sala de la que no salieron.</p>
{foto("2025-04-10-auschwitz-foto-seleccion", "Visitantes delante de una gran fotografía en blanco y negro de mujeres y niños con la estrella amarilla, esperando la selección en 1944", "Preparados para la selección, 1944", ancha=True)}
{foto("2025-04-10-auschwitz-maqueta", "Maqueta blanca de un crematorio de Birkenau, cortada para ver las salas interiores", "La maqueta del crematorio", ancha=True)}
<p>Después vienen las vitrinas. Latas vacías de Zyklon B, el gas que usaban en las cámaras. Montañas de maletas, muchas con el nombre y la dirección escritos a mano por sus dueños, que creían que las iban a recuperar. Prótesis, muletas, aparatos ortopédicos. Ollas, tazas y cacerolas de esmalte azul y blanco: la gente se llevó lo necesario para empezar una vida en otro sitio.</p>
{pareja(("2025-04-10-auschwitz-latas", "Una vitrina llena de latas vacías y oxidadas de Zyklon B", "Zyklon B", None), ("2025-04-10-auschwitz-maletas", "Una montaña de maletas de cuero y cestas de mimbre, algunas con nombres escritos a mano", "Las maletas", None))}
{pareja(("2025-04-10-auschwitz-protesis", "Una vitrina llena de prótesis, muletas y aparatos ortopédicos", "Prótesis y muletas", None), ("2025-04-10-auschwitz-cacharros", "Una sala llena de ollas, tazas y cacerolas de esmalte de colores", "Ollas y tazas", None))}

<h2>Caras</h2>
<p>En los pasillos de otro bloque, las paredes están llenas de fotos de prisioneros, de frente, con el uniforme de rayas. Debajo de cada una, un nombre, un número, la fecha en que llegaron y la fecha en que murieron. Muchas veces entre una y otra no hay ni dos meses. Mi padre camina despacio, mirándolas una a una.</p>
{foto("2025-04-10-auschwitz-pasillo-padre", "Mi padre de espaldas en un pasillo con las paredes llenas de fotografías de prisioneros", "El pasillo de las fotos", vertical=True)}
{foto("2025-04-10-auschwitz-retratos", "Fotografías de mujeres prisioneras con el uniforme de rayas, con su nombre, número y fechas debajo", "Nombres y números", ancha=True)}

<h2>Cómo vivían</h2>
<p>Hay salas que enseñan cómo dormían: primero en jergones de paja tirados en el suelo, uno pegado a otro; después en literas de madera de tres pisos. Y los lavabos, unas pilas alargadas con la pintura cayéndose de las paredes.</p>
{foto("2025-04-10-auschwitz-literas", "Literas de madera de tres pisos con mantas grises, junto a una ventana", "Las literas", ancha=True)}
{pareja(("2025-04-10-auschwitz-jergones", "Jergones de paja en el suelo, bajo un dibujo de un guardia golpeando a prisioneros", "Jergones de paja", None), ("2025-04-10-auschwitz-lavabos", "Una sala de lavabos con pilas alargadas y las paredes desconchadas", "Los lavabos", None))}

<h2>El muro de la muerte</h2>
<p>Entre los bloques 10 y 11 hay un patio cerrado. En el bloque 10 hacían experimentos médicos con prisioneros, sobre todo con mujeres. El bloque 11 era la cárcel del campo. Dentro hay una sala con una mesa larga y unas sillas: ahí se reunía el tribunal de la Gestapo, que en unos minutos dictaba sentencia. Casi siempre, la misma.</p>
{pareja(("2025-04-10-auschwitz-bloque-10", "La puerta de hierro oxidada del bloque 10, con escalones de ladrillo", "El bloque 10", None), ("2025-04-10-auschwitz-tribunal", "La sala del tribunal de la Gestapo, con una mesa larga cubierta con un mantel y sillas de madera", "El tribunal", None))}
<p>La sentencia se cumplía en el patio, contra el muro del fondo. Hoy hay una pared de bloques grises con coronas de flores, velas y lazos con los colores de Polonia. Mi padre se queda a un lado, con las manos a la espalda, en silencio.</p>
{foto("2025-04-10-auschwitz-muro-padre", "El muro de la muerte con flores y velas al pie y mi padre de pie a un lado, con las manos a la espalda", "El muro de la muerte", ancha=True)}

<h2>Las alambradas</h2>
<p>El campo está rodeado por una doble alambrada de espino sobre postes de hormigón curvados, que entonces estaba electrificada, y por torres de vigilancia de madera. Hay un cartel con una calavera: <em>Halt! Stój!</em> En la plaza de recuento, una caseta de madera donde el SS que pasaba lista se resguardaba de la lluvia mientras los prisioneros esperaban horas fuera.</p>
{pareja(("2025-04-10-auschwitz-muro-halt", "Un muro de hormigón con alambradas y un cartel con una calavera que dice Halt Stój", "Halt!", None), ("2025-04-10-auschwitz-caseta", "La caseta de madera del SS encargado del recuento, delante de un bloque de ladrillo", "La caseta del recuento", None))}
{foto("2025-04-10-auschwitz-pasillo", "Un pasillo de adoquines entre bloques, con la doble alambrada y una torre de vigilancia al fondo", "Entre alambradas", ancha=True)}
<p>Caminamos por el pasillo de piedras entre las dos alambradas, primero yo y luego él, hacia la torre del fondo. No hace falta decir nada.</p>
{pareja(("2025-04-10-auschwitz-yo-espaldas", "De espaldas con mochila, caminando por el pasillo de piedras entre alambradas hacia una torre", "Hacia la torre", None), ("2025-04-10-auschwitz-padre-espaldas", "Mi padre de espaldas, caminando por el mismo pasillo de alambradas", "Mi padre, detrás", None))}
{pareja(("2025-04-10-auschwitz-yo-frente", "De frente con las manos en los bolsillos, en el pasillo de alambradas", "Yo", None), ("2025-04-10-auschwitz-padre-frente", "Mi padre caminando de frente por el pasillo de alambradas", "Mi padre", None))}
{pareja(("2025-04-10-auschwitz-torre-yo", "De pie junto a un árbol, con una torre de vigilancia y el muro detrás", "La torre", None), ("2025-04-10-auschwitz-torre-padre", "Mi padre junto al mismo árbol, con la torre de vigilancia detrás", "Mi padre, en el mismo sitio", None))}

<h2>La cámara de gas</h2>
<p>Al final de la visita, un edificio bajo, medio enterrado bajo un montículo de hierba, con una chimenea de ladrillo. Es el crematorio I, el único que queda en pie en el campo principal. Dentro, una sala de techo bajo con las paredes manchadas. Era la cámara de gas. El grupo entero entra sin decir una palabra. Después, los hornos, con las puertas de hierro abiertas, y una vagoneta sobre raíles.</p>
{pareja(("2025-04-10-auschwitz-chimenea", "La chimenea de ladrillo del crematorio I entre las ramas de un árbol, sobre un montículo de hierba", "La chimenea", None), ("2025-04-10-auschwitz-camara", "La cámara de gas del crematorio I, con el techo bajo y las paredes manchadas, y visitantes en silencio", "La cámara de gas", None))}
{pareja(("2025-04-10-auschwitz-hornos", "Dos hornos crematorios de hierro con las puertas abiertas en una pared de ladrillo", "Los hornos", None), ("2025-04-10-auschwitz-carro", "Una vagoneta de hierro sobre raíles en la sala de los hornos", "La vagoneta", None))}

<p class="remate">Salimos del crematorio al sol, sin decir nada. Y todavía nos queda lo más grande: Birkenau.</p>
"""


CUERPOS_VIAJES["auschwitz-birkenau-con-mi-padre"] = cuerpo_auschwitz_2025


def cuerpo_birkenau_2025():
    return f"""
<p>De Auschwitz a Birkenau hay unos tres kilómetros. Los hacemos en el coche, casi sin hablar.</p>

{trayecto(["Cracovia", "Auschwitz", "Birkenau", "Cracovia"], 2, estoy=True)}

<h2>La puerta</h2>
<p>Si Auschwitz impresiona por lo concreto, Birkenau impresiona por el tamaño. Una llanura enorme, cercada por postes de hormigón y alambre de espino hasta donde alcanza la vista. Y en el centro, la puerta: un edificio largo de ladrillo con una torre en medio, y debajo de la torre, un arco por el que los trenes entraban directamente en el campo.</p>
{foto("2025-04-10-birkenau-puerta-lejos", "El edificio de ladrillo de la puerta de Birkenau con su torre central, visto de lejos junto a las vías y un camino con visitantes", "La puerta de Birkenau", vertical=True)}
{foto("2025-04-10-birkenau-vias", "Las vías del tren de Birkenau entrando hacia la puerta de ladrillo con su torre, con grupos de visitantes caminando al lado", "Las vías", ancha=True)}
<p>Las vías siguen hacia dentro, hasta la rampa donde se hacía la selección. A un lado, los que iban a trabajar. Al otro, la mayoría, directamente a las cámaras de gas. De más de un millón de personas que murieron en Auschwitz, casi todas judías, la gran mayoría murió aquí.</p>

<h2>Un vagón</h2>
<p>Sobre las vías hay un vagón de mercancías de madera, pintado de rojo, con una garita en un extremo para el guardafrenos. Es uno de los que se usaban en las deportaciones. Dentro metían a decenas de personas durante días, sin agua y casi sin aire. Mi padre se acerca, se agarra a la escalerilla y se queda mirándolo.</p>
{pareja(("2025-04-10-birkenau-vagon", "Un vagón de mercancías de madera rojo sobre las vías, con las alambradas de Birkenau al fondo", "El vagón", None), ("2025-04-10-birkenau-vagon-garita", "El vagón de madera visto de lado, con la garita del guardafrenos en un extremo", "La garita", None))}
{foto("2025-04-10-birkenau-vagon-padre", "Mi padre junto al vagón de madera, agarrado a la escalerilla, con las alambradas detrás", "Mi padre, junto al vagón", ancha=True)}

<h2>Barracones</h2>
<p>A los lados, filas de barracones de ladrillo y torres de vigilancia de madera. De muchos otros barracones solo quedan las chimeneas, plantadas en la hierba como lápidas.</p>
{foto("2025-04-10-birkenau-torre-barracones", "Una torre de vigilancia de madera junto a la alambrada, con barracones de ladrillo detrás", "Torres y barracones", ancha=True)}
<p>Entramos en uno. Literas de madera de tres pisos, tablones sin colchón, y en cada piso dormían varias personas. En otro, las letrinas: un banco de hormigón larguísimo lleno de agujeros, uno al lado del otro.</p>
{pareja(("2025-04-10-birkenau-literas", "Literas de madera de tres pisos dentro de un barracón de Birkenau", "Las literas", None), ("2025-04-10-birkenau-letrinas", "Un banco largo de hormigón con agujeros redondos dentro de un barracón de madera", "Las letrinas", None))}

<h2>El monumento</h2>
<p>Al fondo del campo, junto a las ruinas de los crematorios que los alemanes volaron antes de huir, está el monumento a las víctimas: bloques de piedra oscura amontonados y, delante, una fila de placas con el mismo texto en muchos idiomas.</p>
{foto("2025-04-10-birkenau-monumento", "El monumento de Birkenau, con bloques de piedra oscura y una fila de placas en distintos idiomas sobre el empedrado", "El monumento", ancha=True)}
<p>Una de las placas nos para en seco. Está en judeoespañol, la lengua de los judíos sefardíes, descendientes de los que fueron expulsados de España en 1492. La leemos en voz alta y se entiende casi todo. Habla de millón y medio de hombres, mujeres y niños, casi todos judíos, y pide que este lugar sea para siempre «un grito de dezespero».</p>
{foto("2025-04-10-birkenau-placa-ladino", "Una placa de bronce con el texto del monumento de Birkenau escrito en judeoespañol", "En judeoespañol", ancha=True)}

<h2>En las vías</h2>
<p>Antes de irnos, nos ponemos en medio de las vías, con la puerta detrás. Primero yo, luego él, luego los dos juntos. No son fotos de turista. Son fotos para acordarnos.</p>
{pareja(("2025-04-10-birkenau-yo-vias", "De pie con abrigo negro en medio de las vías de Birkenau, con la puerta al fondo", "Yo", None), ("2025-04-10-auschwitz-birkenau-padre", "Mi padre de pie en medio de las vías, con la puerta de Birkenau al fondo", "Mi padre", None))}
{pareja(("2025-04-10-birkenau-yo-espaldas", "De espaldas caminando por las vías hacia la puerta de Birkenau", "Hacia la puerta", None), ("2025-04-10-birkenau-padre-capucha", "Mi padre con la capucha puesta y gafas de sol, de pie en las vías delante de la torre", "Con la capucha puesta", None))}
{foto("2025-04-10-birkenau-juntos", "Mi padre y yo juntos en medio de las vías, con la torre de la puerta de Birkenau detrás", "Los dos", ancha=True)}

<h2>De vuelta a la plaza</h2>
<p>De camino paramos a comer algo: escalope empanado, patatas asadas con crema de cebollino y lombarda. Lo justo para recuperar fuerzas.</p>
{foto("2025-04-10-birkenau-comida", "Un plato con escalope empanado, patatas asadas con crema y un cuenco de lombarda", "Para recuperar fuerzas", vertical=True)}
<p>Por la tarde, de vuelta en Cracovia, necesitamos otra cosa: luz, gente, ruido. Volvemos a la plaza del mercado y aprovechamos para hacer unas compras. Mi padre se pone delante de Santa María, con su torre todavía entre andamios, y luego en medio de la plaza, con la lonja de los paños a un lado.</p>
{pareja(("2025-04-10-cracovia-padre-mariacki", "Mi padre delante de la basílica de Santa María, con una torre entre andamios", "Delante de Santa María", None), ("2025-04-10-cracovia-padre-plaza", "Mi padre en medio de la plaza del mercado, con la lonja de los paños a la derecha", "En la plaza", None))}
<p>Dentro de la lonja, los puestos de recuerdos a los dos lados y, colgando del techo entre las lámparas de globo, coronas de flores amarillas: se acerca la Pascua.</p>
{foto("2025-04-10-cracovia-lonja", "El pasillo interior de la lonja de los paños con puestos a los lados y coronas de flores colgando del techo", "La lonja, en primavera", vertical=True)}
{pareja(("2025-04-10-cracovia-yo-mickiewicz", "De pie en la plaza del mercado con abrigo, con la estatua de Mickiewicz detrás", "Con Mickiewicz", None), ("2025-04-10-cracovia-yo-plaza", "Sonriendo en la plaza del mercado al atardecer, con edificios de colores detrás", "Al atardecer", None))}
<p>Ya de noche, en el pórtico de una iglesia, un calvario de madera iluminado: tres cruces sobre un cielo pintado. Nos quedamos un rato delante, sin decir nada. Ha sido un día muy largo.</p>
{foto("2025-04-10-cracovia-calvario", "Un calvario de madera con tres cruces sobre un fondo de cielo pintado, iluminado de noche", "El calvario", vertical=True)}
<p class="remate">Hoy hemos visto lo peor de lo que es capaz el ser humano. Y aun así, al final del día, mi padre y yo seguimos aquí, juntos, en una plaza llena de vida. Mañana, el último día.</p>
"""


def cuerpo_plaszow_2025():
    return f"""
<p>Último día. Por la tarde tenemos que devolver el coche en el aeropuerto y volver a casa, pero antes nos quedan dos visitas que mi padre tenía apuntadas desde hace tiempo. Las dos tienen que ver con la misma historia: la de <em>La lista de Schindler</em>.</p>

<h2>Un campo que ya no está</h2>
<p>La primera es Płaszów, al sur de la ciudad. Aquí estuvo el campo que dirigía Amon Göth, el comandante al que en la película interpreta Ralph Fiennes. Lo levantaron en 1942 encima de dos cementerios judíos, y por aquí pasaron decenas de miles de personas. Hoy casi no queda nada: una colina verde, árboles y gente paseando al perro. Hace falta saber dónde estás para entender lo que pisas.</p>
<p>Uno de los pocos edificios que siguen en pie es la llamada Casa Gris, de dos plantas y esquinas de piedra, que usaban las SS. Hoy está vacía, con la fachada desconchada y un baño portátil junto a la pared.</p>
{foto("2025-04-11-plaszow-casa-gris", "Una casa de dos plantas con la fachada desconchada, esquinas de piedra y tejado metálico oxidado, rodeada de hierba", "La Casa Gris", ancha=True)}

<h2>Lápidas</h2>
<p>Bajo la hierba estaban los cementerios. Los alemanes arrancaron las lápidas y las usaron para pavimentar los caminos del campo. Hoy hay una en pie, negra y nueva: la de Sara Schenirer, la mujer que fundó las escuelas Beit Yaakov para niñas judías. Murió en 1935, antes de la guerra, y su tumba se perdió con todas las demás. Encima, otra vez, piedrecitas.</p>
{foto("2025-04-11-plaszow-schenirer", "La lápida negra de Sara Schenirer sobre un empedrado, con piedrecitas encima y al pie, y la hierba del campo detrás", "Sara Schenirer", vertical=True)}
<p>Un poco más allá, bloques enormes de hormigón tirados en la hierba, cubiertos de musgo, como si un edificio se hubiera desplomado de golpe. Nos ponemos al lado, primero él y luego yo.</p>
{foto("2025-04-11-plaszow-ruinas", "Grandes bloques de hormigón rotos y cubiertos de musgo sobre la hierba, con árboles en flor alrededor", "Las ruinas", ancha=True)}
{pareja(("2025-04-11-plaszow-padre-ruinas", "Mi padre con gafas de sol apoyado en un bloque de hormigón, entre las ruinas", "Mi padre", None), ("2025-04-11-plaszow-yo-ruinas", "De pie con abrigo entre los bloques de hormigón, con un trozo de muro en vertical detrás", "Yo", None))}

<h2>La cruz y la colina</h2>
<p>En otra parte del campo, una cruz de madera alta con una corona de espinas de hierro. La placa, en polaco, dice que se levantó en recuerdo de cientos de polacos asesinados en esta colina por el ocupante alemán.</p>
{foto("2025-04-11-plaszow-cruz", "Una cruz de madera alta con una corona de espinas de hierro y una placa en polaco al pie, entre dos arbustos", "La cruz", vertical=True)}
<p>Desde arriba, la explanada: hierba y unos caminos blancos que dibujan rectángulos en el suelo. Bajamos despacio por una escalera de hormigón larguísima.</p>
{pareja(("2025-04-11-plaszow-explanada", "Una explanada verde con caminos blancos que forman rectángulos, bajo un cielo gris", "La explanada", None), ("2025-04-11-plaszow-escalera", "Una escalera larga de hormigón que baja por la colina entre arbustos", "Bajando", None))}
<p class="remate">Płaszów no tiene vitrinas ni salas de museo. Es solo una colina con hierba. Y quizá por eso impresiona tanto. Ahora, la fábrica.</p>
"""


def cuerpo_schindler_2025():
    return f"""
<p>De Płaszów a la fábrica de Schindler hay unos minutos en coche. Está en la calle Lipowa, al otro lado del río desde <a href="/experiencias/cracovia-kazimierz-y-el-gueto/">Kazimierz</a>. Aquí tenía Oskar Schindler su fábrica de cacharros esmaltados, y hoy el edificio es un museo sobre Cracovia durante la ocupación nazi.</p>

<h2>La ciudad ocupada</h2>
<p>El museo no cuenta solo la historia de Schindler, sino la de toda la ciudad. Se empieza por un pasillo estrecho de adoquines con las paredes empapeladas de bandos y decretos en alemán y en polaco y, al fondo, una bandera nazi enorme. Mi padre se para y lee los carteles uno a uno.</p>
{foto("2025-04-11-schindler-padre-carteles", "Mi padre de espaldas en un pasillo con las paredes cubiertas de bandos y una bandera nazi al fondo", "Bandos y decretos", vertical=True)}
<p>Una vitrina habla de la universidad, la misma cuyo <a href="/experiencias/cracovia-la-ciudad-de-los-reyes/">patio</a> vimos el primer día. Allí está la frase de Hans Frank: a los polacos solo había que dejarles estudiar lo justo para que entendieran que, como nación, no tenían futuro. El 6 de noviembre de 1939 los alemanes convocaron a los profesores a una conferencia y los detuvieron allí mismo. Más de ciento ochenta acabaron en el campo de Sachsenhausen.</p>
{foto("2025-04-11-schindler-universidad", "Una vitrina de la Universidad Jagellónica con documentos de 1939 y una cita de Hans Frank", "La universidad", vertical=True)}
{pareja(("2025-04-11-schindler-atril", "Un atril de madera con una gorra de oficial de las SS encima", "El atril", None), ("2025-04-11-schindler-pupitres", "Pupitres escolares de madera vieja con dos carteras de cuero encima", "Pupitres vacíos", None))}

<h2>Prohibido a los judíos</h2>
<p>Después, la calle. Un tranvía azul y blanco, el número 77, con un conductor de cera y el destino «Salvator». En la puerta, una placa esmaltada en alemán y en polaco prohíbe a los judíos subir. Más allá, la estación, «Krakau Hbf.», con su escalera bajando a los andenes.</p>
{pareja(("2025-04-11-schindler-tranvia", "La parte delantera de un tranvía azul y blanco con el número 77 y un conductor de cera dentro", "El tranvía 77", None), ("2025-04-11-schindler-cartel-tranvia", "Una placa esmaltada que prohíbe a los judíos usar el tranvía, en alemán y en polaco", "Prohibido a los judíos", None))}
{foto("2025-04-11-schindler-estacion", "Un cartel de Krakau Hbf colgado sobre una escalera que baja, con una barandilla de hierro", "Krakau Hbf.", vertical=True)}

<h2>La escalera de las calles</h2>
<p>Una escalera sube entre placas esmaltadas con nombres de calles de Cracovia, y al fondo se proyectan imágenes antiguas de la ciudad. Nos hacemos una foto cada uno.</p>
{pareja(("2025-04-11-schindler-yo-escalera", "De pie en una escalera con placas de nombres de calles en la pared y una película antigua proyectada al fondo", "Yo", None), ("2025-04-11-schindler-padre-escalera", "Mi padre bajando la misma escalera, agarrado a la barandilla", "Mi padre", None))}
<p>En otra sala, montones de objetos: relojes de pie, candelabros, menorás, cubiertos de plata, alfombras y marcos dorados. Todo lo que se quedaron de los judíos de Cracovia.</p>
{foto("2025-04-11-schindler-objetos", "Una vitrina llena de relojes de pie, candelabros, menorás, cubiertos de plata, alfombras y marcos dorados", "Lo que se quedaron", vertical=True)}

<h2>El despacho de Schindler</h2>
<p>Y por fin, lo que mi padre estaba esperando. Una oficina con una máquina de escribir, un teléfono negro y un perchero con sombreros y una gabardina. Un panel explica que la fábrica acabó siendo un subcampo de Płaszów: los trabajadores judíos de Schindler dormían aquí dentro, lejos de Göth. Nos ponemos al lado, primero él y luego yo.</p>
{pareja(("2025-04-11-schindler-padre-oficina", "Mi padre junto a un escritorio con una máquina de escribir antigua y un perchero con sombreros", "Mi padre, en la oficina", None), ("2025-04-11-schindler-yo-oficina", "De pie con chaleco junto al mismo escritorio con la máquina de escribir", "Yo, en el mismo sitio", None))}
<p>Al lado, el despacho del propio Schindler: un escritorio grande de roble, un teléfono antiguo, una lámpara y, detrás, un mapa de Europa que ocupa toda la pared. En 1944 Schindler se llevó a sus trabajadores a otra fábrica, en Checoslovaquia, y gracias a eso sobrevivieron más de mil personas.</p>
{foto("2025-04-11-schindler-despacho", "El escritorio de roble de Schindler con un teléfono antiguo y una lámpara, delante de un gran mapa de Europa", "El despacho", vertical=True)}
<p>Casi al final, una puerta de madera con alambre de espino, como la de un campo, delante de una foto gigante de gente caminando.</p>
{foto("2025-04-11-schindler-puerta-alambre", "Una puerta de madera con alambre de espino sobre un suelo de grava, con una foto antigua de personas al fondo", "La puerta", vertical=True)}

<h2>Vuelta a casa</h2>
<p>Salimos y vamos directos al aeropuerto a devolver el coche. En el avión, mi padre mira por la ventanilla y casi no habla. Yo tampoco.</p>
<p class="remate">Mi padre llevaba años con este viaje en la cabeza. Cuatro días, tres campos, una fábrica y muchas horas de silencio compartido. No es el viaje más alegre que he hecho. Pero es uno de los que más voy a recordar.</p>
"""


CUERPOS_VIAJES.update({
    "birkenau-las-vias-del-final": cuerpo_birkenau_2025,
    "plaszow-la-colina-del-campo": cuerpo_plaszow_2025,
    "cracovia-la-fabrica-de-schindler": cuerpo_schindler_2025,
})


def cuerpo_barcelona_2025():
    return f"""
<p>Dentro de una semana empieza uno de los capítulos más importantes del doctorado: una estancia internacional en la Universidad Bocconi, en Milán, hasta Navidad. Casi cuatro meses fuera. Y en lugar de llegar directamente, he decidido hacerlo despacio y con mi coche, desde Navarra, bordeando el Mediterráneo: siete días, siete paradas y la Costa Azul por medio.</p>

{trayecto(["Navarra", "Barcelona", "Montpellier", "Marsella", "Saint-Tropez", "Niza", "Mónaco", "Génova", "Milán"], 1, estoy=True)}

<p>Primera parada, Barcelona.</p>

<h2>Antes de nada, comer</h2>
<p>Empiezo por lo importante: un brunch de los que se fotografían antes de tocarlos. Pan tostado de masa madre, jamón, queso fundido, dos huevos escalfados, una salsa anaranjada con cilantro y, alrededor, un círculo de salsa roja con cacahuetes tostados. Una mezcla rara que funciona.</p>
{foto("2025-08-25-barcelona-brunch", "Un plato con pan tostado, jamón, queso fundido, dos huevos escalfados, salsa con cilantro y un círculo de salsa roja con cacahuetes", "Para coger fuerzas", vertical=True)}

<h2>La casa de los huesos</h2>
<p>Al caer la noche, paseo de Gràcia arriba, me planto delante de la Casa Batlló. De noche es todavía más rara que de día: la fachada brilla como escamas, los balcones parecen calaveras o máscaras de carnaval, las columnas de la planta noble tienen forma de hueso y el tejado se curva como el lomo de un dragón. Gaudí la reformó a principios del siglo XX y dicen que cuenta la leyenda de Sant Jordi. Detrás de las vidrieras de colores se ve a gente dentro, de visita nocturna.</p>
{foto("2025-08-25-barcelona-batllo", "La fachada de la Casa Batlló iluminada de noche, con balcones en forma de máscara, mosaicos brillantes y vidrieras de colores", "La Casa Batlló, de noche", vertical=True)}

<h2>Una obra que no se acaba</h2>
<p>Y para terminar, la Sagrada Família. Llevo años viéndola en fotos y nunca deja de sorprender lo grande que es en persona. De noche, iluminada, con las grúas todavía encima, porque más de cien años después sigue en obras.</p>
<p>Primero, la fachada de la Pasión: líneas rectas, figuras angulosas casi esculpidas a hachazos, el Cristo en la cruz en el centro y, arriba, un frontón de columnas inclinadas como huesos con la inscripción en latín.</p>
{foto("2025-08-25-barcelona-pasion", "La fachada de la Pasión de la Sagrada Família iluminada de noche, con sus esculturas angulosas y cuatro torres detrás", "La fachada de la Pasión", vertical=True)}
<p>Doy la vuelta y aparece la otra, la del Nacimiento, la que Gaudí llegó a ver terminada. Es justo lo contrario: piedra que parece derretida, llena de figuras, plantas y animales, como una cueva al revés. Una de sus torres está envuelta en una red, y en lo alto brilla una estrella azul.</p>
{foto("2025-08-25-barcelona-nacimiento", "La fachada del Nacimiento de la Sagrada Família de noche, con la piedra llena de esculturas y una torre cubierta con una red", "La fachada del Nacimiento", vertical=True)}
<p class="remate">Primera noche del viaje y ya me cuesta irme. Pero el plan es el plan: mañana, coche y frontera. Montpellier.</p>
"""


CUERPOS_VIAJES["barcelona-gaudi-de-noche"] = cuerpo_barcelona_2025


def cuerpo_montpellier_2025():
    return f"""
<p>Segundo día de carretera. Salgo de Barcelona por la mañana, cruzo la frontera por La Junquera y, unas horas después, aparco en Montpellier. Es la primera parada en Francia y la primera ciudad del viaje que no conocía de nada.</p>

{trayecto(["Navarra", "Barcelona", "Montpellier", "Marsella", "Saint-Tropez", "Niza", "Mónaco", "Génova", "Milán"], 2, estoy=True)}

<h2>Un arco para el Rey Sol</h2>
<p>Empiezo por lo alto de la ciudad. Allí se levanta un arco de triunfo de piedra dorada, con medallones, trofeos, el escudo de las flores de lis y, arriba, una inscripción en latín dedicada a Luis XIV. Debajo pasa la calle con el tranvía, y desde el puente se ve el arco entero, con la bandera francesa ondeando encima.</p>
{pareja(("2025-08-26-montpellier-arco", "El arco de triunfo de Montpellier, de piedra dorada con medallones y una inscripción en latín, con la bandera francesa encima", "El arco del Peyrou", None), ("2025-08-26-montpellier-arco-puente", "El arco de triunfo visto desde un puente de piedra, con una calle y una vía de tranvía pasando por debajo", "Desde el puente", None))}
<p>Al otro lado del arco empieza el paseo del Peyrou, una explanada de tierra clara con hileras de árboles recortados en forma de caja. En el centro, el propio Luis XIV, a caballo, vestido de emperador romano y con el brazo levantado. El Rey Sol tenía claro cómo quería que lo recordaran.</p>
{foto("2025-08-26-montpellier-luis-xiv", "La estatua ecuestre de Luis XIV vestido de romano, con el brazo en alto, sobre un pedestal en una explanada con árboles", "Luis XIV, a caballo", vertical=True)}

<h2>Una catedral con aire de fortaleza</h2>
<p>Bajando hacia el casco antiguo aparece la catedral de San Pedro, que parece más un castillo que una iglesia: piedra clara, una torre cuadrada con pináculos y un rosetón enorme. Al lado, con una inscripción en latín, el anfiteatro anatómico de la Facultad de Medicina, una de las más antiguas del mundo que siguen en funcionamiento.</p>
{foto("2025-08-26-montpellier-catedral", "La catedral de San Pedro de Montpellier con su torre cuadrada y su rosetón, junto a un patio con cipreses y el edificio del anfiteatro anatómico", "La catedral de San Pedro", vertical=True)}
<p>Dentro, todo es altura: bóvedas góticas, columnas que suben como haces de juncos y vidrieras de colores en el ábside. Me siento un rato en un banco. Sin calor y sin ruido.</p>
{foto("2025-08-26-montpellier-catedral-dentro", "La nave de la catedral de Montpellier con bóvedas góticas, columnas altas y vidrieras de colores sobre el altar", "Dentro", vertical=True)}

<h2>Un jardín con cuatro siglos</h2>
<p>Muy cerca está el Jardín de las Plantas, el jardín botánico más antiguo de Francia, de finales del siglo XVI. Lo mejor que encuentro allí es un estanque cubierto de lotos: hojas verdes enormes, del tamaño de un paraguas, y por encima, las cápsulas de las flores ya secas, como pequeñas regaderas.</p>
{foto("2025-08-26-montpellier-lotos", "Un estanque lleno de hojas de loto enormes y cápsulas de flores secas, con un ciprés grande detrás", "Los lotos", vertical=True)}

<h2>Callejear</h2>
<p>El resto de la tarde lo dedico a perderme. Calles empedradas que suben y bajan, fachadas de piedra con contraventanas grises y balcones de hierro, y de repente una torre medieval rarísima, la Babote, con un observatorio del siglo XVIII construido encima de lo que era la muralla.</p>
{pareja(("2025-08-26-montpellier-calle", "Una calle empedrada en cuesta entre casas de piedra con contraventanas y balcones de hierro", "Calles del centro", None), ("2025-08-26-montpellier-babote", "La torre de la Babote, de piedra, con un cuerpo más alto unido por un arco, sobre la antigua muralla", "La torre de la Babote", None))}
<p>Hay terrazas por todas partes, con sombrillas rojas y pizarras que anuncian la cerveza rubia en happy hour.</p>
{foto("2025-08-26-montpellier-laissac", "Una calle peatonal con terrazas, sombrillas rojas y la pizarra de la Brasserie Laissac", "Terrazas", vertical=True)}

<h2>La plaza de la Comedia</h2>
<p>Todo acaba en la plaza de la Comedia, el gran salón de la ciudad. Edificios de piedra con balcones de hierro forjado, una cúpula de pizarra y, abajo, las terrazas del Café Riche, abierto desde el siglo XIX, llenas de gente.</p>
{foto("2025-08-26-montpellier-comedie", "Un edificio señorial de piedra con balcones de hierro y la terraza del Café Riche llena de gente en la plaza de la Comedia", "La plaza de la Comedia", vertical=True)}
<p>Y justo al lado, como contrapunto, un edificio de hormigón escalonado de los setenta, lleno de terrazas con plantas, que parece un barco varado al lado del centro comercial. Montpellier es así: el Rey Sol a un lado y el brutalismo al otro.</p>
{foto("2025-08-26-montpellier-torre", "Un edificio de hormigón escalonado con terrazas llenas de plantas, encima de una librería con fachada de cristal", "El otro Montpellier", vertical=True)}

<h2>Cena</h2>
<p>Para cerrar el día, un plato de pasta con almejas, tomate, aceitunas negras y una burrata encima. A tres días de Italia, ya voy entrenando.</p>
{foto("2025-08-26-montpellier-pasta", "Un plato de pasta con almejas, tomate, aceitunas negras y burrata", "La cena", vertical=True)}
<p class="remate">Una ciudad que no tenía en el mapa y que me ha sorprendido. Mañana, más mar: Marsella.</p>
"""


CUERPOS_VIAJES["montpellier-el-rey-sol-y-los-lotos"] = cuerpo_montpellier_2025


def cuerpo_marsella_2025():
    return f"""
<p>Tercera etapa. De Montpellier a Marsella hay un par de horas de autopista, entre viñedos y, al final, montañas peladas de roca blanca. Y de repente, el mar otra vez.</p>

{trayecto(["Navarra", "Barcelona", "Montpellier", "Marsella", "Saint-Tropez", "Niza", "Mónaco", "Génova", "Milán"], 3, estoy=True)}

<h2>El Puerto Viejo</h2>
<p>Marsella empieza y acaba en el Vieux-Port, el puerto donde los griegos fundaron la ciudad hace más de dos mil seiscientos años. Hoy es un rectángulo de agua lleno de veleros y lanchas, con los barcos que salen hacia las islas y las calas amarrados en el muelle y gente sentada en el borde con los pies colgando.</p>
{foto("2025-08-27-marsella-vieux-port", "El Puerto Viejo de Marsella con veleros amarrados, barcos de pasajeros y edificios de piedra bajo un cielo gris", "El Vieux-Port", ancha=True)}
<p>Y desde cualquier punto del puerto, arriba en la colina, se ve ella: Notre-Dame de la Garde, la basílica que vigila la ciudad. Hoy tiene el campanario envuelto en andamios, pero aun así no hay forma de perderla de vista.</p>
{pareja(("2025-08-27-marsella-puerto-garde", "Barcos amarrados en el puerto con la basílica de Notre-Dame de la Garde en lo alto de la colina", "La Garde, vigilando", None), ("2025-08-27-marsella-letras", "Las letras gigantes de MARSEILLE en una plaza, con edificios y árboles detrás", "Por si había dudas", None))}
<p>Junto a la entrada del puerto, sobre una loma con jardines, el Palacio del Pharo, que Napoleón III mandó construir para la emperatriz Eugenia mirando al mar.</p>
{foto("2025-08-27-marsella-pharo", "El Palacio del Pharo, de piedra clara con arcos y un reloj, entre jardines con palmeras y flores", "El Palacio del Pharo", ancha=True)}
<p>Como en el puerto todo huele a mar, para comer pido pescado: unos filetes a la plancha con la piel tostada, sobre una crema de verduras, con brócoli y calabacín asados. Y una cerveza fría.</p>
{foto("2025-08-27-marsella-pescado", "Filetes de pescado a la plancha con la piel dorada, sobre una crema verde, con brócoli y calabacín asados, en un plato con flores rojas", "La comida", vertical=True)}

<h2>Subir a la Bonne Mère</h2>
<p>Por la tarde, a lo alto. Las calles que suben hacia la basílica son rectas y empinadísimas, con coches aparcados en batería y, a la espalda, la ciudad entera bajando hacia el centro con las montañas al fondo.</p>
{foto("2025-08-27-marsella-cuesta", "Una calle muy empinada con coches aparcados a los lados y la ciudad y las montañas al fondo", "Cuesta arriba", vertical=True)}
<p>Arriba, la basílica: piedra a rayas blancas y verdes, una cúpula, un campanario altísimo y, en lo más alto, una Virgen dorada que los marselleses llaman la Bonne Mère. Hoy las dos torres están entre andamios.</p>
{foto("2025-08-27-marsella-basilica", "Notre-Dame de la Garde, de piedra a rayas, con el campanario y la cúpula cubiertos de andamios, sobre una muralla", "Notre-Dame de la Garde", vertical=True)}
<p>Dentro, todo brilla. Mármol a rayas blancas y rojas, mosaicos dorados con pájaros, pavos reales y flores y, en el centro del ábside, un barco navegando hacia un faro. Es una iglesia de marineros: las paredes están llenas de exvotos, maquetas de barcos y cuadros de naufragios que la gente dejó para dar las gracias por volver a casa.</p>
{foto("2025-08-27-marsella-altar", "El ábside de Notre-Dame de la Garde con mosaicos dorados de pájaros y un barco, una Virgen de plata sobre el altar y paredes de mármol a rayas", "Ave gratia plena", vertical=True)}

<h2>Marsella a los pies</h2>
<p>Y fuera, la recompensa. Desde la explanada se ve toda la ciudad: el Puerto Viejo lleno de mástiles, el fuerte de San Juan en la bocana, la catedral de la Major junto al puerto nuevo, los rascacielos del fondo y un campo de fútbol encajado en la ladera, justo debajo.</p>
{foto("2025-08-27-marsella-panoramica-ciudad", "Panorámica de Marsella desde Notre-Dame de la Garde, con el Puerto Viejo, el fuerte, la catedral y el mar", "Toda Marsella", ancha=True)}
{foto("2025-08-27-marsella-vista-puerto", "El Puerto Viejo y el fuerte de San Juan vistos desde lo alto, con la bahía y las montañas al fondo", "El puerto desde arriba", ancha=True)}
<p>Al otro lado, el mar abierto. Unas islas de roca pelada y, entre ellas, una más pequeña con un castillo: el Château d'If, la prisión donde Alejandro Dumas encerró al conde de Montecristo. Encima, una nube negra descargando a lo lejos y un rayo de sol plateando el agua. De esas vistas que no se olvidan.</p>
{foto("2025-08-27-marsella-panoramica-islas", "Panorámica desde la basílica con la ciudad, el mar plateado, las islas y una nube de tormenta a la derecha", "Tormenta sobre las islas", ancha=True)}
{foto("2025-08-27-marsella-if", "Las islas del Frioul y el Château d'If en medio del mar, bajo un cielo de tormenta", "El Château d'If", vertical=True)}

<h2>Palacios y fuentes</h2>
<p>Bajo hacia el otro lado de la ciudad. Por el camino, una fuente monumental con una mujer de piedra coronada, delante de un palacio con la cúpula de pizarra de la Caja de Ahorros, y la iglesia de los Reformados, con sus dos agujas neogóticas, en lo alto de la Canebière. Dentro, una nave altísima con vidrieras de colores.</p>
{pareja(("2025-08-27-marsella-fuente", "Una fuente monumental con una figura femenina coronada, delante del edificio de la Caja de Ahorros de Bouches-du-Rhône", "La fuente", None), ("2025-08-27-marsella-reformes", "La fachada neogótica de la iglesia de los Reformados, con dos agujas y un rosetón", "Los Reformados", None))}
{foto("2025-08-27-marsella-reformes-dentro", "La nave gótica de la iglesia de los Reformados, con bóvedas de crucería y vidrieras de colores", "Mirar hacia arriba", vertical=True)}
<p>Y la sorpresa del día: el Palacio Longchamp. Un palacio entero construido en el siglo XIX para celebrar la llegada del agua a Marsella a través de un canal. Dos alas con museos unidas por una columnata en semicírculo y, en el centro, una cascada que cae en escalones hasta un gran estanque. Arriba, una escultura con tres mujeres sobre unos toros que parecen salir del agua.</p>
{foto("2025-08-27-marsella-longchamp-panoramica", "Panorámica del Palacio Longchamp con sus dos alas, la columnata, la cascada y el estanque con surtidores", "El Palacio Longchamp", ancha=True)}
{pareja(("2025-08-27-marsella-longchamp", "El centro del Palacio Longchamp con la cascada en escalones y el estanque delante", "La cascada", None), ("2025-08-27-marsella-toros", "Toros de piedra saliendo del agua al pie de la escultura central, con la columnata y el museo de historia natural detrás", "Los toros", None))}

<h2>La Marsella de verdad</h2>
<p>Para terminar, la cara menos de postal. Una esquina con la fachada cubierta de grafitis de arriba abajo, personajes de colores, letras y animales, con una terraza debajo. Y escaleras de piedra gastada que suben entre casas con contraventanas azules y ropa tendida. Marsella no intenta ser bonita. Y por eso engancha.</p>
{pareja(("2025-08-27-marsella-grafitis", "Una fachada cubierta de grafitis de colores con una terraza debajo y gente pasando", "Paredes que hablan", None), ("2025-08-27-marsella-escaleras", "Unas escaleras de piedra que suben entre casas con contraventanas azules", "Escaleras", None))}
<p class="remate">Una ciudad con mala fama que me ha caído de maravilla. Mañana dejo atrás las ciudades grandes: Saint-Tropez.</p>
"""


CUERPOS_VIAJES["marsella-la-bonne-mere-y-el-puerto-viejo"] = cuerpo_marsella_2025


def cuerpo_sttropez_2025():
    return f"""
<p>Cuarta etapa, y esta es de las que dan un poco de vértigo solo por el nombre. De Marsella salgo hacia el este por la costa y, entre pinos y viñedos, la carretera acaba en la punta de una península: Saint-Tropez.</p>

{trayecto(["Navarra", "Barcelona", "Montpellier", "Marsella", "Saint-Tropez", "Niza", "Mónaco", "Génova", "Milán"], 4, estoy=True)}

<h2>Desayuno en primera fila</h2>
<p>Lo primero es lo primero: desayunar en el Sénéquier, el café del puerto con sus sillas rojas de director de cine, donde lleva décadas sentándose a mirar el que quiere ser visto. La carta no engaña sobre dónde estoy: un desayuno «healthy» cuesta treinta y cinco euros. Me lo pido igual. Granola con fromage blanc y fresas, un smoothie de frutas de temporada, un capuchino y una cesta de pan. Delante, a tres metros, los yates.</p>
{pareja(("2025-08-28-sttropez-desayuno", "Un cuenco de granola con fresas, un smoothie rosa, un capuchino y una cesta de pan en una mesa, con la terraza de sillas rojas y yates detrás", "Desayuno en el Sénéquier", None), ("2025-08-28-sttropez-carta", "La carta de desayunos del Sénéquier con los precios", "La carta, por si acaso", None))}

<h2>El puerto de los yates</h2>
<p>El puerto es un escaparate flotante. Lanchas clásicas de madera con nombres como «Coco Chérie», yates de varias cubiertas con antenas y tripulación de uniforme, y detrás, las casas de colores del muelle con el campanario asomando. El cielo amenaza lluvia todo el día, pero aquí nadie parece darse cuenta.</p>
{foto("2025-08-28-sttropez-puerto", "Panorámica del puerto de Saint-Tropez con lanchas clásicas y grandes yates amarrados junto a un pantalán de madera, con las casas de colores al fondo", "El puerto", ancha=True)}
<p>Me hago la foto obligatoria delante de uno de ellos, con un cartel que deja muy claro que es privado y que no se sube a bordo. Tampoco era el plan.</p>
{foto("2025-08-28-sttropez-yo-yate", "De pie con camiseta blanca delante de la popa de un yate grande, con otro yate al lado", "Mirar y no tocar", vertical=True)}

<h2>El pueblo detrás del puerto</h2>
<p>Basta meterse dos calles hacia dentro para que Saint-Tropez vuelva a ser un pueblo de pescadores de Provenza. Fachadas color salmón, contraventanas verde agua, jazmines trepando por las paredes y un limonero en una maceta.</p>
{foto("2025-08-28-sttropez-fachada", "Una fachada color salmón con contraventanas verde agua, una enredadera trepando por la pared y un limonero en una maceta", "Colores de Provenza", vertical=True)}
<p>Subo hacia la ciudadela, en lo alto, y desde allí se entiende todo: los tejados de teja apiñados en la punta, casas amarillas, rosas y anaranjadas, la torre redonda de la vieja muralla junto al agua y, al otro lado del golfo, las montañas del Macizo de los Moros con la lluvia cayendo encima. En medio del mar, un yate enorme, solo.</p>
{foto("2025-08-28-sttropez-vista", "Saint-Tropez visto desde arriba, con tejados de teja, casas de colores, una torre junto al mar y el golfo con montañas al fondo bajo un cielo gris", "Desde la ciudadela", vertical=True)}
<p class="remate">Saint-Tropez tiene dos caras: la del puerto, que se mira, y la del pueblo, que se vive. Me quedo con la segunda. Mañana, Niza.</p>
"""


CUERPOS_VIAJES["saint-tropez-yates-y-contraventanas"] = cuerpo_sttropez_2025


def cuerpo_niza_2025():
    return f"""
<p>Quinta etapa. Después de dos días de cielo gris, hoy amanece azul de verdad, ese azul que le da nombre a esta costa. Y llego a la ciudad que mejor lo representa: Niza.</p>

{trayecto(["Navarra", "Barcelona", "Montpellier", "Marsella", "Saint-Tropez", "Niza", "Mónaco", "Génova", "Milán"], 5, estoy=True)}

<h2>Una santa dorada y un mercado</h2>
<p>Empiezo por un barrio que no sale en las postales. En una plaza, una Juana de Arco a caballo, dorada entera, con la espada en alto, y detrás una iglesia de hormigón blanco con cúpulas que parecen huevos apilados. Una mezcla tan rara que funciona.</p>
{foto("2025-08-29-niza-juana", "Una estatua dorada de Juana de Arco a caballo con la espada en alto, delante de una iglesia blanca con cúpulas ovaladas de hormigón", "Juana de Arco, en oro", vertical=True)}
<p>Muy cerca, la antigua estación de los Ferrocarriles del Sur, de 1892, con un arco enorme de cristal y ladrillo. Hoy ya no llegan trenes: es un mercado de comida. Y delante, el mercado de la Libération, con toldos blancos, cajas de fruta y gente del barrio haciendo la compra con su carrito.</p>
{pareja(("2025-08-29-niza-gare-du-sud", "La fachada de la antigua estación Gare du Sud, con un gran arco de cristal, ladrillo y piedra, y puestos de mercado delante", "La Gare du Sud", None), ("2025-08-29-niza-mercado", "Un mercado callejero con toldos blancos, puestos de fruta y gente paseando, con un edificio señorial detrás", "El mercado", None))}
<p>Entro un momento en una iglesia del camino a refugiarme del sol. Columnas grises, bóvedas claras y la luz de las vidrieras pintando el suelo de colores.</p>
{foto("2025-08-29-niza-iglesia-dentro", "El interior de una iglesia neogótica con columnas grises, bóvedas claras y vidrieras que proyectan colores en el suelo", "Un rato a la sombra", vertical=True)}

<h2>La plaza Masséna</h2>
<p>Bajo hacia el centro y llego a la plaza Masséna: un suelo enorme a cuadros blancos y negros, edificios rojos con contraventanas verdes y soportales, y en lo alto de unos postes, hombrecillos sentados con las piernas cruzadas, como si meditaran por encima de la gente. Por la noche se iluminan y cambian de color.</p>
{foto("2025-08-29-niza-massena", "La plaza Masséna con el suelo a cuadros blancos y negros, edificios rojos con contraventanas verdes y figuras sentadas sobre postes", "La plaza Masséna", vertical=True)}
<p>En un extremo, la fuente del Sol: un Apolo de mármol blanco de siete metros rodeado de figuras de bronce que representan los planetas, cada uno con su animal.</p>
{foto("2025-08-29-niza-fuente-sol", "La fuente del Sol con un Apolo de mármol blanco y figuras de bronce alrededor, delante de edificios rojos", "La fuente del Sol", vertical=True)}

<h2>El casco viejo</h2>
<p>Al otro lado empieza el Vieux Nice, calles estrechas de colores ocre y rosa. En la plaza Rossetti está la catedral de Santa Reparata, barroca, con su fachada amarilla, su campanario blanco y las terrazas llenas de gente tomando algo debajo.</p>
{foto("2025-08-29-niza-reparata", "La catedral de Santa Reparata, con fachada barroca amarilla y campanario blanco, y terrazas con sombrillas delante", "Santa Reparata", vertical=True)}

<h2>Desde la colina del Castillo</h2>
<p>Y para terminar, lo mejor: subir a la colina del Castillo. Del castillo ya casi no queda nada, pero las vistas lo compensan todo. A un lado, los tejados naranjas del casco viejo, con la cúpula de azulejos de la catedral asomando entre ellos.</p>
{foto("2025-08-29-niza-tejados-2", "Los tejados naranjas del casco viejo de Niza vistos desde la colina, con la cúpula de la catedral y el mar al fondo", "Los tejados de Niza", ancha=True)}
<p>Y al otro, la imagen que vine a buscar: la Bahía de los Ángeles. Una curva perfecta de playa de cantos rodados, el Paseo de los Ingleses con sus palmeras y un mar que pasa del turquesa al azul marino en una sola línea. Siete kilómetros de costa hasta el aeropuerto, donde se ve un avión despegando.</p>
{foto("2025-08-29-niza-promenade", "La Bahía de los Ángeles vista desde la colina del Castillo, con la playa, el Paseo de los Ingleses con palmeras y el mar turquesa", "La Bahía de los Ángeles", vertical=True)}
{foto("2025-08-29-niza-promenade-2", "Panorámica de la Bahía de los Ángeles y el Paseo de los Ingleses con el mar azul intenso", "Azul de verdad", ancha=True)}

<h2>Atardecer en Villeneuve-Loubet</h2>
<p>Por la tarde me alejo un poco hacia el oeste, a la playa de Villeneuve-Loubet. Al fondo, los edificios de Marina Baie des Anges, con forma de olas gigantes. El cielo se va cerrando, las olas rompen fuertes sobre los cantos, y por un hueco entre las nubes aparece una mancha rosa. Me quedo sentado sobre las piedras hasta que se hace de noche.</p>
{foto("2025-08-29-niza-vl-atardecer", "Una playa de cantos rodados al atardecer, con rocas, olas rompiendo, nubes grises y un trozo de cielo rosa, y unos edificios curvos al fondo", "El atardecer", vertical=True)}
{pareja(("2025-08-29-niza-vl-playa", "La playa de cantos al anochecer, con el cielo rosa entre nubes y los edificios en forma de ola de Marina Baie des Anges", "Marina Baie des Anges", None), ("2025-08-29-niza-vl-tormenta", "La playa con nubes de tormenta muy oscuras sobre el mar y las luces de la costa encendidas a lo lejos", "Se acerca la tormenta", None))}
<p class="remate">Niza ha sido, de momento, la parada más azul del viaje. Mañana cruzo a otro país sin pasar ninguna frontera: Mónaco.</p>
"""


CUERPOS_VIAJES["niza-la-bahia-de-los-angeles"] = cuerpo_niza_2025


def cuerpo_monaco_2025():
    return f"""
<p>Sexta etapa, y la más corta: de Niza a Mónaco hay menos de media hora por la carretera de la costa. Sin aduana, sin cartel que te avise. Un túnel, una curva y, de repente, estás en otro país: el segundo más pequeño del mundo, metido entre la montaña y el mar.</p>

{trayecto(["Navarra", "Barcelona", "Montpellier", "Marsella", "Saint-Tropez", "Niza", "Mónaco", "Génova", "Milán"], 6, estoy=True)}

<h2>El casino</h2>
<p>Voy directo a Montecarlo, al sitio que todo el mundo asocia con Mónaco: el casino. Una fachada de la Belle Époque con dos torres rematadas por cúpulas de cerámica, un reloj sujetado por dos ángeles de bronce y una marquesina de hierro forjado con el nombre en letras doradas. En la puerta, porteros de chaleco y pajarita.</p>
{foto("2025-08-30-monaco-casino", "La fachada del Casino de Montecarlo con dos torres, un reloj con ángeles de bronce y la marquesina de hierro sobre la entrada", "El Casino de Montecarlo", vertical=True)}
<p>Me siento en el suelo de la plaza, con las palmeras a un lado y el sol justo encima de una de las torres, y me quedo un rato mirando el ir y venir: gente haciéndose fotos, coches que no había visto nunca en persona y porteros que suben y bajan la escalinata.</p>
{pareja(("2025-08-30-monaco-yo-sentado-2", "Sentado en el suelo de la plaza con gafas de sol y polo verde, con la fachada del casino y el sol detrás", "Frente al casino", None), ("2025-08-30-monaco-yo-sentado", "Sentado en la plaza del casino sonriendo, con turistas haciéndose fotos y el sol sobre una torre", "Un rato al sol", None))}
<p>Entro al vestíbulo, que se puede visitar: columnas de mármol, techos dorados, lámparas de bronce y, en medio, sobre una rosa de los vientos de mármol, una estatua de bronce de la Fortuna. Tiene los ojos vendados y lleva un cuerno lleno de monedas que se le van cayendo. No se me ocurre mejor símbolo para la puerta de un casino.</p>
{foto("2025-08-30-monaco-fortuna", "Una estatua de bronce de una mujer con los ojos vendados que carga un cuerno lleno de monedas, en el vestíbulo de mármol del casino", "La Fortuna, con los ojos vendados", vertical=True)}

<h2>La cara que mira al mar</h2>
<p>Por detrás, el edificio cambia de cara. Es la ópera, la Salle Garnier, del mismo arquitecto que la Ópera de París: dos torres con balcones, una cúpula verde de cobre, ventanales enormes y una fachada cubierta de mosaicos de colores. Una escalinata blanca baja desde allí hacia el mar.</p>
{foto("2025-08-30-monaco-opera", "La fachada trasera de la ópera de Montecarlo, con dos torres, cúpula verde, ventanales en arco y una escalinata blanca", "La Salle Garnier", ancha=True)}
{pareja(("2025-08-30-monaco-yo-opera", "De pie con las manos en los bolsillos delante de la escalinata y la fachada de la ópera", "Delante de la ópera", None), ("2025-08-30-monaco-yo-bailarina", "Sonriendo delante de una escultura transparente de una bailarina en un jardín, con la ópera detrás", "La bailarina", None))}

<h2>El puerto</h2>
<p>Desde la terraza, el puerto Hércules: yates gigantes amarrados en fila, un crucero enorme en la bocana y, al otro lado, la Roca, con el Palacio del Príncipe en lo alto. Detrás de mí, rascacielos trepando por la montaña hasta donde se puede. Aquí cada metro cuadrado está aprovechado.</p>
{foto("2025-08-30-monaco-yo-puerto", "Apoyado en un muro de piedra con gafas de sol, mirando el puerto de Mónaco con un crucero, yates y la Roca al fondo", "Mirando el puerto", ancha=True)}
<p>Abajo se ve parte del trazado del Gran Premio de Fórmula 1, una carretera normal por la que una vez al año los coches pasan a casi trescientos por hora entre los guardarraíles. Hoy solo circulan furgonetas de reparto.</p>
{foto("2025-08-30-monaco-puerto", "El puerto Hércules lleno de yates, el club náutico con terrazas blancas, edificios subiendo por la montaña y el palacio en la Roca", "El puerto Hércules", ancha=True)}
<p class="remate">Mónaco es un decorado, y lo sabe. Pero hay que verlo una vez. Y todavía me queda la otra mitad: la Roca.</p>
"""


CUERPOS_VIAJES["monaco-el-casino-y-el-puerto"] = cuerpo_monaco_2025


def cuerpo_monaco_roca_2025():
    return f"""
<p>Mónaco tiene dos caras. Abajo, Montecarlo: el casino, los yates, los coches. Arriba, en una roca que se mete en el mar, la ciudad vieja, donde vive el príncipe desde hace siglos. Por la mañana he visto la primera. Ahora toca la segunda, pero antes no me resisto a dar una vuelta por los coches.</p>

<h2>Un museo al aire libre</h2>
<p>Delante del Café de París, junto al casino, los coches aparcan como si fueran parte de la decoración: Ferraris rojos, un Porsche, un Maserati azul marino y, detrás, las sombrillas blancas de la terraza y el escaparate de Tiffany. Aquí lo raro es ver un utilitario.</p>
{foto("2025-08-30-monaco-cafe-de-paris", "Ferraris rojos, un Porsche y un Maserati azul aparcados delante de la terraza del Café de París, con sombrillas blancas y el escaparate de Tiffany", "Delante del Café de París", ancha=True)}
<p>En el muelle del puerto es todavía más exagerado. Un hiperdeportivo dorado con alerón de carbono, un Ferrari azul, un Rolls-Royce y, detrás, yates de varias cubiertas con antenas por todas partes. Hay un corrillo de gente haciendo fotos, y yo soy uno más. Me pongo al lado de los dos primeros, con cara de que son míos.</p>
{pareja(("2025-08-30-monaco-koenigsegg", "De pie junto a un hiperdeportivo dorado con alerón de carbono, con un Rolls-Royce a un lado y yates detrás", "Mirar y no tocar", None), ("2025-08-30-monaco-ferrari-azul", "Apoyado en un Ferrari azul en el muelle, con el deportivo dorado al lado y yates de fondo", "Con el Ferrari azul", None))}
{foto("2025-08-30-monaco-urus", "Un Lamborghini Urus naranja mate con llantas negras aparcado en el muelle del puerto", "Naranja, por si no llamaba bastante la atención", ancha=True)}

<h2>El puerto desde el agua</h2>
<p>Bajo hasta el borde del agua y me siento en el muro del espigón. Desde aquí se ve cómo está hecho Mónaco: barcos amarrados en filas, y detrás edificios que se van apilando ladera arriba, unos encima de otros, con grúas trabajando en las torres nuevas. No queda sitio y siguen construyendo.</p>
{pareja(("2025-08-30-monaco-yo-muelle", "Sentado en el muro del puerto con gafas de sol, con barcos amarrados y edificios subiendo por la montaña detrás", "En el espigón", None), ("2025-08-30-monaco-puerto-condamine", "El puerto lleno de barcas y yates, con los edificios de Montecarlo escalonados detrás bajo un cielo azul con nubes", "Montecarlo, en capas", None))}

<h2>La colección del príncipe</h2>
<p>Y si fuera los coches son de quien los tiene, hay un sitio en Mónaco donde los coches son del príncipe. La colección privada de Su Alteza Serenísima, la que empezó a reunir Rainiero III, se puede visitar, y es como recorrer la historia del automóvil en una tarde. Hice fotos a todos. Aquí van unos pocos.</p>
<p>Hay rarezas de los primeros tiempos: dos Renault de principios de siglo, uno azul con el morro en pico y otro amarillo descapotable con ruedas de madera, y un cacharro increíble de madera y chapa azul que en vez de motor de coche lleva una hélice delante, como una avioneta sin alas.</p>
{pareja(("2025-08-30-monaco-coleccion-renaults", "Dos Renault antiguos, uno azul cerrado y otro amarillo descapotable con ruedas de madera", "Los primeros Renault", None), ("2025-08-30-monaco-coleccion-helica", "Un coche antiguo de madera azul y amarilla con una gran hélice delante, junto a un surtidor de Esso", "Un coche con hélice", None))}
<p>Hay carreras: un Bugatti azul de los años veinte con ruedas de radios rojos, un Porsche blanco de resistencia con el morro rojo y, en otra sala, el McLaren plateado de Kimi Räikkönen, con su nombre pintado en el costado.</p>
{pareja(("2025-08-30-monaco-coleccion-bugatti", "Un Bugatti de carreras azul antiguo con faros redondos y ruedas de radios rojos", "Bugatti azul", None), ("2025-08-30-monaco-coleccion-porsche-907", "Un Porsche de carreras blanco con el morro rojo, bajo un cuadro pop de un piloto bebiendo champán", "Blanco y rojo", None))}
{foto("2025-08-30-monaco-coleccion-mclaren", "El McLaren-Mercedes plateado y negro de Kimi Räikkönen, de perfil, con su nombre en el costado", "El McLaren de Kimi", ancha=True)}
<p>Y hay coches de soñar despierto: un Ferrari descapotable rojo de los cincuenta, un Alpine azul y un Porsche 911 verde, uno al lado del otro, y un Ferrari moderno, gris mate con franjas amarillas, sin techo ni parabrisas. Al final, una limusina Chrysler negra con techo plateado y matrícula de la casa principesca.</p>
{pareja(("2025-08-30-monaco-coleccion-ferrari-250", "Un Ferrari descapotable rojo de los años cincuenta con llantas de radios", "Rojo Ferrari, versión clásica", None), ("2025-08-30-monaco-coleccion-alpine-911", "Un Alpine azul y un Porsche 911 verde aparcados juntos en la exposición", "Alpine y 911", None))}
{pareja(("2025-08-30-monaco-coleccion-monza", "Un Ferrari moderno sin techo ni parabrisas, gris mate con franjas amarillas", "Sin techo", None), ("2025-08-30-monaco-coleccion-chrysler", "Una limusina Chrysler negra de los años cincuenta con techo plateado y ruedas de banda blanca", "La limusina del príncipe", None))}

<h2>Subir a la Roca</h2>
<p>Subo a pie por la rampa que lleva a la Roca, y a medio camino me paro a mirar atrás. Las nubes se han echado encima de la montaña y abajo, entre el puerto y los edificios, se ven las curvas del circuito con sus bordillos rojos y blancos.</p>
{foto("2025-08-30-monaco-vista-roca", "Vista del puerto de Mónaco desde la Roca, con la carretera del circuito, los yates y los edificios bajo la montaña cubierta de nubes", "Desde la subida", ancha=True)}
<p>Arriba, murallas de piedra, garitas y faroles de hierro. La Roca fue fortaleza mucho antes que palacio: en 1297, un Grimaldi entró aquí disfrazado de monje y se quedó con ella. Su familia sigue mandando hoy.</p>
{foto("2025-08-30-monaco-murallas", "Murallas de piedra con una garita en lo alto y un farol de hierro en primer plano, bajo un cielo azul", "La fortaleza", ancha=True)}

<h2>El Palacio del Príncipe</h2>
<p>La plaza del palacio es amplia y luminosa. La fachada es color crema, con arcos y balcones, y a un lado una torre almenada de piedra blanca con la bandera ondeando. Hay una fila de gente esperando junto a las cadenas y, en las garitas, guardias vestidos de blanco.</p>
{foto("2025-08-30-monaco-palacio-cola", "La fachada del Palacio del Príncipe de Mónaco, con arcos, una torre almenada y una fila de gente delante", "El Palacio del Príncipe", ancha=True)}
{pareja(("2025-08-30-monaco-yo-palacio", "De pie delante del palacio con gafas de sol, con la portada del escudo y una nube enorme detrás", "Delante del palacio", None), ("2025-08-30-monaco-palacio-torre", "La torre almenada de piedra del palacio con la bandera y un reloj, junto a una garita con el escudo de rombos", "La torre", None))}
<p>Entro a ver los salones. Damasco rojo en las paredes, techos pintados con dioses y alegorías, lámparas de cristal y retratos de príncipes y princesas en marcos dorados. En una sala, un retrato de familia enorme preside la mesa. En otra, una chimenea de mármol con figuras y, delante, una pantalla con imágenes en blanco y negro: la boda civil del príncipe Rainiero III y Grace Kelly, en 1956, que se celebró en estas salas.</p>
{pareja(("2025-08-30-monaco-salon-retrato", "Un salón con paredes de damasco rojo, techo pintado, lámparas de cristal y un gran retrato de familia sobre una mesa dorada", "Retrato de familia", None), ("2025-08-30-monaco-salon-lampara", "Un salón rojo con una lámpara de cristal, un sofá dorado y el retrato de un príncipe con casaca roja", "Damasco y oro", None))}
{foto("2025-08-30-monaco-chimenea", "Una chimenea de mármol esculpida en un salón rojo, con una pantalla que muestra la boda civil de Rainiero III y Grace Kelly en 1956", "La boda de 1956", vertical=True)}
<p>Y luego, el salón del trono: un sillón dorado bajo un dosel de terciopelo morado, con el escudo de los Grimaldi y su lema, «Deo juvante», con la ayuda de Dios. Un salón azul con un reloj de bronce dorado sobre una consola de mármol. Y un dormitorio con una cama de dosel de terciopelo rojo detrás de una barandilla dorada.</p>
{foto("2025-08-30-monaco-trono", "El trono de Mónaco, un sillón dorado bajo un dosel de terciopelo morado con el escudo de los Grimaldi, entre retratos y sofás rojos", "El salón del trono", ancha=True)}
{pareja(("2025-08-30-monaco-salon-azul", "Un salón azul con retratos en marcos dorados y un reloj de bronce dorado sobre una consola de mármol", "El salón azul", None), ("2025-08-30-monaco-dormitorio", "Un dormitorio con cama de dosel de terciopelo rojo, retratos y un techo pintado, tras una barandilla dorada", "El dormitorio", None))}

<h2>La catedral y el príncipe navegante</h2>
<p>A unos pasos del palacio está la catedral, de piedra blanca y estilo románico, con el Palacio de Justicia al lado. Dentro están enterrados los príncipes de Mónaco, y también Grace Kelly.</p>
{foto("2025-08-30-monaco-catedral", "La catedral de Mónaco de piedra blanca junto al Palacio de Justicia, con una palmera y flores delante", "La catedral", ancha=True)}
<p>Termino en los jardines que asoman al mar, entre pinos. Allí está la estatua de bronce de Alberto I, el bisabuelo del príncipe actual, agarrado al timón de un barco con el chubasquero al viento. Más que príncipe fue marino y científico: dedicó media vida a estudiar el océano y fundó aquí el Museo Oceanográfico.</p>
{foto("2025-08-30-monaco-alberto-i", "Estatua de bronce de Alberto I al timón de un barco, con chubasquero, entre pinos y arbustos de un jardín", "Alberto I, al timón", vertical=True)}
<p class="remate">Abajo, el lujo; arriba, la historia. Me quedo con la Roca. Mañana dejo Francia atrás: Génova.</p>
"""


CUERPOS_VIAJES["monaco-la-roca-y-el-palacio"] = cuerpo_monaco_roca_2025


def cuerpo_genova_2025():
    return f"""
<p>Última etapa. Cruzo la frontera de Italia casi sin darme cuenta, sigo la costa entre túneles y viaductos y, a media mañana, aparco en Génova. Mañana empieza la Bocconi. Hoy todavía soy un viajero.</p>

{trayecto(["Navarra", "Barcelona", "Montpellier", "Marsella", "Saint-Tropez", "Niza", "Mónaco", "Génova", "Milán"], 7, estoy=True)}

<h2>La ciudad de Colón</h2>
<p>Lo primero que me encuentro, junto a la estación de Principe, es a Cristóbal Colón. Un monumento de mármol blanco, con él en lo alto apoyado en un ancla y una figura de América arrodillada a sus pies, y abajo una frase que no deja dudas: «A Cristoforo Colombo, la patria». Génova presume de él como de nadie.</p>
{foto("2025-08-31-genova-colon", "El monumento de mármol blanco a Cristóbal Colón, con estatuas alegóricas y la inscripción A Cristoforo Colombo la patria", "A Cristoforo Colombo", vertical=True)}
<p>Desde allí bajo por la via Balbi, una calle estrecha de palacios altísimos. Uno de ellos, con las contraventanas verdes y pancartas azules, es la sede de la Universidad de Génova. Me paro un momento delante. Dentro de unas horas voy a estar entrando en otra universidad italiana, y me hace ilusión pensarlo.</p>
{foto("2025-08-31-genova-universidad", "Un palacio de la via Balbi con contraventanas verdes y pancartas azules de la Università di Genova", "La Università di Genova", vertical=True)}

<h2>Una iglesia de oro</h2>
<p>Al final de la calle, la basílica de la Santissima Annunziata del Vastato. Por fuera, un pórtico de columnas blancas, sobrio, casi de templo griego. Por dentro, todo lo contrario: columnas de mármol rojo y blanco y un techo cubierto de oro y frescos de arriba abajo. No hay un centímetro sin decorar.</p>
{pareja(("2025-08-31-genova-annunziata", "La fachada neoclásica de la basílica de la Annunziata, con un pórtico de columnas y dos campanarios", "La Annunziata", None), ("2025-08-31-genova-annunziata-techo", "El techo de la Annunziata cubierto de frescos y dorados sobre columnas de mármol rojo y blanco", "Mirar hacia arriba", None))}
{foto("2025-08-31-genova-annunziata-dentro", "El interior de la Annunziata con columnas estriadas de mármol rojo y blanco y bóvedas doradas con frescos", "Oro y mármol", ancha=True)}

<h2>Mariposas y palacios</h2>
<p>Sigo por la via Cairoli, adornada con mariposas de colores colgadas de lado a lado de la calle. En la cruz verde de una farmacia, el letrero marca la fecha: 31/08. Último día de agosto, último día del viaje.</p>
{foto("2025-08-31-genova-cairoli", "La via Cairoli con mariposas de colores colgadas entre las fachadas y una cruz de farmacia que marca 31/08", "31 de agosto", vertical=True)}
<p>La calle desemboca en la via Garibaldi, la de los palacios de los banqueros genoveses del siglo XVI. Entro en el Palacio Tursi, hoy el ayuntamiento, y su patio me deja con la boca abierta: dos pisos de arcos sobre columnas blancas, paredes rosadas con los nombres de los barrios de la ciudad grabados en mármol y, arriba, una torre con un reloj.</p>
{pareja(("2025-08-31-genova-tursi-yo", "De pie con polo blanco en el patio del Palacio Tursi, mirando hacia arriba, con arcos y la torre del reloj", "El patio de Tursi", None), ("2025-08-31-genova-tursi-sentado", "Sentado en el patio del Palacio Tursi con gafas de sol, con los arcos y la torre del reloj detrás", "Un rato a la sombra", None))}
{foto("2025-08-31-genova-tursi-loggia", "Apoyado en la balaustrada de mármol de la galería superior del Palacio Tursi, junto a bustos de genoveses ilustres", "Desde la galería", ancha=True)}

<h2>Piazza De Ferrari</h2>
<p>Y llego al corazón de la ciudad: la Piazza De Ferrari. En el centro, una fuente enorme de bronce que lanza el agua en abanico; alrededor, el palacio de la antigua Bolsa, el de la región de Liguria, el Palacio Ducal y el teatro. Con el calor que hace, me siento en el borde de la fuente y no me levanto en un buen rato.</p>
{foto("2025-08-31-genova-ferrari-panoramica", "Panorámica de la Piazza De Ferrari con la fuente en el centro, el teatro, la antigua Bolsa y el palacio de la región", "Piazza De Ferrari", ancha=True)}
{pareja(("2025-08-31-genova-ferrari-fuente", "Sentado en el borde de la fuente de la Piazza De Ferrari, con el agua cayendo en abanico detrás", "En la fuente", None), ("2025-08-31-genova-ferrari-yo", "De pie en la plaza con polo blanco, delante de la fuente y de los palacios", "De pie en la plaza", None))}
{pareja(("2025-08-31-genova-ferrari-sentado", "Sentado junto al estanque de la fuente con el palacio de la Bolsa detrás", "Con la Bolsa detrás", None), ("2025-08-31-genova-ferrari-borsa", "La fuente de la Piazza De Ferrari con el palacio curvo de la antigua Bolsa", "La antigua Bolsa", None))}
<p>En una esquina, el Teatro Carlo Felice, con su pórtico de columnas y una inscripción en latín de 1827, y delante Garibaldi a caballo. Detrás asoma la torre moderna del escenario, que no pega nada y que, aun así, ya forma parte del paisaje.</p>
{foto("2025-08-31-genova-carlo-felice", "El pórtico del Teatro Carlo Felice con inscripción en latín, la estatua ecuestre de Garibaldi y la torre del escenario detrás", "El Carlo Felice y Garibaldi", ancha=True)}

<h2>El Palacio de los Dogos</h2>
<p>Pegado a la plaza, el Palacio Ducal, desde donde gobernaron los dogos de la República de Génova. Una fachada blanca de columnas y estatuas, hoy con pancartas de exposiciones y conciertos de verano.</p>
{foto("2025-08-31-genova-ducale", "La fachada del Palacio Ducal de Génova con columnas, estatuas en lo alto y pancartas de exposiciones", "El Palacio Ducal", ancha=True)}
<p>En la fachada de un edificio cercano, un muro lleno de muñecas de trapo, cuadros y cintas rosas con frases: «Silence is violence», «Stop violence». Es el Wall of Dolls, una instalación contra la violencia hacia las mujeres. Me quedo un rato leyéndolo.</p>
{pareja(("2025-08-31-genova-calle-ducale", "Una calle entre palacios con fachadas pintadas, que baja desde el Palacio Ducal hacia una plaza", "Entre palacios", None), ("2025-08-31-genova-wall-of-dolls", "Un muro con muñecas de trapo, cuadros y cintas rosas con frases contra la violencia hacia las mujeres", "Wall of Dolls", None))}

<h2>La catedral a rayas</h2>
<p>Y para terminar, la catedral de San Lorenzo. Imposible confundirla: entera a rayas de mármol blanco y negro, con tres portadas que parecen tableros de ajedrez, un rosetón enorme y dos leones de piedra vigilando las escaleras.</p>
{pareja(("2025-08-31-genova-san-lorenzo", "La catedral de San Lorenzo con su fachada a rayas blancas y negras, rosetón y tres portadas", "San Lorenzo", None), ("2025-08-31-genova-san-lorenzo-yo", "De pie con polo blanco delante de la fachada a rayas de la catedral de San Lorenzo", "Delante de la catedral", None))}
<p class="remate">Una mañana de mármol, oro y rayas. Y la tarde todavía no ha terminado.</p>
"""


CUERPOS_VIAJES["genova-colon-palacios-y-rayas"] = cuerpo_genova_2025


def cuerpo_genova2_2025():
    return f"""
<p>La tarde todavía da para más. Antes de volver al coche, quiero ver la Génova de los palacios con calma, la casa donde creció Colón y el puerto.</p>

<h2>La calle de los palacios</h2>
<p>Vuelvo a la via Garibaldi, la antigua Strada Nuova. En el siglo XVI las grandes familias de banqueros genoveses levantaron aquí sus palacios, uno al lado del otro, y la República los usaba para alojar a reyes, papas y embajadores de paso. Hoy forman parte de los Palazzi dei Rolli, Patrimonio de la Humanidad.</p>
{pareja(("2025-08-31-genova-palazzo-rosso", "La fachada roja del Palazzo Rosso con pancartas de los Musei di Strada Nuova y la bandera italiana", "El Palazzo Rosso", None), ("2025-08-31-genova-palazzo-bianco", "La portada del Palazzo Bianco con la inscripción Galleria Brignole-Sale De Ferrari y una pancarta del museo", "El Palazzo Bianco", None))}
<p>El Palazzo Rosso y el Palazzo Bianco, rojo uno y crema el otro, son hoy museos. Enfrente, el Palacio Tursi, el del patio de esta mañana, con la palabra «Municipio» sobre la portada y el escudo de la cruz roja de Génova.</p>
{foto("2025-08-31-genova-tursi-fachada", "La portada del Palacio Tursi con columnas de mármol, la palabra Municipio y el escudo de Génova, con banderas encima", "El Municipio", vertical=True)}
<p>Cada fachada es distinta. Una verde clara con angelotes de mármol sobre la puerta; otra pintada al fresco, con figuras que el tiempo ha ido borrando; otra gris azulada cubierta de estucos y guirnaldas; otra amarilla con un balcón corrido sobre la calle.</p>
{pareja(("2025-08-31-genova-garibaldi-12", "Un palacio de fachada verde clara con una portada de mármol y angelotes, en la via Garibaldi", "Via Garibaldi, 12", None), ("2025-08-31-genova-fachada-frescos", "Una fachada pintada al fresco con figuras desvaídas, rejas de hierro y banderas", "Frescos en la fachada", None))}
{pareja(("2025-08-31-genova-fachada-estucos", "Un palacio con fachada gris azulada cubierta de estucos, guirnaldas y figuras aladas", "Estucos", None), ("2025-08-31-genova-fachada-amarilla", "Un palacio amarillo con un largo balcón de balaustrada sobre la calle estrecha", "Balcón corrido", None))}
{foto("2025-08-31-genova-meridiana", "El Palazzo della Meridiana, de fachada clara con contraventanas verdes, con mariposas de colores colgadas delante", "El Palazzo della Meridiana", vertical=True)}

<h2>Una iglesia encima de las tiendas</h2>
<p>Bajando hacia el puerto, dos iglesias que no se parecen en nada. La del Gesù, de los jesuitas, en la plaza junto al Palacio Ducal, con una fachada de piedra rosada, una cúpula y un campanario con reloj. Y San Pietro in Banchi, en plena zona de comercio, que es una rareza: la iglesia está en alto y debajo hay tiendas, una ferretería y otra de menaje. Las construyeron así para pagar la iglesia con los alquileres. Muy genovés.</p>
{pareja(("2025-08-31-genova-gesu", "La iglesia del Gesù con fachada de piedra rosada, cúpula y campanario con reloj, con gente paseando delante", "El Gesù", None), ("2025-08-31-genova-banchi", "La iglesia de San Pietro in Banchi en alto, con su escalinata y tiendas en la planta baja", "San Pietro in Banchi", None))}

<h2>La casa de Colón</h2>
<p>Junto a la Porta Soprana, entre las torres de la vieja muralla, hay una casita de piedra cubierta de hiedra. Es la casa de Colón. Por dentro es pequeña y sencilla: suelo de ladrillo en espiga, vigas de madera, paredes desconchadas, una ventana con reja. Según el panel, aquí pasó su infancia, en la casa de su padre, que era tejedor. Han preparado una mesa como la de entonces: mantel de lino, jarras de barro, fruta y unos vasos de cristal verde.</p>
{foto("2025-08-31-genova-colombo-sala", "Una sala de la Casa di Colombo con suelo de ladrillo, vigas de madera, ventanas y un panel naranja que explica la casa", "La Casa di Colombo", vertical=True)}
{pareja(("2025-08-31-genova-colombo-mesa", "Una mesa con mantel de lino, jarras de barro, vasos verdes y fruta, junto a una ventana abierta a un olivo", "La mesa", None), ("2025-08-31-genova-colombo-reja", "Un rincón de paredes desconchadas con una ventana con reja de hierro", "Paredes con historia", None))}
<p>Por la mañana he visto a Colón convertido en estatua de mármol. Aquí es solo un niño en una casa humilde, a cuatro calles del puerto desde el que todo empezó.</p>

<h2>El puerto</h2>
<p>Y el puerto, claro. El Porto Antico, que se renovó para la Expo de 1992, quinientos años después del viaje de Colón: grúas antiguas convertidas en decorado, veleros, una piscina flotante y, al fondo, un crucero gigante. Detrás, la ciudad trepando por la montaña, casa sobre casa.</p>
{foto("2025-08-31-genova-porto-antico", "El Porto Antico de Génova con veleros, lanchas, grúas antiguas y un crucero enorme, con la ciudad subiendo por las colinas detrás", "El Porto Antico", ancha=True)}
<p>Termino donde empecé, en la estación de Principe, con su pórtico de columnas y los cables de los trolebuses cruzando el cielo. Vuelvo al coche. Es la última vez que lo arranco en este viaje antes de llegar a casa nueva.</p>
{foto("2025-08-31-genova-principe", "La fachada de la estación Genova Piazza Principe con pórtico de columnas, un autobús y cables de trolebús", "Principe, de vuelta", ancha=True)}
<p class="remate">Siete días, siete ciudades y una costa entera recorrida en coche desde Navarra. Mañana, Milán. Empieza la Bocconi.</p>
"""


CUERPOS_VIAJES["genova-la-casa-de-colon-y-el-puerto"] = cuerpo_genova2_2025


def cuerpo_milan_2025():
    return f"""
<p>Llegué a Milán el 1 de septiembre con el coche cargado hasta arriba y siete días de costa en las piernas. Ya llevo casi una semana aquí y empiezo a ubicarme. Por delante, casi cuatro meses: hasta Navidad, mi estancia internacional del doctorado en la Universidad Bocconi.</p>

{trayecto(["Navarra", "Barcelona", "Montpellier", "Marsella", "Saint-Tropez", "Niza", "Mónaco", "Génova", "Milán"], 8, estoy=True)}

<h2>La Bocconi</h2>
<p>Lo primero, claro, la universidad. El campus nuevo es otra cosa: edificios redondos envueltos en una malla blanca, como cilindros de cristal y metal, unidos por pasarelas cubiertas entre jardines. Lo diseñó el estudio japonés SANAA, y por dentro y por fuera todo es luz. En medio del césped, entre flores rojas, las letras de SDA Bocconi, su escuela de dirección.</p>
{foto("2025-09-06-milan-bocconi", "Las letras de SDA Bocconi sobre un parterre de flores rojas, con los edificios redondos de malla blanca del campus detrás", "SDA Bocconi", vertical=True)}
<p>Después de años leyendo artículos firmados desde aquí, entrar en la Bocconi como investigador visitante tiene algo de sueño cumplido. La tesis va de marketing predictivo con inteligencia artificial en el lujo sostenible, y pocas escuelas en el mundo saben tanto de moda y de lujo como esta.</p>

<h2>Una puerta para la paz</h2>
<p>El barrio de la universidad queda al sur, cerca de los canales. Paseando hacia el centro me encuentro con la Porta Ticinese, una de las antiguas puertas de la ciudad: un templo griego de piedra con columnas jónicas, plantado en medio de una plaza llena de tranvías y cables. En el frontón, una inscripción en latín: <em>Paci populorum sospitae</em>, a la paz de los pueblos.</p>
{foto("2025-09-06-milan-porta-ticinese", "La Porta Ticinese, un pórtico neoclásico de piedra con columnas jónicas y una inscripción en latín, rodeado de cables de tranvía", "La Porta Ticinese", vertical=True)}

<h2>Milán de noche</h2>
<p>Y de noche, al centro. La Galleria Vittorio Emanuele II, con su arco gigante iluminado, los casetones dorados de la bóveda y, dentro, los cafés de siempre bajo la cúpula de cristal.</p>
{foto("2025-09-06-milan-galleria", "La entrada de la Galleria Vittorio Emanuele II iluminada de noche, con un gran arco con casetones dorados y gente paseando", "La Galleria, de noche", vertical=True)}
<p>Al salir, la plaza del Duomo. La catedral brilla blanca, con su bosque de agujas y la Madonnina dorada en lo alto, y delante, Vittorio Emanuele II a caballo. Detrás de la estatua asoma la luna llena. Me siento un rato en las escaleras, como medio Milán.</p>
{foto("2025-09-06-milan-duomo", "La fachada del Duomo de Milán iluminada de noche, con sus agujas, junto a la estatua ecuestre de Vittorio Emanuele II y la luna llena", "El Duomo y la luna", ancha=True)}
<p class="remate">Siete años después de la Working Holiday, vuelvo a vivir fuera. Esta vez con un portátil lleno de datos y una tesis que terminar.</p>
"""


def cuerpo_bocconi_2025():
    return f"""
<p>Un mes en Milán. La rutina ya tiene forma: biblioteca, datos, artículos y, de vez en cuando, uno de los mejores planes que tiene la Bocconi para alguien que investiga: los seminarios.</p>

<h2>Seminarios</h2>
<p>Funcionan así: un investigador de otra universidad viene a presentar un trabajo que todavía no está publicado, y el departamento de marketing en pleno lo escucha, lo pregunta y lo discute. Muchos son a mediodía, con la ensalada en la mano.</p>
<p>El 17 de septiembre, Mengze Shi, de la Universidad de Ciencia y Tecnología de Hong Kong, presentó un trabajo sobre precisión predictiva, búsqueda del consumidor y recomendaciones personalizadas. No podía haber caído más cerca de mi tesis. Salí con la libreta llena.</p>
{foto("2025-09-17-bocconi-seminario", "Un profesor presentando en un aula moderna de la Bocconi, con una pantalla que muestra el título Predictive Accuracy, Consumer Search, and Personalized Recommendation", "Seminario del 17 de septiembre", ancha=True)}
<p>El 2 de octubre tocó otro, este sobre el valor de marca: cómo las distintas consultoras que miden cuánto vale una marca, como Interbrand o Brand Finance, dan cifras muy distintas para Toyota, Nike o Pepsi, y cómo esas cifras no se acercan con los años. Para alguien que da clase de marketing, oro puro.</p>
{foto("2025-10-02-bocconi-seminario", "Un profesor presentando en un aula de la Bocconi junto a una pantalla con gráficos del valor de marca de Toyota, Nike y Pepsi", "Seminario del 2 de octubre", ancha=True)}

<h2>La cena</h2>
<p>Y esa misma noche, una cena con los profesores que me invitaron a la Bocconi y otros compañeros del departamento. Un restaurante con paredes de ladrillo blanco, una mesa larga de madera, vino italiano y conversaciones que saltaban del inglés al italiano y del italiano al español. Investigadores de Italia, de China, de la India y de media Europa alrededor de la misma mesa. Al final, la foto de todos, y yo en medio, sonriendo como el que no se cree del todo dónde está.</p>
{foto("2025-10-02-bocconi-cena", "Una mesa larga de restaurante con trece personas sonriendo a la cámara, copas de vino y paredes de ladrillo blanco", "Cena con el departamento", ancha=True)}
<p class="remate">Vine a Milán a trabajar en la tesis. Lo que no sabía es que también iba a encontrar una mesa a la que sentarme.</p>
"""


CUERPOS_VIAJES.update({
    "milan-llegada-a-la-bocconi": cuerpo_milan_2025,
    "milan-seminarios-y-una-cena-en-la-bocconi": cuerpo_bocconi_2025,
})


def cuerpo_aperitivo_2025():
    return f"""
<p>Cuando llegas solo a una ciudad nueva, el trabajo llena los días, pero las tardes se hacen largas. En Milán encontré la solución casi por casualidad, en Instagram: un grupo que se llama <em>hablame.mucho</em>.</p>

<h2>Miércoles, siete de la tarde</h2>
<p>La idea es sencilla. Todos los miércoles, a partir de las siete, quedan en un bar para el <em>aperitivo</em>, ese ritual milanés de tomar algo con picoteo al salir del trabajo. Y la regla es una sola: se habla en español. Van españoles y latinoamericanos que viven en Milán, e italianos que están aprendiendo el idioma o que simplemente lo echan de menos. En la mesa, siempre, una banderita de España.</p>
<p>La primera vez fui un poco a ciegas. Me senté en un sofá de la terraza, entre bambúes, y en media hora ya estaba hablando con gente de Madrid, de Colombia, de Sicilia y de no sé cuántos sitios más. Salí de allí con nombres, teléfonos y ganas de volver el miércoles siguiente.</p>
{foto("2025-milan-aperitivo-septiembre", "Un grupo de una docena de personas sonriendo alrededor de unas mesas bajas en la terraza de un bar, con bambúes detrás y una banderita de España", "Septiembre: la primera", ancha=True)}

<h2>Cada semana, más</h2>
<p>Y volví. Cada semana el grupo era un poco distinto: caras nuevas, gente que se despedía porque volvía a casa, los fijos de siempre. En octubre llegamos a ser más de veinte, sentados en fila a los dos lados de una mesa larga, con cañas, spritz y platitos de queso y embutido.</p>
{foto("2025-milan-aperitivo-octubre", "Más de veinte personas sentadas a ambos lados de una mesa larga en un bar con estanterías de libros, con bebidas y picoteo", "Octubre: más de veinte", vertical=True)}
{pareja(("2025-milan-aperitivo-octubre-2", "Un grupo sentado en sofás alrededor de una mesa baja con bebidas, delante de una cortina oscura", "Otro miércoles", None), ("2025-milan-aperitivo-octubre-3", "Un grupo sonriendo alrededor de una mesa baja con tapas, cañas y una banderita de España, junto a una lámpara cálida", "Tapas y banderita", None))}
<p>Lo mejor no era el idioma, sino lo que pasaba alrededor. Recomendaciones de dónde comer, de qué barrio evitar, de cómo sobrevivir a la burocracia italiana. Y, sobre todo, la sensación de que, aunque estuviera lejos, cada miércoles tenía un sitio donde me esperaban.</p>

<h2>Hasta diciembre</h2>
<p>Seguí yendo hasta casi el final de la estancia. Ya en diciembre, con el abrigo puesto y la maleta casi hecha, la última quedada: los mismos sofás, la misma banderita y bastantes caras que en septiembre no conocía y que ahora ya son amigos.</p>
{foto("2025-milan-aperitivo-diciembre", "Un grupo de once personas en sofás alrededor de una mesa baja con cañas y tapas, delante de una cortina oscura", "Diciembre: la última", ancha=True)}
<p class="remate">En la Working Holiday aprendí que en un sitio nuevo lo primero es encontrar a tu gente. En Milán la encontré un miércoles a las siete, hablando español.</p>
"""


CUERPOS_VIAJES["milan-los-miercoles-de-aperitivo"] = cuerpo_aperitivo_2025


def cuerpo_armani_2025():
    return f"""
<p>Hay casualidades que pesan. El jueves 4 de septiembre, tres días después de que yo llegara a Milán, murió Giorgio Armani, a los 91 años. Y Milán, la ciudad que él vistió durante medio siglo, se quedó en silencio.</p>
<p>Su familia y su empresa abrieron una capilla ardiente el sábado y el domingo en el Armani/Teatro, en la via Bergognone: un edificio de hormigón que levantó el arquitecto japonés Tadao Ando dentro de una antigua fábrica de chocolate. Hoy, domingo, último día, voy yo también. Para alguien que da clases de marketing de moda y escribe una tesis sobre el lujo, no ir no era una opción.</p>

<h2>Despedir al «re Giorgio»</h2>
<p>La cola empieza en la calle y avanza despacio y en silencio. Hay de todo: gente de la moda vestida de negro, estudiantes, señoras mayores con flores, turistas que se han enterado esa mañana. Dentro, todo es sobrio, como él: luz baja, hormigón desnudo y ni una estridencia. Se pasa, se mira, se agradece y se sigue. Pocas veces he sentido tanto respeto en un lugar lleno de desconocidos.</p>

<h2>Veinte años de alta costura</h2>
<p>Justo al lado, en el Armani/Silos, el museo que el propio Armani creó en un antiguo almacén de grano, seguía abierta la exposición «Giorgio Armani Privé 2005–2025. Vent'anni di Alta Moda». La había comisariado él mismo para celebrar los veinte años de su línea de alta costura. Verla esos días, con su nombre en la puerta y él recién despedido a unos metros, tenía algo de testamento.</p>
{foto("2025-09-07-armani-cartel", "El rótulo de la exposición Giorgio Armani Privé 2005–2025 Vent'anni di Alta Moda sobre unas puertas de cristal translúcido", "Privé, 2005–2025", vertical=True)}

<h2>Luna y estrellas</h2>
<p>Las salas están casi a oscuras y cada vestido tiene su propio foco, como si fuera un actor sobre el escenario. En una, una luna creciente de alabastro ilumina un vestido marfil con hombros esculpidos y otro de lentejuelas cortado al bies. Más allá, un vestido negro de tul con lunares plateados, mangas abullonadas y un tocado diminuto parece salido de una película de los años cincuenta.</p>
{pareja(("2025-09-07-armani-luna", "Dos vestidos marfil, uno de hombros esculpidos y otro de lentejuelas asimétrico, junto a una luna creciente iluminada", "La luna", None), ("2025-09-07-armani-lunares", "Un vestido negro de tul con lunares plateados, mangas abullonadas y un pequeño tocado", "Lunares de plata", None))}
{pareja(("2025-09-07-armani-luna-cerca", "Un vestido marfil de hombros esculpidos con una cola de lentejuelas y un collar dorado, junto a una luna creciente", "Hombros esculpidos", None), ("2025-09-07-armani-cruzado", "Un vestido largo marfil cruzado y bordado, con cuatro broches cuadrados de cristal", "El esmoquin hecho vestido", None))}

<h2>Vestidos con historia</h2>
<p>Algunas piezas llevan una placa con nombre propio. Un vestido de terciopelo negro con hileras de perlas que llevó Cate Blanchett en el Festival de Venecia de 2019. Otro, negro y blanco, con una curva que se abre en la cadera y un broche en forma de insecto, que lució Nicole Kidman en los Critics' Choice Awards ese mismo año. Verlos sin la actriz dentro, quietos, permite fijarse en lo que nunca se ve en la alfombra roja: las costuras, el peso, el trabajo de cientos de horas.</p>
{pareja(("2025-09-07-armani-blanchett", "Un vestido largo de terciopelo negro con hileras horizontales de perlas y cristales", "Venecia, 2019", None), ("2025-09-07-armani-kidman", "Un vestido negro y blanco palabra de honor con una apertura curva en la cadera y un broche de cristal en forma de insecto", "Critics' Choice, 2019", None))}

<h2>Bordado, bordado y bordado</h2>
<p>Si algo se repite en toda la exposición es el bordado. Perlas cosidas una a una formando una malla, capas de tul con miles de cristales, flecos que caen hasta el suelo como lluvia de plata, rosa o azul. Y entre tanto vestido, la otra obsesión de Armani: el pantalón. Un traje negro de lentejuelas con volantes en los puños, y un top plateado con un pantalón ancho de terciopelo, que es pura esencia de la casa.</p>
{pareja(("2025-09-07-armani-perlas", "Un vestido largo hecho de una malla de perlas y cristales, con un turbante bordado", "Una malla de perlas", None), ("2025-09-07-armani-capa", "Un vestido plateado de cristales con una capa transparente de tul bordado", "La capa", None))}
{foto("2025-09-07-armani-plata", "Tres vestidos blancos y plateados bordados, uno con un dragón en relieve, en una sala oscura", "En fila", vertical=True)}
{pareja(("2025-09-07-armani-traje-negro", "Un traje de chaqueta y pantalón negro cubierto de lentejuelas, con volantes en los puños", "El pantalón, siempre", None), ("2025-09-07-armani-top-plata", "Un top plateado bordado de manga corta con un pantalón ancho de terciopelo negro y una boina", "Plata y terciopelo", None))}
<p>En otra sala, la luz se vuelve verde lima y aparece un vestido de tul negro y amarillo con un corpiño de cristales tallados, enorme, casi una escultura. Y después, un dragón bordado en dorado y verde que trepa por un vestido de lentejuelas, guiño a esa fascinación por Asia que Armani tuvo toda la vida.</p>
{pareja(("2025-09-07-armani-verde", "Un vestido de tul negro y amarillo con un corpiño de cristales tallados, junto a otros vestidos amarillos en una sala verde", "Verde lima", None), ("2025-09-07-armani-dragon", "Un vestido de lentejuelas oscuras con un dragón bordado en dorado y verde que sube por el cuerpo", "El dragón", None))}
{pareja(("2025-09-07-armani-flecos-rosa", "Un vestido de flecos de cuentas rosas y verdes que caen sobre una falda de cintas", "Primavera-verano 2020", None), ("2025-09-07-armani-flecos-azul", "Un vestido de flecos rojos y azules con un sombrero de lentejuelas y pendientes de borla", "Rojo y azul", None))}
{pareja(("2025-09-07-armani-flecos-plata", "Un vestido de tirantes cubierto de flecos plateados que terminan en lentejuelas negras", "Lluvia de plata", None), ("2025-09-07-armani-flor", "Un vestido bordado iridiscente con escote en V, ribete negro y una gran flor negra en la cintura", "La flor negra", None))}
<h2>Salas de color</h2>
<p>Algunas salas cambian de luz según el color de lo que guardan. En la azul, un vestido de satén gris azulado con un corpiño de cristales negros y un velo de cuentas, y otro de tul en volantes, como una nube de tormenta. Cerca, una sombrilla de fibra que hace de sombrero sobre un conjunto bordado de olas japonesas, y un vestido con cañas de bambú plateadas sobre seda azul.</p>
{pareja(("2025-09-07-armani-azul-satin", "Un vestido largo de satén gris azulado con corpiño de cristales negros y un velo de cuentas, sobre un fondo azul", "Otoño-invierno 2012-13", None), ("2025-09-07-armani-azul-volantes", "Un vestido de escote profundo con una falda enorme de volantes de tul azul grisáceo, sobre un fondo azul", "Una nube de tul", None))}
{pareja(("2025-09-07-armani-sombrilla", "Un conjunto bordado con motivo de olas y pantalón de satén, con un enorme sombrero en forma de sombrilla", "Primavera-verano 2024", None), ("2025-09-07-armani-bambu", "Un vestido palabra de honor de seda azul con cañas de bambú bordadas en plata", "Bambú de plata", None))}
<p>Y luego, la sala rosa: un vestido de tul marfil bordado de flores en rosa y azul, y una fila de vestidos fucsia, el primero hecho de decenas de volantes diminutos cubiertos de cuentas.</p>
{pareja(("2025-09-07-armani-rosa-bordado", "Un vestido largo de tul marfil con manga larga bordado de flores rosas y azules, sobre un fondo rosa", "Flores bordadas", None), ("2025-09-07-armani-sala-rosa", "Una fila de vestidos fucsia y rosas, el primero con decenas de volantes de tul bordado", "La sala rosa", None))}
{foto("2025-09-07-armani-marfil", "Un vestido sirena de raso marfil con aguas y un detalle curvo de cristales en el escote, sobre fondo negro", "Marfil", vertical=True)}

<h2>Rojo</h2>
<p>Y casi al final, el rojo. Un traje de chaqueta y falda de hombros esculpidos, con un broche de nácar y una borla; un vestido de volantes rojos ribeteados de azul con un sombrero cónico; y, en un rincón, un vestido de hombros caídos con drapeado esculpido y un tocado negro inclinado. Rojo Armani, el golpe de color más fuerte de una exposición hecha sobre todo de negro, marfil y plata.</p>
{pareja(("2025-09-07-armani-rojo-escultura", "Un traje rojo de chaqueta y falda con hombros esculpidos, un broche de nácar y una borla roja", "Hombros esculpidos", None), ("2025-09-07-armani-rojo-volantes", "Un vestido de volantes rojos de lentejuelas ribeteados de azul, con un sombrero cónico rojo", "Volantes rojos", None))}
{foto("2025-09-07-armani-rojo", "Un vestido rojo brillante de hombros caídos con drapeado esculpido y un tocado negro inclinado, iluminado en una sala oscura", "Rojo", vertical=True)}
<p class="remate">Llegué a Milán para estudiar el lujo y, en mi primera semana, me tocó despedir a uno de los hombres que lo definieron. No se me ocurre una bienvenida más rara ni más significativa.</p>
"""


CUERPOS_VIAJES["milan-adios-a-giorgio-armani"] = cuerpo_armani_2025


def cuerpo_leonardo_2025():
    return f"""
<p>Viernes por la tarde, semana de trabajo terminada. Me tomo unas horas libres para algo que tenía pendiente desde que llegué: Leonardo3, un museo dedicado a las máquinas de Leonardo da Vinci, metido dentro de la Galleria Vittorio Emanuele II.</p>

<h2>La Galleria desde arriba</h2>
<p>El museo está en la planta de arriba, y desde una de sus ventanas se ve la Galleria como casi nunca se ve: el suelo de mosaicos con sus rosetas, los cafés con toldo, la riada de gente y, encima, la bóveda de hierro y cristal. Al fondo, el arco que da a la plaza del Duomo.</p>
{foto("2025-10-17-leonardo-galleria", "La Galleria Vittorio Emanuele II vista desde arriba, con el suelo de mosaicos, cafés, mucha gente y la bóveda de cristal", "La Galleria, desde arriba", vertical=True)}

<h2>Leonardo, inventor</h2>
<p>Lo que hace este museo es coger los dibujos de los códices de Leonardo, esas libretas llenas de bocetos y notas escritas al revés, en espejo, e intentar construir lo que dibujó. Algunos inventos están claros. Otros son interpretaciones, y los paneles lo explican con honestidad: aquí hay una hipótesis.</p>
<p>La sala principal es la de las máquinas voladoras. Del techo cuelgan alas de tela y madera con sus pilotos de madera tallada: uno de pie dentro de un armazón, moviendo las alas con brazos y piernas; otro tumbado bajo unas alas de murciélago. Leonardo pasó años estudiando el vuelo de los pájaros convencido de que el hombre podría volar con su propia fuerza. No funcionó, pero viéndolas aquí, casi te lo crees.</p>
{pareja(("2025-10-17-leonardo-volador", "Una máquina voladora con un piloto de madera de pie dentro de un armazón, con grandes alas de tela, colgada del techo", "Para volar con brazos y piernas", None), ("2025-10-17-leonardo-volador-2", "Varias máquinas voladoras de Leonardo colgadas del techo de una sala con molduras", "La sala de las alas", None))}

<h2>El león mecánico</h2>
<p>Y la estrella del museo: el león mecánico. Leonardo lo diseñó como regalo para el rey de Francia: un león que caminaba solo, se paraba, abría el pecho y dejaba ver un ramo de lirios, el símbolo de la monarquía francesa. Aquí lo han reconstruido a partir del Códice de Madrid. Por fuera, un león de bronce con la melena dorada en rizos. Por dentro, la mitad está al aire, para que se vean los engranajes de madera y el muelle que lo movían, y entre las patas, el ramo de lirios blancos.</p>
{foto("2025-10-17-leonardo-leon", "El león mecánico de Leonardo, de bronce con melena dorada, con un ramo de lirios blancos entre las patas", "El león mecánico", ancha=True)}
{pareja(("2025-10-17-leonardo-leon-engranajes", "El león mecánico de perfil con la mitad trasera abierta, mostrando engranajes de madera", "Los engranajes", None), ("2025-10-17-leonardo-leon-3", "El león mecánico visto de frente, con la sala del museo y un carro de cañones al fondo", "De frente", None))}

<h2>Guerra y robots</h2>
<p>Leonardo también trabajó para la guerra, y eso tiene su sala. Una bombarda múltipla: una especie de nave redonda con dieciséis cañones apuntando en todas direcciones, con la cubierta de madera suspendida encima para ver el mecanismo. Y su famoso soldado robot, una armadura con poleas y cuerdas por dentro capaz de mover los brazos y la cabeza. Una idea de hace más de quinientos años que hoy suena a ciencia ficción.</p>
{pareja(("2025-10-17-leonardo-bombarda", "Una maqueta de madera de una nave redonda con dieciséis cañones y la cubierta suspendida encima, en una sala azul", "La bombarda múltiple", None), ("2025-10-17-leonardo-soldado", "Una armadura medieval con dos alabardas cruzadas, reconstrucción del soldado robot de Leonardo", "El soldado robot", None))}
{foto("2025-10-17-leonardo-toro", "Una estructura metálica en forma de anillo hecha de módulos huecos, dentro de una vitrina", "Geometría", vertical=True)}

<h2>Música y la Última Cena</h2>
<p>En otra sala, roja, sus instrumentos musicales imposibles: una viola de teclado, un órgano, un tambor que se tensa solo, una gaita continua y hasta un dragón parlante de pelo. Encima, una frase suya: la música no puede llamarse otra cosa que la hermana de la pintura.</p>
{foto("2025-10-17-leonardo-musica", "Una pared roja con instrumentos musicales de madera diseñados por Leonardo, órganos, tambores y una rueda de flautas", "Instrumentos imposibles", ancha=True)}
<p>Y al final, una sorpresa: una reproducción a escala de la Última Cena, restaurada digitalmente con los colores que debió de tener cuando Leonardo la terminó, con la bóveda azul y los escudos de los Sforza encima. La original está a unas calles de aquí, en Santa Maria delle Grazie, y hay que reservar con mucha antelación para verla. Esta, al menos, se ve con calma y con los colores intactos.</p>
{foto("2025-10-17-leonardo-cena", "Una reproducción a gran escala de la Última Cena de Leonardo con colores vivos, bajo una bóveda azul con escudos dorados", "La Última Cena, con sus colores", ancha=True)}
<p class="remate">Leonardo vivió casi veinte años en Milán. Paseando por la ciudad, se nota que algo se quedó.</p>
"""


CUERPOS_VIAJES["milan-las-maquinas-de-leonardo"] = cuerpo_leonardo_2025


def cuerpo_duomo_2025():
    return f"""
<p>Llevo mes y medio en Milán y he pasado por delante del Duomo decenas de veces: de noche el primer día, camino de la Galleria, de vuelta de los aperitivos. Pero nunca había entrado de verdad. Hoy, sábado, toca la visita completa: catedral, zona arqueológica y museo.</p>
<p>La tarde cae dorada sobre el costado de la catedral. El mármol, que de día parece blanco, se vuelve color miel, y el bosque de agujas y estatuas se recorta contra un cielo azul limpísimo. Hay andamios en varias partes: el Duomo lleva en obras desde que se empezó, en 1386, y aquí se dice que nunca se terminará del todo.</p>
{foto("2025-10-18-duomo-fachada", "El costado del Duomo de Milán con sus agujas y estatuas iluminado por la luz dorada de la tarde, con andamios y gente en la plaza", "El Duomo, color miel", ancha=True)}
<p>En la plaza, junto al Palazzo Reale, hay una gran vitrina con el logo de los Juegos Olímpicos de invierno de Milán-Cortina 2026. Dentro de unos meses la ciudad será olímpica.</p>
{foto("2025-10-18-duomo-palazzo", "El Palazzo Reale junto al Duomo, con una vitrina de cristal con el logo rojo de Milán-Cortina 2026 en la plaza", "Rumbo a 2026", vertical=True)}

<h2>Dentro</h2>
<p>Entrar impresiona. Las columnas son enormes, coronadas por estatuas como si fueran capiteles, y la nave se pierde en la penumbra hacia arriba. Al fondo, el presbiterio, con el baldaquino y unos lienzos gigantes colgados de las columnas, y detrás, la vidriera del ábside encendida de colores.</p>
{foto("2025-10-18-duomo-presbiterio", "El presbiterio del Duomo de Milán con el altar, el baldaquino, grandes lienzos colgados de las columnas y la vidriera del ábside al fondo", "El presbiterio", vertical=True)}
<p>Las vidrieras merecen un rato largo. Cada ventanal es un cómic gigante: decenas de escenas pequeñas, una encima de otra, contando historias de la Biblia en azules, rojos y morados intensos. Con el sol de la tarde detrás, brillan.</p>
{pareja(("2025-10-18-duomo-vidriera", "Una enorme vidriera gótica del Duomo de Milán con decenas de escenas bíblicas en colores intensos", "Un cómic de cristal", None), ("2025-10-18-duomo-vidrieras", "Dos vidrieras del Duomo vistas desde abajo, separadas por una columna de piedra", "Dos más", None))}
<p>En un lateral, una urna de cristal con el cuerpo de un cardenal vestido de pontifical, con mitra y báculo. Es el beato Andrea Carlo Ferrari, arzobispo de Milán, que murió en 1921 y fue beatificado por Juan Pablo II. En la urna se lee que amó a su pueblo.</p>
{foto("2025-10-18-duomo-ferrari", "Urna de cristal con el cuerpo del beato cardenal Andrea Carlo Ferrari vestido con mitra y casulla dorada y roja", "El beato Ferrari", ancha=True)}

<h2>Debajo del Duomo</h2>
<p>Lo que no sabía es que bajo la catedral hay otra Milán. Una escalera baja a la zona arqueológica, donde están los restos del baptisterio de San Giovanni alle Fonti, del siglo IV: muros de ladrillo, suelos de mármol en damero y, en el centro, la pila bautismal octogonal. Según la tradición, aquí san Ambrosio bautizó a san Agustín. Estar de pie sobre un suelo de hace mil seiscientos años, con la catedral entera encima, da un poco de vértigo.</p>
{pareja(("2025-10-18-duomo-baptisterio", "La zona arqueológica bajo el Duomo, con muros de ladrillo, suelos de mármol y restos del baptisterio", "La otra Milán", None), ("2025-10-18-duomo-pila", "La pila bautismal octogonal del baptisterio de San Giovanni alle Fonti, rodeada de suelos de mármol", "La pila octogonal", None))}
<p class="remate">Salgo a la plaza con la tarde casi acabada. Queda la otra mitad de la visita: el museo, donde guardan lo que la catedral ha ido quitándose de encima en seis siglos.</p>
"""


def cuerpo_museo_duomo_2025():
    return f"""
<p>El Museo del Duomo está justo al lado de la catedral, dentro del Palazzo Reale. Aquí acaba todo lo que se ha ido retirando del templo a lo largo de los siglos para protegerlo: estatuas originales, gárgolas, vidrieras, tapices, y las piezas que se sustituyen por copias cuando la contaminación y la lluvia las desgastan.</p>

<h2>La catedral en pequeño</h2>
<p>La pieza que más me sorprende es una maqueta enorme de madera de la catedral, de varios metros, abierta por dentro para ver las naves. Se fue construyendo durante siglos, a la vez que el propio Duomo, para ir probando cómo quedaría. En la sala oscura, con sus agujas iluminadas, parece una catedral de verdad vista desde un avión.</p>
{foto("2025-10-18-duomo-maqueta", "Una gran maqueta de madera del Duomo de Milán con sus agujas, iluminada en una sala oscura", "La maqueta de madera", ancha=True)}

<h2>Gárgolas y santos</h2>
<p>Ver de cerca lo que normalmente está a cuarenta metros de altura cambia la escala de todo. Las gárgolas, que desde la plaza parecen detalles diminutos, son bestias de mármol del tamaño de una persona: un león que muerde el canalón, un monstruo con la boca abierta por donde salía el agua de lluvia.</p>
{foto("2025-10-18-duomo-garolas", "Dos gárgolas de mármol del Duomo: una cabeza de león que muerde un canalón y una bestia con las fauces abiertas", "Las gárgolas", ancha=True)}
<p>Y entre las estatuas, una que se queda conmigo: un hombre colgado boca abajo, atado de los tobillos, con unos troncos a sus pies. El mármol está trabajado con tanto detalle que se le ven los músculos tensos y los rizos del pelo.</p>
{foto("2025-10-18-duomo-estatua", "Una estatua de mármol de un hombre colgado boca abajo, atado de los tobillos, con troncos a sus pies, en una sala oscura", "Boca abajo", vertical=True)}

<h2>Los patios</h2>
<p>Al salir, los patios del Palazzo Reale. En uno, una cabeza gigante de una niña mirando al cielo ocupa casi todo el espacio, y detrás asoma el campanario octogonal de ladrillo de San Gottardo in Corte. En otro, a escala real, una réplica de la Madonnina, la virgen dorada que corona la aguja más alta del Duomo desde 1774. Desde la plaza se ve como un puntito de oro; aquí mide más que yo.</p>
{pareja(("2025-10-18-duomo-cabeza", "Una escultura gigante de una cabeza de niña mirando al cielo en un patio, con un campanario de ladrillo detrás", "Mirando arriba", None), ("2025-10-18-duomo-madonnina", "Una réplica dorada de la Madonnina del Duomo en un patio, con un campanario de ladrillo detrás", "La Madonnina, de cerca", None))}
<p class="remate">Mes y medio pasando por delante, y hasta hoy no sabía ni la mitad de lo que había dentro. Ni debajo.</p>
"""


CUERPOS_VIAJES["milan-dentro-del-duomo"] = cuerpo_duomo_2025
CUERPOS_VIAJES["milan-el-museo-del-duomo"] = cuerpo_museo_duomo_2025


def cuerpo_como_2025():
    return f"""
<p>Domingo. Me levanto temprano, cojo el coche y salgo de Milán hacia el norte. En menos de una hora la llanura se acaba de golpe y aparecen las montañas y, entre ellas, el lago de Como. Hoy no hay museos ni seminarios: hoy toca andar.</p>

<h2>Monte arriba</h2>
<p>Dejo el coche y empiezo a subir por un sendero de piedra metido en el bosque. Es otoño de verdad: el suelo está alfombrado de hojas secas de roble y castaño, las piedras tienen musgo y la luz entra a trozos entre los árboles. No hay casi nadie. Solo se oye el crujido de las hojas al pisar.</p>
{pareja(("2025-10-26-como-sendero", "Un sendero de piedras cubierto de hojas secas que sube entre árboles y musgo", "Hojas y piedra", None), ("2025-10-26-como-vista", "El lago de Como visto entre ramas desnudas, con un pueblo en la orilla y montañas al otro lado", "El primer asomo", None))}
<p>A medida que gano altura, el bosque se abre y el lago empieza a asomar entre las ramas. Abajo, un pueblo de tejados rojos pegado a la orilla, con la carretera colándose por túneles. Enfrente, una pared de montañas verdes que caen directas al agua.</p>
{pareja(("2025-10-26-como-espaldas", "Aitor de espaldas con mochila y gorra mirando el lago de Como desde un mirador del sendero", "Parada obligatoria", None), ("2025-10-26-como-perfil", "Aitor de perfil, con jersey granate y gorra, sonriendo con el lago de Como detrás", "Mereció la pena", None))}
{foto("2025-10-26-como-vista-pueblo", "Vista amplia del lago de Como con un pueblo a orillas del agua, una carretera y montañas al fondo", "El pueblo, a los pies", ancha=True)}

<h2>El lago entero</h2>
<p>Y entonces, un claro con hierba y una vista que corta la respiración: el lago casi entero, azul oscuro, con la península que lo divide en dos brazos y, al fondo, las montañas cada vez más altas. Un barco de línea cruza despacio dejando una estela blanca. Me siento un buen rato sin hacer nada más que mirar.</p>
{foto("2025-10-26-como-panoramica", "Panorámica del lago de Como desde lo alto, con la península central, los brazos del lago y montañas alrededor", "Desde arriba", ancha=True)}
{pareja(("2025-10-26-como-gorra", "Aitor de espaldas con gorra beige mirando el lago y el pueblo desde lo alto", "Contemplando", None), ("2025-10-26-como-barco", "El lago de Como azul oscuro con un barco cruzando y las montañas de la otra orilla", "El barco de línea", None))}
{foto("2025-10-26-como-barandilla", "Aitor apoyado en una barandilla de madera con el lago de Como y las montañas detrás", "En la barandilla", ancha=True)}
<p>Hacia el otro lado, en la ladera de enfrente, un pueblo de montaña colgado entre bosques que ya empiezan a ponerse rojizos, con su iglesia blanca en medio.</p>
{foto("2025-10-26-como-aldea", "Un pueblo de montaña con iglesia blanca en una ladera de bosques otoñales", "Pueblo colgado", ancha=True)}

<h2>Varenna</h2>
<p>La recompensa final llega al asomarme al otro lado: allí abajo, casi en vertical, Varenna. Un puñado de casas amarillas, naranjas y rosas apretadas en un saliente sobre el agua, con su campanario y sus cipreses. Desde aquí arriba parece una maqueta. Las lanchas dejan surcos en el agua azul.</p>
{pareja(("2025-10-26-como-varenna", "Varenna vista desde arriba, con casas de colores, un campanario y lanchas en el lago", "Varenna, a vista de pájaro", None), ("2025-10-26-como-aspillera", "El lago y una montaña vistos a través de una estrecha aspillera de piedra, con dos cipreses", "Por la aspillera", None))}
{foto("2025-10-26-como-varenna-lago", "Varenna en un saliente sobre el lago de Como, con una torre en la colina y grandes montañas al otro lado", "El lago desde lo alto de Varenna", ancha=True)}
<p>En lo alto de la colina, sobre el pueblo, hay una vieja torre de piedra. Me asomo por una de sus aspilleras y el paisaje cabe en una rendija: montaña, agua y dos cipreses. Al bajar, la tarde se nubla un poco y el lago se vuelve más oscuro, con los Alpes nevados asomando al fondo.</p>
{foto("2025-10-26-como-costa", "La orilla del lago de Como con pueblos en la ladera, acantilados y montañas al fondo bajo nubes blancas", "La vuelta", ancha=True)}
<p class="remate">Vuelvo a Milán con las piernas cansadas y la cabeza vacía, que era justo lo que necesitaba. Medio día en el lago y siento que me he ido mucho más lejos.</p>
"""


CUERPOS_VIAJES["lago-di-como-un-domingo-de-trekking"] = cuerpo_como_2025


def cuerpo_florencia_1_2025():
    return f"""
<p>Primer fin de semana largo desde que estoy en Milán, y me escapo tres días a Florencia. Es la ciudad del Renacimiento, de los Médici, de Miguel Ángel y Brunelleschi, y la tenía en la lista desde hace años. Para empezar con buen pie, me apunto a un free tour de mañana: nada como alguien que te cuente la ciudad para entender lo que estás viendo.</p>

<h2>Un arco para borrar el pasado</h2>
<p>El tour arranca en la Piazza della Repubblica, presidida por un arco triunfal enorme, color mostaza, con la fecha en números romanos: MDCCCXCV, 1895. La inscripción de arriba presume de que el antiguo centro de la ciudad fue rescatado de siglos de miseria y devuelto a una vida nueva. Lo que no dice es lo que hubo que derribar para conseguirlo: el viejo mercado y el antiguo gueto, arrasados cuando Florencia quiso parecer una capital moderna.</p>
{foto("2025-11-01-florencia-republica", "El arco triunfal de la Piazza della Repubblica de Florencia, color mostaza, con estatuas e inscripción, y gente paseando", "Piazza della Repubblica", vertical=True)}
<p>Muy cerca, metida en un patio, una torre redonda de piedra y ladrillo, con ventanas modernas abiertas en sus muros. Es de esos rincones que, sin el guía, habría pasado de largo: Florencia está llena de capas, una encima de otra.</p>
{foto("2025-11-01-florencia-torre", "Una torre redonda medieval de piedra y ladrillo en un patio rodeado de edificios color crema", "Capas de historia", vertical=True)}

<h2>La plaza del poder</h2>
<p>Llegamos a la Piazza della Signoria, el corazón político de la ciudad. El Palazzo Vecchio parece una fortaleza, con sus almenas y su torre altísima, y a sus pies la fuente de Neptuno: un dios de mármol blanco rodeado de figuras de bronce que se recuestan en el borde. Al fondo asoman las estatuas de la Loggia y la copia del David. Todo en una misma plaza.</p>
{foto("2025-11-01-florencia-signoria", "El Palazzo Vecchio con su torre y la fuente de Neptuno con figuras de bronce en la Piazza della Signoria", "Palazzo Vecchio y Neptuno", vertical=True)}

<h2>El Arno y algo inesperado</h2>
<p>Bajamos al río. El Arno baja marrón y crecido, con las casas de colores asomadas al agua sobre sus ménsulas de piedra y los puentes encadenados uno detrás de otro.</p>
{foto("2025-11-01-florencia-arno", "El río Arno con casas de colores en la orilla y un puente de piedra al fondo", "El Arno", vertical=True)}
<p>Y en el patio renacentista del Palazzo Strozzi, una sorpresa: dos figuras gigantes de madera, de unos seis metros, una de rodillas y otra inclinada sobre ella, mirándose a las manos. Es «The Message», de KAWS, inaugurada apenas unos días antes. Reinterpreta la Anunciación, la del ángel y la Virgen, en diálogo con la exposición de Fra Angelico que hay dentro. Solo que aquí lo que se sostiene entre las manos parece un móvil. Me encanta el contraste: un patio de 1500 y un mensaje de 2025.</p>
{foto("2025-11-01-florencia-kaws", "Dos esculturas gigantes de madera de KAWS, una arrodillada y otra inclinada, en el patio del Palazzo Strozzi", "The Message, de KAWS", vertical=True)}

<h2>El Duomo</h2>
<p>Y entonces, al doblar una esquina, la catedral. La fachada de Santa Maria del Fiore es un mosaico de mármol blanco, verde y rosa, tan recargada que cuesta saber dónde mirar. A su lado, el campanario de Giotto, del mismo traje. Abajo, una marea de gente. Aunque el cielo se ha nublado, impresiona igual.</p>
{foto("2025-11-01-florencia-duomo", "La fachada de mármol blanco, verde y rosa de la catedral de Florencia con el campanario de Giotto y mucha gente", "Santa Maria del Fiore", vertical=True)}

<h2>Florencia desde arriba</h2>
<p>Por la tarde cruzo el río y subo hacia el Piazzale Michelangelo. A mitad de camino, el Jardín de las Rosas, en terrazas sobre la ciudad, con la torre del Palazzo Vecchio y la cúpula asomando entre los tejados.</p>
{foto("2025-11-01-florencia-rosas", "Aitor apoyado en una barandilla en el Jardín de las Rosas con Florencia y la torre del Palazzo Vecchio detrás", "En el Jardín de las Rosas", vertical=True)}
<p>Y arriba, la postal: toda Florencia a los pies, el Arno, la torre del Palazzo Vecchio a la izquierda y, en el centro, la cúpula de Brunelleschi, enorme y rojiza, dominando un mar de tejados. Detrás, las colinas de la Toscana. Me quedo un buen rato mirando.</p>
{foto("2025-11-01-florencia-panoramica", "Vista de Florencia desde el Piazzale Michelangelo con el Arno, el Palazzo Vecchio y la cúpula del Duomo", "La postal", ancha=True)}
<p class="remate">Primer día y ya entiendo por qué la gente se enamora de esta ciudad. Esta noche, otro free tour: dicen que Florencia de noche cuenta otras historias.</p>
"""


CUERPOS_VIAJES["florencia-free-tour-de-manana"] = cuerpo_florencia_1_2025


def cuerpo_florencia_2_2025():
    return f"""
<p>Hoy es primer domingo de mes, y en Italia eso significa una cosa: los museos estatales son gratis. Los Uffizi, la Galería de la Academia, el Palazzo Pitti... todo. Así que el plan está claro: madrugar mucho, sacar las fotos antes de que llegue nadie y ponerme a la cola temprano.</p>

<h2>Florencia antes que nadie</h2>
<p>A primera hora, la plaza del Duomo está casi vacía. Ayer no se podía dar un paso; hoy, unos pocos madrugadores, un quiosco de postales abriendo y el mármol blanco, verde y rosa para mí solo. Es la misma fachada, pero sin la marea de gente parece otra.</p>
{pareja(("2025-11-02-florencia-duomo-sentado", "Aitor sentado en el suelo frente a la fachada del Duomo de Florencia y el campanario de Giotto a primera hora", "Primera hora", None), ("2025-11-02-florencia-duomo-pie", "Aitor de pie sonriendo frente a la fachada de mármol del Duomo de Florencia, con la plaza casi vacía", "La plaza para mí", None))}
{foto("2025-11-02-florencia-duomo-paseo", "Aitor caminando frente a la fachada del Duomo y el campanario de Giotto, con pocas personas en la plaza", "Sin colas, sin prisas", vertical=True)}
<p>Bajo hacia la Signoria, donde Neptuno sigue echando agua a primera hora frente al Palazzo Vecchio, y de ahí, a la cola de los Uffizi.</p>
{foto("2025-11-02-florencia-neptuno", "Aitor junto a la fuente de Neptuno y la fachada de piedra del Palazzo Vecchio en un día nublado", "Neptuno, de buena mañana", ancha=True)}

<h2>Los Uffizi</h2>
<p>Los Uffizi nacieron como oficinas, de ahí el nombre: los Médici los mandaron construir para la administración de la ciudad. Con el tiempo, la familia fue llenando los pasillos de su colección, y hoy es uno de los museos de pintura más importantes del mundo.</p>
<p>Los largos corredores están flanqueados de bustos y esculturas romanas. Un Augusto en mármol color miel, con la capa recogida en el hombro, me mira desde su pedestal. Más adelante, un grupo que no se olvida: Hércules agarrando del pelo a un centauro que grita con la boca abierta. Por encima, en el techo, decenas de retratos de personajes ilustres en fila.</p>
{pareja(("2025-11-02-florencia-augusto", "Busto romano de mármol color miel del emperador Augusto, con la inscripción AVGVSTVS en el pedestal", "Augusto", None), ("2025-11-02-florencia-hercules", "Escultura de mármol de Hércules luchando con un centauro que grita, en un corredor de los Uffizi", "Hércules y el centauro", None))}

<h2>Del oro al Renacimiento</h2>
<p>El recorrido empieza por lo más antiguo, y se nota. Una gran cruz pintada, de estilo bizantino, con un Cristo dorado de cuerpo alargado y, a los lados, pequeñas escenas de la Pasión. Todo es plano, simbólico, sin profundidad.</p>
<p>Unas salas después llega la «Adoración de los Magos» de Gentile da Fabriano, firmada abajo y fechada en mayo de 1423. Es un derroche de oro: coronas, brocados, espuelas y arneses de caballo en relieve. Y, sin embargo, ya hay paisaje al fondo, caballos, perros y una comitiva entera que serpentea por las colinas.</p>
{pareja(("2025-11-02-florencia-crucifijo", "Cruz pintada de estilo bizantino con un Cristo dorado y escenas de la Pasión a los lados", "La cruz pintada", None), ("2025-11-02-florencia-magos", "La Adoración de los Magos de Gentile da Fabriano en un gran marco dorado gótico", "Gentile da Fabriano, 1423", None))}
<p>Y entonces, el retrato que he visto mil veces en los libros: los duques de Urbino, de Piero della Francesca, frente a frente y de perfil sobre un paisaje infinito. Él, con su gorro rojo y esa nariz tan característica, siempre retratado por el mismo lado: según cuentan, perdió el ojo derecho en un torneo y por eso nunca se dejaba pintar por ese lado.</p>
{foto("2025-11-02-florencia-urbino", "El díptico de los duques de Urbino de Piero della Francesca, dos retratos de perfil enfrentados en un marco dorado", "Los duques de Urbino", vertical=True)}

<h2>Botticelli</h2>
<p>La sala de Botticelli es la que todo el mundo busca, y se entiende. Primero, «La Primavera»: un bosque de naranjos oscuro y, delante, Venus en el centro, las tres Gracias bailando a la izquierda, Mercurio apartando las nubes y, a la derecha, Céfiro atrapando a una ninfa que se transforma en Flora, con el vestido cubierto de flores. De cerca, cada flor del suelo está pintada una a una.</p>
{foto("2025-11-02-florencia-primavera", "La Primavera de Botticelli en su marco dorado, con figuras mitológicas en un bosque de naranjos", "La Primavera", ancha=True)}
{foto("2025-11-02-florencia-primavera-venus", "Detalle de Venus en la Primavera de Botticelli, con vestido blanco y manto rojo entre hojas oscuras", "Venus, de cerca", vertical=True)}
<p>Y al lado, «El nacimiento de Venus». La diosa de pie sobre la concha, con el pelo dorado al viento, los vientos soplando a la izquierda entre una lluvia de rosas y, a la derecha, una figura esperándola con un manto. Llevaba toda la vida viendo este cuadro en camisetas, imanes y anuncios. Tenerlo delante, a un par de metros, es otra cosa.</p>
{foto("2025-11-02-florencia-venus", "El nacimiento de Venus de Botticelli, con Venus sobre una concha, los vientos a la izquierda y una figura con manto a la derecha", "El nacimiento de Venus", ancha=True)}
{foto("2025-11-02-florencia-venus-detalle", "Detalle del nacimiento de Venus de Botticelli con la diosa sobre la concha y las rosas cayendo", "Sin cristal de por medio, casi", ancha=True)}

<h2>La Tribuna</h2>
<p>La Tribuna es una sala octogonal que parece un joyero: paredes de terciopelo rojo, una cúpula decorada con nácar y oro, un suelo de mármoles de colores y, en el centro de la escena, la Venus de Médici. Antiguamente era el corazón de la colección: aquí guardaban los Médici lo que más valoraban. No se puede entrar, solo asomarse, y quizá por eso impresiona más.</p>
{foto("2025-11-02-florencia-tribuna", "La Tribuna de los Uffizi, sala octogonal con paredes rojas, cúpula dorada, suelo de mármol y la Venus de Médici al fondo", "La Tribuna", vertical=True)}

<h2>Mármoles que se mueven</h2>
<p>Entre sala y sala, las esculturas vuelven a robar la atención. Un caballo encabritado de mármol, con las patas delanteras en el aire, junto a un ventanal. Al lado, una madre que levanta el manto al cielo mientras su hija pequeña se le agarra a las piernas: según la placa, es Níobe con su hija menor, a punto de perderlo todo por la venganza de los dioses. Y más allá, el Laocoonte, el sacerdote troyano y sus dos hijos estrangulados por serpientes. Es la copia que hizo Baccio Bandinelli del original que está en el Vaticano; su nombre aparece grabado en la base.</p>
{pareja(("2025-11-02-florencia-caballo", "Escultura de mármol de un caballo encabritado junto a un gran ventanal en los Uffizi", "El caballo", None), ("2025-11-02-florencia-niobe", "Escultura de mármol de Níobe levantando el manto mientras su hija pequeña se abraza a ella", "Níobe y su hija", None))}
{foto("2025-11-02-florencia-laocoonte", "El grupo escultórico del Laocoonte de Bandinelli, un hombre y dos jóvenes enredados por serpientes", "El Laocoonte de Bandinelli", vertical=True)}

<h2>Las ventanas</h2>
<p>Lo que nadie me había dicho es que los Uffizi tienen algunas de las mejores vistas de Florencia. Desde una ventana se ve el patio alargado del museo, con la cola de gente que ya da la vuelta, y al fondo la torre del Palazzo Vecchio con la cúpula del Duomo asomando. Me alegro de haber madrugado.</p>
<p>Desde otra, el Arno y el Ponte Vecchio, con sus casitas de colores colgadas sobre el agua y, por encima, el corredor que conectaba el Palazzo Vecchio con el Palazzo Pitti: el pasadizo por el que los Médici cruzaban la ciudad sin mezclarse con nadie.</p>
{pareja(("2025-11-02-florencia-patio", "El patio de los Uffizi visto desde arriba con una larga cola, la torre del Palazzo Vecchio y la cúpula del Duomo al fondo", "La cola, desde arriba", None), ("2025-11-02-florencia-ponte-vecchio", "El Ponte Vecchio sobre el Arno visto desde una ventana de los Uffizi, con el corredor por encima", "El Ponte Vecchio", None))}
{foto("2025-11-02-florencia-tejados", "Los tejados de Florencia desde una ventana de los Uffizi, con la cúpula del Duomo, el campanario de Giotto y la torre del Palazzo Vecchio", "Tejados, cúpula y torre", vertical=True)}
<p>Y casi al final, la terraza. Sale al aire libre justo encima de la Loggia dei Lanzi, rodeada de macetas con arbustos rojizos de otoño, y la torre del Palazzo Vecchio queda ahí mismo, a la altura de los ojos, con su reloj y los escudos pintados bajo las almenas.</p>
{pareja(("2025-11-02-florencia-terraza-aitor", "Aitor en la terraza de los Uffizi con el Palazzo Vecchio, su reloj y los escudos pintados detrás", "En la terraza", None), ("2025-11-02-florencia-terraza-torre", "La torre del Palazzo Vecchio vista desde la terraza de los Uffizi entre arbustos rojizos", "La torre, a la altura de los ojos", None))}
<p class="remate">Salgo de los Uffizi con la cabeza llena y apenas es mediodía. Pero hoy los museos son gratis, y el día no ha hecho más que empezar.</p>
"""


CUERPOS_VIAJES["florencia-domingo-en-los-uffizi"] = cuerpo_florencia_2_2025


def cuerpo_florencia_3_2025():
    return f"""
<p>Salgo de los Uffizi con hambre y con prisa: hoy los museos son gratis y no quiero desperdiciar la tarde. De camino, en una calle cerca del Duomo, me paro delante de una osteria que tiene en la puerta una rueda de queso enorme vaciada por dentro, con pasta enroscada en el fondo. El cartel anuncia la especialidad de la casa: pasta mezclada dentro de la rueda de pecorino con trufa fresca, 30 euros. Lo gracioso es que la rueda lleva grabado, bien grande, «Grana Padano». Al lado, unas garrafas gigantes de Chianti hacen de decoración.</p>
{foto("2025-11-02-florencia-queso", "Una rueda de queso vaciada con pasta dentro en la puerta de una osteria, con un cartel de pasta con trufa y botellas grandes de Chianti", "Pasta dentro del queso", vertical=True)}

<h2>La cola de la Academia</h2>
<p>La Galería de la Academia es el museo que más gente atrae de Florencia después de los Uffizi, y hoy, gratis, todavía más. Pero la cola avanza y, después de un rato, estoy dentro. Se recorre un pasillo largo flanqueado por esculturas inacabadas de Miguel Ángel, figuras que parecen querer salir del bloque de piedra, y al fondo, bajo una cúpula iluminada por arriba, aparece él.</p>

<h2>El David</h2>
<p>Lo había visto mil veces en fotos, en postales, en la copia de la Piazza della Signoria. Nada te prepara para el original. Mide más de cinco metros y, con el pedestal, hay que echar la cabeza atrás para verle la cara. Miguel Ángel lo esculpió con veintitantos años a partir de un bloque de mármol que otros escultores habían dejado abandonado por defectuoso.</p>
{foto("2025-11-02-florencia-david", "El David de Miguel Ángel bajo la cúpula de la Galería de la Academia, visto desde abajo", "El David", vertical=True)}
<p>Doy vueltas alrededor. De frente parece tranquilo, pero el gesto está en los detalles: el ceño fruncido, la mirada fija a la izquierda, la honda colgando del hombro, las venas de la mano derecha. Es el momento justo antes de la pelea con Goliat, no la victoria. Y por eso impresiona: está concentrado, calculando.</p>
{pareja(("2025-11-02-florencia-david-selfie", "Selfie de Aitor con el David de Miguel Ángel detrás", "Con él", None), ("2025-11-02-florencia-david-aitor", "Aitor de pie con jersey azul marino delante del David de Miguel Ángel", "Para dar escala", None))}
{foto("2025-11-02-florencia-david-aitor-2", "Aitor apoyado en la barandilla junto al pedestal del David, con la estatua elevándose detrás", "A sus pies", vertical=True)}
<p class="remate">Me cuesta irme. Pero la tarde sigue, el Palazzo Vecchio también es gratis hoy y queda a diez minutos andando.</p>
"""


def cuerpo_florencia_4_2025():
    return f"""
<p>Vuelvo a la Piazza della Signoria, que ahora, por la tarde, está llena hasta arriba. El sol se esconde detrás de la torre del Palazzo Vecchio y, delante, en la puerta, la copia del David hace guardia donde estuvo el original durante siglos. Después de ver el de verdad, este parece casi pequeño.</p>
{foto("2025-11-02-florencia-signoria", "El Palazzo Vecchio con su torre a contraluz y la plaza de la Signoria llena de gente", "La Signoria por la tarde", vertical=True)}

<h2>El salón de los Quinientos</h2>
<p>El Palazzo Vecchio sigue siendo el ayuntamiento de Florencia, pero buena parte se visita como museo. La joya es el Salone dei Cinquecento, que se construyó para reunir al Consejo de los Quinientos de la república. Desde la galería de arriba se ve entero: un techo artesonado de madera dorada con decenas de paneles pintados, paredes cubiertas por frescos enormes de batallas y, alrededor, esculturas de mármol de luchas y hazañas.</p>
<p>Los frescos son de Vasari. Y aquí viene la leyenda que más me gusta: debajo de uno de ellos podría estar escondida «La batalla de Anghiari», el mural que Leonardo empezó en esta misma sala y que nunca se ha encontrado. Vasari habría pintado encima, sin destruirlo. Nadie lo ha podido demostrar todavía.</p>
{foto("2025-11-02-florencia-salone", "El Salone dei Cinquecento del Palazzo Vecchio visto desde arriba, con techo dorado, frescos de batallas y sillas preparadas para un acto", "El salón de los Quinientos", vertical=True)}

<h2>El mundo entero en una sala</h2>
<p>La sala que más me sorprende es otra, pequeña y en penumbra: la de los mapas. Las paredes son armarios de madera cuyas puertas están pintadas con mapas de todo el mundo conocido en el siglo XVI, y en el centro hay un globo terráqueo gigante, más alto que una persona. Era el lugar donde los Médici guardaban sus tesoros, y lo decoraron como un atlas: había que tener el mundo bajo control, aunque fuera en pintura.</p>
{foto("2025-11-02-florencia-globo", "Un gran globo terráqueo antiguo en el centro de la sala de los mapas, rodeado de armarios con mapas pintados", "La sala de los mapas", vertical=True)}

<h2>Arriba de la torre</h2>
<p>Y luego, la subida a la torre. Escalones estrechos, pasadizos entre almenas y, arriba, la mejor vista que he tenido de Florencia. Hacia el norte, la cúpula de Brunelleschi y el campanario de Giotto sobresalen de un mar de tejados rojos, con las montañas detrás y nubes de tormenta encima. Justo abajo, la Signoria, con las sombrillas de las terrazas y la estatua ecuestre de Cosme I. Y hacia el río, el patio de los Uffizi visto desde el tejado, por donde esta mañana estaba yo haciendo cola.</p>
{foto("2025-11-02-florencia-torre-duomo-2", "Vista desde la torre del Palazzo Vecchio de la Piazza della Signoria, los tejados rojos y la catedral con su cúpula", "Florencia desde la torre", vertical=True)}
{pareja(("2025-11-02-florencia-torre-duomo", "La cúpula del Duomo y el campanario de Giotto sobre los tejados, vistos desde la torre del Palazzo Vecchio", "La cúpula, de frente", None), ("2025-11-02-florencia-torre-uffizi", "El patio alargado de los Uffizi visto desde lo alto de la torre del Palazzo Vecchio, entre tejados de teja roja", "Los Uffizi desde arriba", None))}

<h2>La Loggia y Neptuno</h2>
<p>Al salir, la Loggia dei Lanzi, al lado del palacio, es un museo al aire libre gratis siempre. Me quedo con el Hércules de Giambologna: el héroe con la maza levantada a punto de golpear al centauro Neso, al que tiene inmovilizado con la rodilla. Desde abajo, con la gente sentada en los bancos de piedra, parece que va a caer encima de alguien.</p>
<p>Y para terminar, Neptuno otra vez, rodeado de turistas. Detrás asoman dos torres: el campanario puntiagudo de la Badia Fiorentina y la torre almenada del Bargello. Esta mañana la plaza era mía; ahora es de todo el mundo.</p>
{pareja(("2025-11-02-florencia-hercules-neso", "Escultura de mármol de Hércules golpeando al centauro Neso en la Loggia dei Lanzi", "Hércules y Neso", None), ("2025-11-02-florencia-neptuno-torres", "La fuente de Neptuno en la Piazza della Signoria llena de gente, con dos torres medievales detrás", "Neptuno y las torres", None))}
<p class="remate">Uffizi, Academia y Palazzo Vecchio, y sin pagar una entrada. Las piernas empiezan a protestar, pero al otro lado del río queda un palacio más. Y hoy también es gratis.</p>
"""


CUERPOS_VIAJES["florencia-frente-al-david"] = cuerpo_florencia_3_2025
CUERPOS_VIAJES["florencia-el-palazzo-vecchio-por-dentro"] = cuerpo_florencia_4_2025


def cuerpo_florencia_5_2025():
    return f"""
<p>Cruzo el Ponte Vecchio y subo hasta el Palazzo Pitti, el último cartucho del domingo gratis. El palacio lo empezó a construir un banquero, Luca Pitti, para superar a los Médici, y acabaron comprándolo los propios Médici. Detrás tiene los Jardines de Boboli, que trepan por la colina.</p>

<h2>Boboli</h2>
<p>Empiezo por el jardín. Desde una de las terrazas, apoyado en el muro de piedra, se ve la ciudad entera al otro lado del río: la cúpula del Duomo, el campanario de Giotto y la torre del Palazzo Vecchio, a la que hace un rato estaba subido. Abajo, setos recortados y, para romper la postal, un aparcamiento lleno de coches.</p>
{pareja(("2025-11-02-florencia-boboli-mirador", "Aitor apoyado en un muro de piedra mirando Florencia desde los Jardines de Boboli, con la cúpula del Duomo al fondo", "Mirando la ciudad", None), ("2025-11-02-florencia-boboli-mirador-2", "Aitor sonriendo apoyado en el muro de Boboli con la cúpula del Duomo y la torre del Palazzo Vecchio detrás", "Desde Boboli", None))}
<p>Lo más raro del jardín es la Gruta Grande, de Buontalenti. Es como entrar en una cueva fingida: paredes que parecen estalactitas, pastores y animales que salen de la roca, frescos en la bóveda y, en las esquinas, figuras que parecen luchar por salir de la piedra, como los esclavos de Miguel Ángel que acababa de ver en la Academia. Al fondo, en otra sala, un grupo de mármol se adivina en la penumbra.</p>
{foto("2025-11-02-florencia-grotta", "El interior de la Gruta Grande de Buontalenti en Boboli, con paredes de falsas estalactitas, figuras y una fuente", "La Gruta Grande", ancha=True)}

<h2>Dentro del palacio</h2>
<p>Dentro, la Galería Palatina es otro mundo: salas con techos dorados y pintados, las paredes forradas de cuadros de arriba abajo y esculturas en medio. En la sala de la Ilíada, una de mármol me para en seco: una mujer con un bebé dormido en el hombro mientras enseña a leer a un niño que sostiene un pergamino. La mirada de ella, cansada y tierna a la vez, está tallada en piedra.</p>
{foto("2025-11-02-florencia-pitti-estatua", "Escultura de mármol de una mujer con un bebé dormido en brazos y un niño leyendo un pergamino, en una sala dorada del Palazzo Pitti", "En la sala de la Ilíada", vertical=True)}
<p>Desde una ventana se ve el patio del palacio, todo de piedra almohadillada, y detrás, el anfiteatro de Boboli subiendo por la colina. En el cristal se refleja una de las lámparas de la sala, y la foto sale como si la lámpara flotara sobre el jardín.</p>
{foto("2025-11-02-florencia-pitti-patio", "El patio del Palazzo Pitti visto desde una ventana, con el anfiteatro de Boboli al fondo y el reflejo de una lámpara en el cristal", "La lámpara que flota", vertical=True)}
<p>Y para acabar, la Sala Blanca: un salón de baile enorme, todo estuco blanco, con lámparas de cristal encendidas una detrás de otra y el suelo tan pulido que las refleja. Fuera ya es de noche. Me quedo un rato solo en medio, imaginando el ruido de un baile de corte.</p>
{foto("2025-11-02-florencia-sala-bianca", "La Sala Blanca del Palazzo Pitti, salón de estuco blanco con grandes lámparas de cristal encendidas y suelo brillante", "La Sala Blanca", vertical=True)}

<h2>De vuelta, de noche</h2>
<p>Vuelvo andando con las piernas destrozadas. En una fachada oscura, un foco ilumina una escultura pequeña: dos figuras de pie sobre una barca, una dorada y otra negra, como sombra una de la otra. No sé de quién es ni qué significa, pero es la última imagen de un día que no olvidaré.</p>
{foto("2025-11-02-florencia-noche-barca", "Escultura de dos figuras sobre una barca colgada en una fachada, iluminada por un foco en la noche", "La última imagen del día", vertical=True)}
<p class="remate">Cinco museos en un domingo, y ni un euro en entradas. Florencia me ha regalado el día.</p>
"""


CUERPOS_VIAJES["florencia-pitti-y-boboli"] = cuerpo_florencia_5_2025


def cuerpo_pisa_1_2025():
    return f"""
<p>Último día en la Toscana y toca la excursión obligada: Pisa. Después de dos días de nubes en Florencia, aquí me recibe un cielo azul sin una sola nube, de esos que hacen que el mármol blanco casi deslumbre.</p>

<h2>La plaza de los Milagros</h2>
<p>Se entra a la Piazza dei Miracoli por una puerta de la muralla y, de golpe, aparece todo a la vez sobre un césped verdísimo: el baptisterio redondo, la catedral y, al fondo, la torre. Tres edificios de mármol blanco con rayas grises, puestos sobre la hierba como piezas de un museo al aire libre. Por eso la llaman la plaza de los Milagros.</p>
{foto("2025-11-03-pisa-plaza", "El baptisterio de Pisa, la catedral y la torre inclinada sobre el césped de la plaza de los Milagros bajo un cielo azul", "Baptisterio, catedral y torre", ancha=True)}
{foto("2025-11-03-pisa-panoramica", "Panorámica de la plaza de los Milagros con el baptisterio, el Camposanto, el lateral de la catedral con andamios y la torre inclinada", "Todo de un vistazo", ancha=True)}
<p>El baptisterio es enorme, casi más que la catedral, con su cúpula de tejas rojas y una corona de pináculos góticos que parecen encaje de piedra. Me agacho en el borde del césped para hacerle la foto, aunque lo difícil es que entre entero.</p>
{foto("2025-11-03-pisa-baptisterio-aitor", "Aitor agachado en el césped de la plaza de los Milagros mirando el baptisterio de Pisa", "Frente al baptisterio", ancha=True)}

<h2>La catedral por dentro</h2>
<p>La fachada de la catedral es un pastel de arcos superpuestos, cuatro pisos de galerías de columnas una encima de otra. Dentro, las paredes siguen el juego de rayas blancas y negras, columnas de granito, un techo de casetones dorados y, en el ábside, un mosaico gigante de Cristo en majestad sobre fondo de oro. Del techo cuelga una lámpara de bronce que, según la leyenda, inspiró a Galileo a estudiar el péndulo viéndola oscilar.</p>
{pareja(("2025-11-03-pisa-duomo-fachada", "La fachada de la catedral de Pisa con sus galerías de arcos de mármol blanco bajo un cielo azul", "La fachada", None), ("2025-11-03-pisa-duomo-nave", "La nave de la catedral de Pisa con columnas, arcos de rayas, techo dorado y el mosaico de Cristo en el ábside", "El ábside dorado", None))}
<p>En un lateral, una capilla reservada para rezar, con el altar de mármol y una urna de plata, y junto al presbiterio, una Virgen bizantina rodeada de plata y decenas de velas eléctricas encendidas. Y en otra capilla, una urna de cristal con el cuerpo de san Ranieri, patrón de Pisa, rodeado de mármoles de colores y ángeles dorados.</p>
{pareja(("2025-11-03-pisa-duomo-capilla", "Capilla del Santísimo en la catedral de Pisa con arcos de rayas, mármoles y una urna de plata en el altar", "La capilla del Santísimo", None), ("2025-11-03-pisa-duomo-velas", "Velas eléctricas frente a un altar de la Virgen y el ábside con mosaico dorado en la catedral de Pisa", "Velas y oro", None))}
{foto("2025-11-03-pisa-ranieri", "Urna de cristal y mármol con los restos de san Ranieri sobre un altar entre estatuas y ángeles dorados", "San Ranieri", vertical=True)}

<h2>El baptisterio y el Camposanto</h2>
<p>Dentro del baptisterio, el espacio es enorme y casi vacío. En el centro, la pila bautismal octogonal, de mármol con incrustaciones y rosetones tallados, y encima un san Juan Bautista de bronce. A un lado, el púlpito de Nicola Pisano, lleno de figuras talladas en mármol, que el panel de al lado presenta como una de las joyas del lugar.</p>
{foto("2025-11-03-pisa-baptisterio-pila", "La pila bautismal octogonal de mármol del baptisterio de Pisa, con un san Juan Bautista de bronce encima y el púlpito tallado al fondo", "La pila del baptisterio", vertical=True)}
<p>Y luego, el Camposanto, el edificio largo y blanco que cierra la plaza por el norte y que casi todo el mundo pasa de largo. Es el antiguo cementerio monumental: un claustro gigantesco con arcos góticos calados que rodean un patio de césped, con cipreses asomando por detrás. Dentro de las galerías, el suelo está hecho de lápidas, y a los lados hay sarcófagos romanos, monumentos funerarios con estatuas de mármol y restos de frescos en las paredes. Cuentan que la tierra del patio la trajeron de Tierra Santa los cruzados. Es el rincón más silencioso de toda la plaza.</p>
{foto("2025-11-03-pisa-camposanto", "El patio de césped del Camposanto de Pisa, rodeado de galerías de arcos góticos de mármol blanco bajo un cielo azul", "El Camposanto", vertical=True)}
{pareja(("2025-11-03-pisa-camposanto-aitor", "Aitor de pie con gafas de sol en el patio del Camposanto, con las galerías góticas y una cúpula detrás", "En el claustro", None), ("2025-11-03-pisa-camposanto-galeria", "Galería del Camposanto con el suelo de lápidas, sarcófagos y monumentos funerarios con estatuas de mármol", "Un suelo de lápidas", None))}

<h2>La plaza de los Caballeros</h2>
<p>Antes de la torre, me escapo unos minutos al centro, a la Piazza dei Cavalieri. Es mucho más tranquila: el Palazzo dell'Orologio con su reloj y su campanita, la fachada llena de esgrafiados del Palazzo della Carovana y, en medio, la estatua de Cosme I de Médici, el que fundó la orden de caballeros que da nombre a la plaza. Hoy esos palacios son de la Scuola Normale, una de las universidades más exigentes de Italia. Pisa también es ciudad de estudiantes.</p>
{foto("2025-11-03-pisa-cavalieri", "La Piazza dei Cavalieri de Pisa con el Palazzo dell'Orologio, la estatua de Cosme I y el palacio con esgrafiados", "Piazza dei Cavalieri", ancha=True)}
<p class="remate">Vuelvo a la plaza de los Milagros. Tengo hora para subir a la torre.</p>
"""


def cuerpo_pisa_2_2025():
    return f"""
<p>La he visto en mil fotos y aun así, al tenerla delante, sorprende. La torre de Pisa está inclinada de verdad, y mucho. De pie a su lado, da la sensación de que se te va a venir encima.</p>
{foto("2025-11-03-pisa-torre", "La torre inclinada de Pisa, de mármol blanco con sus pisos de arcos, bajo un cielo azul", "La torre", vertical=True)}

<h2>Las fotos de rigor</h2>
<p>Alrededor, cientos de personas haciendo la misma pose: empujando la torre, sujetándola, apoyándose en ella. Juré que yo no la haría. Duré poco: acabo con las dos manos en el aire, empujándola como todo el mundo, y después posando, agachándome y sentándome en el suelo hasta que la torre sale bien torcida detrás.</p>
{pareja(("2025-11-03-pisa-torre-pose", "Aitor posando divertido delante de la torre inclinada de Pisa", "La pose", None), ("2025-11-03-pisa-torre-gafas", "Aitor con gafas de sol y jersey granate sobre los hombros delante de la torre de Pisa", "Con gafas", None))}
{pareja(("2025-11-03-pisa-torre-empujar", "Aitor empujando la torre de Pisa con las dos manos en la típica foto de perspectiva", "La foto que juré no hacer", None), ("2025-11-03-pisa-torre-sombra", "Aitor agachado mirando la torre inclinada de Pisa a contraluz", "Mirándola", None))}
{foto("2025-11-03-pisa-torre-sentado", "Aitor sentado en el suelo con la torre de Pisa inclinada detrás y la catedral con andamios a la derecha", "Sentado bajo la torre", vertical=True)}

<h2>Dentro de la torre</h2>
<p>Antes de subir, en la base hay un pequeño espacio sobre la historia del monumento. Un panel enorme con la fecha, AD 1173, el año en que empezó la construcción. Y en medio, dentro de una urna de metacrilato, un nivel óptico Zeiss: uno de los instrumentos con los que se ha ido midiendo cuánto gira la base de la torre. La torre empezó a inclinarse cuando aún la estaban construyendo, porque el suelo es blando, y durante siglos siguió cediendo hasta que a finales del siglo XX la cerraron para estabilizarla.</p>
{foto("2025-11-03-pisa-zeiss", "Un nivel óptico Zeiss dentro de una urna de metacrilato en la base de la torre de Pisa, con un panel que dice AD 1173", "El nivel Zeiss", vertical=True)}
<p>Por dentro, la torre es un cilindro hueco. Mirando hacia arriba se ve el tubo de piedra entero, con la luz entrando por arriba, y se nota la inclinación: el círculo de cielo no está justo encima. La escalera de caracol va por dentro del muro, con los escalones gastados en el centro por siglos de pisadas. Al subir, el cuerpo se va hacia un lado y luego hacia el otro. Es una sensación rara, como ir un poco mareado sin haber bebido.</p>
{pareja(("2025-11-03-pisa-torre-interior", "El interior hueco de la torre de Pisa visto desde abajo, un cilindro de piedra con luz entrando por arriba", "El tubo de piedra", None), ("2025-11-03-pisa-torre-rejas", "La plaza vista entre las columnas y la reja de una galería de la torre de Pisa", "Entre columnas", None))}

<h2>Las campanas</h2>
<p>Arriba del todo, en el campanario, están las campanas de bronce verdoso. Una lleva inscripciones en latín, y en el yugo de madera de otra está grabado el año 1890. Desde aquí se ve todo Pisa: los tejados rojos, el río, la llanura hasta el mar. Y abajo, en la plaza, la gente sigue empujando la torre para la foto, ahora del tamaño de hormigas.</p>
{pareja(("2025-11-03-pisa-campana", "Aitor sonriendo y tocando una gran campana de bronce con inscripciones en lo alto de la torre de Pisa", "La campana grande", None), ("2025-11-03-pisa-campana-1890", "Aitor junto a una campana de bronce bajo un arco de piedra, con el año 1890 grabado en el yugo de madera", "1890", None))}
<p>Al bajar, todavía me queda un último vistazo desde lo alto de un muro, con la torre entre los árboles, la catedral detrás y la cúpula del Camposanto al fondo. Y antes de despedirme de Pisa, ya de noche, un paseo por las calles del centro, con soportales, fachadas amarillas y contraventanas verdes, donde la ciudad vuelve a ser de sus estudiantes.</p>
{pareja(("2025-11-03-pisa-torre-jardin", "La torre inclinada de Pisa vista desde lo alto de un muro entre árboles, con la catedral y una cúpula al fondo", "El último vistazo", None), ("2025-11-03-pisa-noche", "Una calle del centro de Pisa de noche con soportales iluminados, fachadas amarillas y contraventanas verdes", "Pisa de noche", None))}
<p class="remate">Tres días en la Toscana: Florencia de pie y Pisa torcida. Bajo los escalones con una sonrisa tonta. Hay sitios que son exactamente como te los imaginabas, y aun así te ganan.</p>
"""


CUERPOS_VIAJES["pisa-la-plaza-de-los-milagros"] = cuerpo_pisa_1_2025
CUERPOS_VIAJES["pisa-subir-a-la-torre"] = cuerpo_pisa_2_2025


def cuerpo_roma_1_2025():
    return f"""
<p>Héctor y Manuela vienen a verme a Italia, y el punto de encuentro no podía ser otro: Roma. Cinco días por delante, del 20 al 24 de noviembre, en la ciudad que lleva casi tres mil años acumulando historia. Después de dos meses y medio viendo Italia casi siempre solo, se agradece tener con quién comentar cada piedra.</p>

<h2>El Coliseo</h2>
<p>Empezamos por donde empieza todo el mundo. El Coliseo aparece al final de la calle, entre pinos y farolas, más grande de lo que uno se imagina por mucho que lo haya visto en fotos. Los arcos del primer piso tienen ahora figuras blancas, como fantasmas de las estatuas que debieron de tener. Llevaba casi dos mil años esperando y aquí sigue, con el tráfico de Roma pasándole por delante como si nada.</p>
{foto("2025-11-20-roma-coliseo", "El Coliseo de Roma visto desde una calle con coches aparcados, farolas y pinos bajo un cielo nublado", "El Coliseo", ancha=True)}

<h2>El Foro y el Vittoriano</h2>
<p>Al lado, el Foro Romano: lo que fue el centro de la vida pública de Roma, hoy un campo de ruinas con columnas sueltas, piedras numeradas y templos a medio caer. Entre las columnas de granito rosa asoma, al fondo, una mole blanquísima que no pega nada con lo demás: el Vittoriano, el monumento a Víctor Manuel II, el primer rey de la Italia unificada. Los romanos lo llaman, con cariño o sin él, «la máquina de escribir».</p>
{foto("2025-11-20-roma-foro", "Columnas de granito rosa en el Foro Romano con una iglesia con cúpula y el Vittoriano blanco al fondo bajo un cielo de tormenta", "El Foro, con el Vittoriano al fondo", vertical=True)}
<p>Subimos sus escalinatas, con las banderas italianas ondeando a los lados, para la foto de los tres. Y desde arriba, la recompensa: el Coliseo al fondo de la avenida de los Foros Imperiales, los pinos piñoneros en primer plano y las ruinas del Foro a la derecha. Un cielo de tormenta encima que, por suerte, aguanta.</p>
{pareja(("2025-11-20-roma-vittoriano", "Tres amigos sonriendo en las escaleras del Vittoriano con banderas italianas a los lados", "Los tres, en el Vittoriano", None), ("2025-11-20-roma-vista-coliseo", "Vista desde el Vittoriano de la avenida de los Foros Imperiales, los pinos, las ruinas del Foro y el Coliseo al fondo", "El Coliseo desde arriba", None))}

<h2>La Bocca della Verità</h2>
<p>Bajando hacia el río, en el pórtico de Santa Maria in Cosmedin, está la Bocca della Verità: un disco de mármol enorme con la cara de un dios barbudo y la boca abierta. Dice la leyenda que, si metes la mano y mientes, te la muerde. Hay cola para comprobarlo. La mano sale entera, así que de momento sigo siendo una persona sincera.</p>
{foto("2025-11-20-roma-bocca", "Metiendo la mano en la Bocca della Verità, un gran disco de mármol con un rostro barbudo, junto a una pared rosada", "La prueba de la verdad", vertical=True)}

<h2>El Panteón</h2>
<p>El Panteón impresiona a cualquier hora. En el frontón, la inscripción famosa: M·AGRIPPA·L·F·COS·TERTIVM·FECIT, «lo hizo Marco Agripa, hijo de Lucio, cónsul por tercera vez». La gracia es que el edificio que vemos no es el de Agripa, sino el que reconstruyó el emperador Adriano un siglo después, que tuvo la elegancia de dejar el nombre del original. Dieciséis columnas de granito sostienen el pórtico, y dentro espera la cúpula de hormigón más grande de la Antigüedad, con su agujero abierto al cielo.</p>
{foto("2025-11-20-roma-panteon", "Frente al Panteón de Roma con sus columnas e inscripción de Agripa, con mucha gente en la plaza", "El Panteón", vertical=True)}
<p>De noche vuelve a ser otro. La plaza se llena de gente sentada en los escalones de la fuente, bajo un obelisco egipcio iluminado, y el pórtico se enciende como un decorado.</p>
{pareja(("2025-11-20-roma-panteon-noche", "El pórtico del Panteón iluminado de noche con sus columnas y la inscripción de Agripa", "El Panteón de noche", None), ("2025-11-20-roma-obelisco", "La fuente de la plaza del Panteón con su obelisco egipcio iluminada de noche y gente sentada en los escalones", "La fuente del obelisco", None))}

<h2>La Fontana di Trevi</h2>
<p>Y para acabar, la Fontana di Trevi. Aparece de golpe al salir de una calle estrecha, enorme, encajada contra la fachada de un palacio: Océano en el centro, sobre un carro en forma de concha tirado por caballos marinos y tritones, y el agua cayendo entre rocas talladas a una piscina turquesa. Hay que tirar la moneda de espaldas, con la mano derecha por encima del hombro izquierdo, para asegurarse de volver a Roma. Por si acaso, la tiramos.</p>
{foto("2025-11-20-roma-trevi", "La Fontana di Trevi iluminada de noche con la estatua de Océano, los caballos marinos y el agua turquesa", "La Fontana di Trevi", vertical=True)}
{foto("2025-11-20-roma-trevi-detalle", "Detalle de la Fontana di Trevi con Océano, un tritón con un caballo marino y las rocas talladas", "Océano y sus caballos", vertical=True)}

<h2>Pasta</h2>
<p>Y, por supuesto, cenamos pasta romana: cacio e pepe, solo queso pecorino y pimienta negra, y rigatoni con guanciale servidos en la misma sartén. Manuela hace la foto mientras Héctor levanta el pulgar. Primera noche en Roma y ya tenemos clara la prioridad del viaje.</p>
{foto("2025-11-20-roma-cena", "Tres amigos en una cena en un restaurante de Roma con un plato de cacio e pepe y dos sartenes de pasta", "Cena romana", ancha=True)}
<p class="remate">Coliseo, Foro, Panteón y Trevi en un mismo día. En Roma se camina sin parar, y cada esquina tiene dos mil años.</p>
"""


CUERPOS_VIAJES["roma-del-coliseo-a-la-fontana-di-trevi"] = cuerpo_roma_1_2025


def cuerpo_roma_2_2025():
    return f"""
<p>Segundo día en Roma, y por la mañana me escapo por mi cuenta a un sitio que tenía apuntado desde hace tiempo y que no es para todo el mundo: la cripta de los Capuchinos, debajo de la iglesia de Santa Maria della Concezione, en la via Veneto.</p>

<h2>Decorar con huesos</h2>
<p>Desde fuera parece una iglesia más. Pero se baja a un pasillo con varias capillas pequeñas, una detrás de otra, y todas están decoradas con lo mismo: huesos humanos. Los de los propios frailes capuchinos, miles de ellos, colocados durante siglos como si fueran estuco o yeserías barrocas.</p>
<p>En los techos, vértebras ensartadas forman guirnaldas, rosetones y arabescos; huesos largos dibujan arcos; y en el centro de una bóveda, un esqueleto entero sostiene una guadaña y una balanza. Las paredes son muros de calaveras apiladas, y en los nichos hay frailes enteros, momificados, vestidos todavía con su hábito marrón y un cordón a la cintura, con una cruz entre las manos. Delante, en el suelo de tierra, pequeñas cruces de madera.</p>
{foto("2025-11-21-roma-cripta-techo", "Una capilla de la cripta de los Capuchinos con el techo decorado con vértebras y huesos, un esqueleto en la bóveda, paredes de calaveras y frailes con hábito", "Un techo de vértebras", vertical=True)}
{pareja(("2025-11-21-roma-cripta-frailes", "Tres frailes capuchinos momificados con hábito y cruz entre huesos de pelvis apilados, con cruces de madera en el suelo", "Los frailes", None), ("2025-11-21-roma-cripta-calaveras", "Un muro de calaveras apiladas formando arcos, con tres frailes con hábito en los nichos y cruces delante", "Muro de calaveras", None))}
<p>Lo que podría ser macabro acaba siendo extrañamente sereno. Los capuchinos no lo hicieron para asustar, sino para recordar. Lo dice un cartel en una de las capillas, en varios idiomas: «Lo que vosotros sois, nosotros éramos; lo que nosotros somos, vosotros seréis». Salgo a la luz de la calle con esa frase dándome vueltas.</p>

<h2>El Coliseo de noche</h2>
<p>Por la tarde-noche llega la otra cara del día. Jordana y su familia han venido a pasar el fin de semana a Roma, y quedamos con ellos. Antes de cenar, paseo hasta el Coliseo, que de noche se enciende por dentro: los arcos de los pisos de arriba brillan en naranja, como faroles, y el empedrado mojado refleja la luz. Ayer lo vi entre coches y turistas; esta noche parece otro edificio.</p>
{pareja(("2025-11-21-roma-coliseo-noche", "El Coliseo de noche con los arcos iluminados en naranja y el empedrado mojado delante", "Los arcos encendidos", None), ("2025-11-21-roma-coliseo-noche-2", "El Coliseo iluminado de noche visto entre árboles", "Entre los árboles", None))}

<h2>Cena en buena compañía</h2>
<p>Y la cena, en un restaurante lleno de limones colgando del techo, azulejos azules y ristras de guindillas. Siete alrededor de una mesa larga, risas, selfie torcido para que quepamos todos y la sensación de estar en casa aunque estemos a dos mil kilómetros.</p>
{foto("2025-11-21-roma-cena-jordana", "Selfie de siete personas sonriendo alrededor de una mesa en un restaurante decorado con limones, plantas y azulejos azules", "Siete a la mesa", ancha=True)}
<p class="remate">Por la mañana, calaveras que te recuerdan que todo se acaba. Por la noche, una mesa llena de gente querida. No se me ocurre mejor manera de entender el mensaje de los frailes.</p>
"""


CUERPOS_VIAJES["roma-la-cripta-de-los-capuchinos"] = cuerpo_roma_2_2025


def cuerpo_roma_3_2025():
    return f"""
<p>Sábado, y hoy toca hacer turismo todos juntos. Somos un grupo grande y Roma se pone de nuestra parte: nubes que van y vienen, pero sin una gota de lluvia.</p>

<h2>Trevi y la plaza de España</h2>
<p>Volvemos a la Fontana di Trevi, ahora de día. Sin los focos de la otra noche el travertino parece más blanco y el agua, todavía más turquesa. Entre bromas y risas, la foto de rigor apoyados en la barandilla, con Océano detrás.</p>
{pareja(("2025-11-22-roma-trevi", "Aitor de perfil junto a la Fontana di Trevi de día, con el agua turquesa y la fachada del palacio", "Trevi, de día", None), ("2025-11-22-roma-trevi-risas", "Aitor riéndose con una amiga apoyados en la barandilla de la Fontana di Trevi", "Risas en Trevi", None))}
<p>De ahí, a la escalinata de la plaza de España, coronada por la iglesia de Trinità dei Monti, con sus dos torres, el obelisco delante y una palmera a un lado. Está prohibido sentarse en los escalones (te multan), así que la foto sentado dura lo justo para hacerla.</p>
{foto("2025-11-22-roma-espana-sentado", "Aitor sentado en la escalinata de la plaza de España con la iglesia de Trinità dei Monti y el obelisco detrás", "La escalinata", vertical=True)}
{pareja(("2025-11-22-roma-espana-bajando", "Aitor bajando la escalinata de la plaza de España bajo un cielo con nubes", "Bajando", None), ("2025-11-22-roma-espana-pie", "Aitor sonriendo de pie en la escalinata de la plaza de España", "A mitad de camino", None))}
<p>Cruzando el Tíber hacia el Vaticano, el río baja tranquilo y quieto como un espejo, con un puente de piedra y, al fondo, la cúpula de San Pedro asomando entre los edificios.</p>
{foto("2025-11-22-roma-tiber", "El río Tíber con un puente de piedra reflejado en el agua y la cúpula de San Pedro al fondo", "El Tíber", vertical=True)}

<h2>Los Museos Vaticanos</h2>
<p>Los Museos Vaticanos son kilómetros de salas, y lo mejor es dejarse llevar. La Galería de los Mapas es un pasillo larguísimo con el techo entero dorado y pintado y, en las paredes, mapas gigantes de las regiones de Italia del siglo XVI, en verdes y azules. Uno se queda mirando hacia arriba y casi se choca con el de delante. La selfie de grupo, aquí, era obligada.</p>
{foto("2025-11-22-roma-mapas", "Aitor caminando por la Galería de los Mapas de los Museos Vaticanos, con el techo dorado y mapas en las paredes", "La Galería de los Mapas", vertical=True)}
{pareja(("2025-11-22-roma-mapas-aitor", "Aitor de pie en la Galería de los Mapas, con el suelo de mármol geométrico y el techo dorado", "Mirando atrás", None), ("2025-11-22-roma-mapas-grupo", "Selfie de Aitor con tres amigas en la Galería de los Mapas", "La selfie de grupo", None))}
<p>Después, las Estancias de Rafael. En la sala de Constantino, una pared entera es una batalla: la del puente Milvio, caballos, soldados y cadáveres en el río. Y en el techo, un trampantojo que engaña al ojo: parece que mires hacia arriba a otra sala con columnas, y en el centro un crucifijo sobre un pedestal con una estatua pagana rota a sus pies.</p>
{pareja(("2025-11-22-roma-constantino", "La sala de Constantino en las Estancias de Rafael, con el fresco de una gran batalla y el techo pintado", "La sala de Constantino", None), ("2025-11-22-roma-techo", "Techo de la sala de Constantino con un trampantojo de arquitectura y un crucifijo en el centro", "El techo que engaña", None))}

<h2>La Pinacoteca</h2>
<p>En la Pinacoteca me paro delante de una Natividad renacentista: la Virgen y san José arrodillados ante el Niño, ángeles con alas de colores y, al fondo, la comitiva de los Reyes Magos acercándose por un paisaje azulado. En otra sala, un ángel de barro sin terminar, con las alas a medio hacer, entre dos cuadros enormes. Y una Piedad de Miguel Ángel iluminada desde un lado, la Virgen joven con su hijo muerto sobre las rodillas.</p>
{pareja(("2025-11-22-roma-natividad", "Aitor mirando una gran pintura renacentista de la Natividad con ángeles y los Reyes Magos al fondo", "Una Natividad", None), ("2025-11-22-roma-angel", "Aitor junto a un ángel de barro arrodillado entre dos grandes cuadros barrocos", "El ángel de barro", None))}
{foto("2025-11-22-roma-piedad", "Una Piedad de mármol blanco iluminada de lado, la Virgen con Cristo muerto sobre las rodillas", "La Piedad", vertical=True)}
<p>Fuera, en la terraza, cae la tarde sobre los jardines del patio de la Pinacoteca. Una gaviota se planta en el muro, muy digna, con la cúpula de San Pedro detrás, como si posara.</p>
{foto("2025-11-22-roma-gaviota", "Una gaviota en un muro con los jardines vaticanos y la cúpula de San Pedro al atardecer", "La gaviota que posa", vertical=True)}
{pareja(("2025-11-22-roma-patio-aitor", "Aitor apoyado en un muro sobre el jardín con una fuente y el edificio de la Pinacoteca", "Sobre el jardín", None), ("2025-11-22-roma-pinacoteca", "Aitor de espaldas mirando el edificio de la Pinacoteca y su jardín al atardecer", "La Pinacoteca por fuera", None))}
<p>Y para salir, la escalera de caracol: una doble espiral que gira y gira hacia abajo, con la barandilla de bronce labrado. Desde arriba parece una concha.</p>
{foto("2025-11-22-roma-escalera", "La escalera de caracol de los Museos Vaticanos vista desde arriba, con gente bajando en espiral", "La espiral", vertical=True)}
<p class="remate">Salimos con los pies destrozados y la tarde ya caída. Pero nos queda lo mejor: Roma de noche.</p>
"""


def cuerpo_roma_4_2025():
    return f"""
<p>Al salir de los museos ya es de noche, y damos la vuelta para ver San Pedro por fuera. La plaza está casi vacía y el empedrado brilla de lo mojado. La basílica, toda iluminada, con la cúpula de Miguel Ángel encendida como un farol y el obelisco en medio. Y alrededor, la columnata de Bernini, esos dos brazos que, según dicen, quieren abrazar a quien llega.</p>
{foto("2025-11-22-roma-san-pedro", "La basílica de San Pedro iluminada de noche con la cúpula, el obelisco y la plaza con vallas", "San Pedro de noche", ancha=True)}
{foto("2025-11-22-roma-columnata", "La columnata de Bernini iluminada de noche con la basílica de San Pedro a la derecha", "La columnata", ancha=True)}
<p>Bajando por la via della Conciliazione, la avenida que va en línea recta de la plaza hasta el río, me giro para la última foto con la cúpula detrás.</p>
{foto("2025-11-22-roma-conciliazione", "Aitor sonriendo en la via della Conciliazione de noche con la basílica de San Pedro iluminada al fondo", "La cúpula, al fondo", vertical=True)}

<h2>Castel Sant'Angelo</h2>
<p>Y al final de la avenida, el Castel Sant'Angelo, encendido en naranja contra el cielo negro. Empezó siendo el mausoleo del emperador Adriano, luego fue fortaleza y refugio de los papas, y arriba del todo lo corona un ángel de bronce con la espada. Se llega por el puente de Sant'Angelo, flanqueado de ángeles de mármol, cada uno con un instrumento de la Pasión en las manos.</p>
{foto("2025-11-22-roma-santangelo", "Aitor sonriendo en el puente de Sant'Angelo con el castillo iluminado en naranja detrás", "Castel Sant'Angelo", vertical=True)}
{pareja(("2025-11-22-roma-santangelo-espaldas", "Aitor de espaldas en el puente mirando el Castel Sant'Angelo iluminado y los ángeles de mármol", "Mirando el castillo", None), ("2025-11-22-roma-santangelo-2", "Aitor en el puente de Sant'Angelo de noche con el castillo y dos ángeles detrás", "Entre ángeles", None))}
<p class="remate">Un día entero de turismo, de Trevi al Vaticano y del Vaticano al castillo, y todos juntos. Roma de noche tiene algo que no tiene de día: parece que es solo tuya.</p>
"""


CUERPOS_VIAJES["roma-un-dia-en-el-vaticano"] = cuerpo_roma_3_2025
CUERPOS_VIAJES["roma-san-pedro-y-sant-angelo-de-noche"] = cuerpo_roma_4_2025


def cuerpo_milan_freetour_2025():
    return f"""
<p>Llevo tres meses en Milán y me doy cuenta de que la conozco a trozos: la Bocconi, el Duomo, los Navigli de los aperitivos. Así que hoy, martes, me apunto a un free tour con Rebeca, una amiga que he conocido aquí. El día amanece gris y húmedo, de ese invierno milanés que se pega a los huesos, pero ir con alguien lo hace mucho más llevadero.</p>

<h2>Un dedo frente a la Bolsa</h2>
<p>Empezamos en la Piazza Affari, delante de la Bolsa de Milán, un edificio enorme de piedra con columnas y estatuas. Y justo delante, sobre un pedestal, una mano gigante de mármol blanco con todos los dedos cortados menos uno: el del medio. Es una obra de Maurizio Cattelan, y su título oficial es «L.O.V.E.». Cada uno la interpreta como quiere, pero que esté mirando fijamente a la Bolsa no parece casualidad. El guía nos cuenta que la ciudad la aceptó como algo temporal y que ahí sigue.</p>
{pareja(("2025-12-02-milan-borsa", "La fachada de la Bolsa de Milán con columnas, pancartas y la escultura de mármol de una mano con el dedo corazón levantado delante", "La Bolsa", None), ("2025-12-02-milan-dedo", "La escultura de mármol L.O.V.E. de Cattelan, una mano con el dedo corazón levantado, frente a la Bolsa", "L.O.V.E.", None))}

<h2>La Milán romana</h2>
<p>Lo que más me sorprende del tour es descubrir que bajo esta ciudad moderna hay una capital imperial. En una esquina, entre edificios de oficinas, aparece de golpe un solar con ruinas de ladrillo y piedra de río, muros curvos y suelos de canto rodado: los restos del palacio imperial. Milán fue durante un tiempo una de las capitales del Imperio romano. Al fondo, una torre medieval de ladrillo, la de los Gorani, que sobrevivió a todo, incluidos los bombardeos de la Segunda Guerra Mundial.</p>
{pareja(("2025-12-02-milan-ruinas", "Ruinas romanas de ladrillo y canto rodado con muros curvos entre edificios modernos de Milán", "El palacio imperial", None), ("2025-12-02-milan-ruinas-2", "Las ruinas del palacio imperial romano con una torre medieval de ladrillo al fondo", "Entre oficinas", None))}
{foto("2025-12-02-milan-gorani", "La torre medieval de ladrillo de los Gorani con su tejado saliente, en una plaza moderna", "La torre de los Gorani", vertical=True)}

<h2>Sant'Ambrogio</h2>
<p>Seguimos hacia el templo de la Victoria, un monumento de mármol blanco dedicado a los milaneses caídos en la guerra, con un patio de lápidas alrededor y macetas de crisantemos amarillos en el camino mojado. Al lado, la Universidad Católica del Sagrado Corazón, por donde entran y salen estudiantes con paraguas.</p>
{pareja(("2025-12-02-milan-vittoria", "El templo de la Victoria de Milán, monumento de mármol a los caídos con una estatua en el centro y macetas de crisantemos amarillos", "A los caídos", None), ("2025-12-02-milan-cattolica", "La fachada de ladrillo de la Universidad Católica del Sagrado Corazón con su torre del reloj y estudiantes en la plaza", "La Cattolica", None))}
<p>Y justo detrás, la basílica de Sant'Ambrogio, la que más me gusta de todo Milán. Se entra por un atrio de ladrillo rojo con arcos y columnas, y el suelo de canto rodado dibuja estrellas. La fundó san Ambrosio, el patrón de la ciudad, en el siglo IV, el mismo que según la tradición bautizó a san Agustín en el baptisterio que vi bajo el Duomo. Todo encaja.</p>
{foto("2025-12-02-milan-santambrogio", "El atrio de ladrillo con arcos de la basílica de Sant'Ambrogio, con su campanario y el suelo de canto rodado", "Sant'Ambrogio", vertical=True)}

<h2>San Lorenzo, Sant'Eustorgio y la Darsena</h2>
<p>En San Lorenzo, la basílica está cubierta de andamios y de una lona con un anuncio gigante de relojes, una imagen muy de Milán: hasta la historia lleva publicidad. Delante, la estatua de bronce del emperador Constantino, con una paloma posada en la cabeza. Desde aquí, Constantino promulgó el edicto que permitió a los cristianos practicar su fe en libertad.</p>
{foto("2025-12-02-milan-sanlorenzo", "La basílica de San Lorenzo cubierta de andamios y una lona con publicidad, con la estatua de bronce del emperador Constantino delante", "Constantino y los relojes", ancha=True)}
<p>Un poco más abajo, Sant'Eustorgio, otra iglesia de ladrillo con un campanario puntiagudo, donde dicen que estuvieron guardadas las reliquias de los Reyes Magos. Y para terminar, la Darsena, el antiguo puerto de Milán, donde se juntan los canales. Hoy, con la niebla, el agua está quieta como un espejo, con patos en la orilla y los edificios amarillos reflejados. Sin el bullicio del aperitivo, parece otro sitio.</p>
{pareja(("2025-12-02-milan-eustorgio", "La fachada de ladrillo de la basílica de Sant'Eustorgio con su campanario puntiagudo en un día gris", "Sant'Eustorgio", None), ("2025-12-02-milan-darsena", "La Darsena de Milán en un día de niebla, con el agua quieta, patos en la orilla y edificios amarillos", "La Darsena con niebla", None))}
<p class="remate">Tres meses aquí y hoy, por fin, he entendido Milán por capas: la romana, la de san Ambrosio, la medieval y la que vende relojes. Y en buena compañía, que es como mejor se entiende una ciudad.</p>
"""


CUERPOS_VIAJES["milan-free-tour-con-rebeca"] = cuerpo_milan_freetour_2025


def cuerpo_venecia_1_2025():
    return f"""
<p>Me quedan pocas semanas en Italia y hay una ciudad que no me podía dejar: Venecia. Tres días, dos noches. Llegué ayer en tren desde Milán y, al cruzar el puente sobre la laguna, ya se notaba que esto iba a ser distinto a todo lo demás. Hoy toca el primer día entero.</p>

<h2>Bajar del tren y que la calle sea agua</h2>
<p>Lo primero que ves al salir de la estación es el Gran Canal. No hay coches, no hay autobuses: hay agua verde turquesa, lanchas de madera barnizada que pasan zumbando y, enfrente, la cúpula verde de San Simeone Piccolo con sus columnas. Es una entrada de película, y ni siquiera he empezado a caminar.</p>
{foto("2025-12-05-venecia-canal-grande", "El Gran Canal de Venecia con agua turquesa, una lancha de madera y la iglesia de San Simeone Piccolo con su cúpula verde", "La primera imagen", vertical=True)}
<p>Me pierdo por los callejones hacia San Marcos, cruzando puentecitos cada pocos minutos. Desde uno de ellos, un canal estrecho con casas naranjas y rosas, postes de amarre pintados de colores, una lancha de los carabinieri aparcada y una góndola avanzando despacio. Al fondo, un campanario blanco que está claramente torcido: el de la iglesia de los griegos. Después de Pisa, ya me fijo en todo lo que se inclina.</p>
{foto("2025-12-05-venecia-rio-greci", "Un canal estrecho de Venecia con casas de colores, postes de amarre, una lancha de los carabinieri, una góndola y un campanario inclinado al fondo", "Otro campanario torcido", vertical=True)}

<h2>El Palacio Ducal</h2>
<p>Empiezo por el sitio desde donde se gobernó Venecia durante siglos: el Palacio Ducal, la casa del dux. El patio es una mezcla rarísima: una pared de ladrillo rosado con ventanas góticas y almenas que parecen de encaje, galerías de arcos blancos en dos pisos, un pozo de bronce labrado en medio y, asomando por detrás, las cúpulas de la basílica de San Marcos. Con el sol de la mañana, el mármol brilla.</p>
{foto("2025-12-05-venecia-patio", "El patio del Palacio Ducal de Venecia con galerías de arcos, la fachada de ladrillo, un pozo de bronce y las cúpulas de San Marcos al fondo", "El patio del Palacio Ducal", ancha=True)}
{pareja(("2025-12-05-venecia-patio-pozo", "Un pozo de bronce labrado en el patio del Palacio Ducal, con arcos blancos y la cúpula de San Marcos detrás", "El pozo", None), ("2025-12-05-venecia-patio-2", "Las cúpulas de San Marcos y la fachada de mármol con reloj del patio del Palacio Ducal", "Las cúpulas asomando", None))}
<p>Para subir a las salas nobles se usa la Escalera de Oro, y el nombre se queda corto: la bóveda entera es estuco blanco y dorado, con medallones pintados, y al final de los escalones se abre una puerta a una sala todavía más dorada. Estaba pensada para impresionar a los embajadores que venían a ver al dux. Conmigo funciona.</p>
{foto("2025-12-05-venecia-scala-oro", "La Escalera de Oro del Palacio Ducal, con la bóveda de estuco dorado y dos personas a contraluz arriba", "La Escalera de Oro", vertical=True)}

<h2>Oro, oro y más oro</h2>
<p>Dentro, las salas donde se reunían los consejos de la República son cajas de oro. En una, las paredes están cubiertas de lienzos enormes de Tintoretto, con el dux arrodillado ante la Virgen y los santos, y entre dos de ellos un reloj de veinticuatro horas con números romanos. En otra, el techo es una retícula de marcos dorados tallados con pinturas de Veronés, y en medio, una cartela en latín: «Nunquam derelicta», nunca abandonada. Así se veía Venecia a sí misma.</p>
{pareja(("2025-12-05-venecia-reloj", "Una sala del Palacio Ducal con grandes lienzos de Tintoretto y un reloj de veinticuatro horas con números romanos entre ellos", "El reloj de veinticuatro horas", None), ("2025-12-05-venecia-techo", "Techo del Palacio Ducal con marcos dorados tallados, pinturas y una cartela que dice Nunquam derelicta", "Nunquam derelicta", None))}
<p>Y luego, la sala más grande de todas: la del Maggior Consiglio, donde se reunían cientos de nobles venecianos para votar. El techo es un tablero de marcos dorados con lienzos de batallas y alegorías, y toda la pared del fondo la ocupa «El Paraíso» de Tintoretto: una multitud de santos y ángeles girando alrededor de Cristo y la Virgen. Dicen que es una de las pinturas al óleo más grandes del mundo. No me cuesta creerlo.</p>
{foto("2025-12-06-venecia-sala-consiglio", "La sala del Maggior Consiglio del Palacio Ducal, con el techo de marcos dorados y el enorme Paraíso de Tintoretto en la pared del fondo", "El Paraíso de Tintoretto", vertical=True)}
<p>En una sala cercana sobrevive lo que hubo antes: los restos de un fresco del siglo XIV, también un Paraíso, de Guariento, que quedó destrozado en un incendio. Hoy se ve a trozos, como un puzle al que le faltan la mitad de las piezas, y aun así se adivinan los ángeles y los santos.</p>
{foto("2025-12-06-venecia-fresco", "Los restos de un gran fresco medieval muy dañado, con santos y ángeles dorados a trozos sobre una pared", "Lo que dejó el fuego", ancha=True)}
<p>Más arriba, la armería: caballeros con armadura completa montados en caballos, un bosque de alabardas y espadas detrás. La República no solo vivía de comerciar; también sabía defenderse.</p>
{pareja(("2025-12-05-venecia-armeria", "La armería del Palacio Ducal con armaduras de caballeros a caballo y filas de alabardas detrás de una vitrina", "La armería", None), ("2025-12-06-venecia-armeria-vitrina", "Una vitrina con espadas de empuñadura dorada, un peto de armadura y yelmos, uno forrado de terciopelo rojo con hojas de metal", "Espadas y yelmos", None))}

<h2>La laguna desde la ventana</h2>
<p>Y entonces una ventana se abre a la laguna. El sol bajo de diciembre lo pone todo a contraluz: la isla de San Giorgio Maggiore con su campanario y su cúpula recortados en negro, el agua brillando como si fuera de plata y dos góndolas pasando por delante. Me quedo apoyado un rato largo, sin prisa.</p>
{foto("2025-12-05-venecia-san-giorgio", "La laguna de Venecia a contraluz con la isla de San Giorgio Maggiore recortada, el sol brillando en el agua y góndolas", "San Giorgio a contraluz", ancha=True)}
<p>Desde otra ventana, la Riva degli Schiavoni: el paseo junto a la laguna lleno de gente, góndolas amarradas, las paradas del vaporetto y una grúa roja enorme recordando que Venecia también está siempre en obras.</p>
{foto("2025-12-06-venecia-riva", "La Riva degli Schiavoni vista desde el Palacio Ducal, con góndolas, paradas de vaporetto, gente paseando y una grúa roja", "La Riva desde arriba", vertical=True)}
<p class="remate">Salgo del palacio entendiendo por qué Venecia no se parece a ninguna otra ciudad: aquí el poder se construyó sobre el agua y se pintó de oro. Y todavía queda toda la tarde por delante.</p>
"""


CUERPOS_VIAJES["venecia-el-palacio-ducal"] = cuerpo_venecia_1_2025


def cuerpo_venecia_2_2025():
    return f"""
<p>Salgo del Palacio Ducal con frío en las manos y me meto en un local a calentarme. Al fondo, junto a un árbol de Navidad con bolas blancas de encaje, una puerta se abre directamente al agua: un canal turquesa, una pared de ladrillo desconchado y dos postes de amarre. En Venecia hasta la ventana de una cafetería parece un cuadro.</p>
{foto("2025-12-06-venecia-cafe-canal", "Una puerta abierta a un canal turquesa con una pared de ladrillo enfrente, junto a un árbol de Navidad con luces y bolas blancas", "Navidad junto al agua", vertical=True)}

<h2>La plaza de San Marcos</h2>
<p>La plaza de San Marcos está llena de charcos, restos de la marea, y la basílica se refleja entera en uno de ellos, cúpulas y pináculos del revés. Es de esas fotos que no hay que buscar: solo hay que agacharse.</p>
{foto("2025-12-06-venecia-san-marcos-reflejo", "La basílica de San Marcos y el Palacio Ducal reflejados en un gran charco en la plaza, con turistas", "San Marcos del revés", ancha=True)}
<p>Doy una vuelta entera a la plaza: las Procuratie con sus arcos interminables a un lado, la torre del Reloj al fondo, el campanile de ladrillo rojo apuntando al cielo y, junto al Palacio Ducal, el árbol de Navidad de la ciudad, con bolas doradas y estrellas blancas. Selfie de rigor con el campanile detrás.</p>
{foto("2025-12-06-venecia-procuratie", "La plaza de San Marcos con las Procuratie, la basílica y el campanile bajo un cielo azul con nubes", "La plaza entera", ancha=True)}
{pareja(("2025-12-06-venecia-campanile-selfie", "Selfie de Aitor con gafas de sol y abrigo marrón frente al campanile y la basílica de San Marcos", "Con el campanile", None), ("2025-12-06-venecia-arbol", "El árbol de Navidad con bolas doradas y estrellas blancas junto al Palacio Ducal, con la torre del Reloj al fondo", "El árbol de la plaza", None))}

<h2>Dentro de la basílica</h2>
<p>Dentro de San Marcos todo brilla: bóvedas y arcos cubiertos de mosaicos de oro, Cristo y san Marcos mirándose desde lo alto de una puerta, columnas de mármol veteado y un suelo de mosaico que sube y baja como si fuera de olas. Delante de un altar, tres candelabros de hierro en forma de árbol, llenos de velitas rojas encendidas. Es oscuro, dorado y cálido a la vez.</p>
{foto("2025-12-06-venecia-basilica-velas", "Candelabros de hierro con velas rojas encendidas dentro de la basílica de San Marcos, con mosaicos dorados y suelo de mosaico", "Velas y oro", vertical=True)}

<h2>Rialto</h2>
<p>De ahí, al puente de Rialto, el más famoso del Gran Canal. Desde arriba, el sol de la tarde convierte el agua en plata, los vaporetti van y vienen, una góndola sale del embarcadero y, a la derecha, las terrazas de los restaurantes con sus toldos rojos están a reventar.</p>
{pareja(("2025-12-06-venecia-rialto", "El Gran Canal visto desde el puente de Rialto a contraluz, con una góndola, vaporetti y terrazas con toldos rojos", "Desde Rialto", None), ("2025-12-06-venecia-rialto-selfie", "Aitor de perfil con gafas de sol en el puente de Rialto, con el Gran Canal y un vaporetto detrás", "Asomado al Gran Canal", None))}

<h2>Campanarios que se inclinan</h2>
<p>Me pierdo hacia el sur, por calles cada vez más tranquilas, y llego a un campo amplio rodeado de casas rojas y ocres. Por detrás asoma un campanario de ladrillo que está claramente inclinado: el de Santo Stefano. Ayer el de los griegos, hoy este. Venecia está construida sobre pilotes de madera clavados en el barro, y a algunos campanarios se les nota.</p>
{foto("2025-12-06-venecia-santangelo-torre", "Un campo veneciano con casas rojas y grises y un campanario de ladrillo inclinado detrás bajo un cielo azul", "Otro que se inclina", vertical=True)}
<p>Un poco más allá, el Campo Santo Stefano, con una estatua de mármol en el centro: Niccolò Tommaseo, escritor y patriota, rodeado de palomas y de gente que pasa. Los venecianos, con su humor, le tienen un mote por la pila de libros que tiene a la espalda.</p>
{foto("2025-12-06-venecia-santo-stefano", "El Campo Santo Stefano con la estatua de Niccolò Tommaseo en el centro, palacios alrededor y el sol poniéndose", "Campo Santo Stefano", ancha=True)}

<h2>La postal desde la Accademia</h2>
<p>Y para cerrar la tarde, el puente de la Accademia, de madera. Desde aquí está la que para mí es la mejor vista de Venecia: el Gran Canal abriéndose hacia la laguna, palacios a los dos lados con sus postes de rayas rojas y blancas, y al fondo, como un remate perfecto, las cúpulas de Santa Maria della Salute.</p>
{pareja(("2025-12-06-venecia-accademia-selfie", "Selfie de Aitor con gafas de sol en el puente de la Accademia con el Gran Canal y la Salute al fondo", "Con la Salute", None), ("2025-12-06-venecia-accademia", "El Gran Canal desde el puente de la Accademia con palacios a los lados, postes de rayas y la Salute al fondo", "La postal", None))}
<p>Me quedo hasta que la luz se vuelve rosa y el agua, gris azulada. Las lanchas siguen pasando como si nada.</p>
{foto("2025-12-06-venecia-accademia-2", "El Gran Canal al atardecer con luz rosada, palacios de colores, postes de madera y la cúpula de la Salute", "Cuando cae la luz", vertical=True)}
<p>Ya de noche, vuelvo hacia San Marcos callejeando. Encima de un portón de madera, un mascarón de piedra con la boca abierta me mira con cara de susto, como si hubiera visto algo que yo no. Un poco más allá, la fachada de San Moisè, iluminada: un barroco tan recargado de estatuas, guirnaldas y obeliscos que casi no queda piedra lisa. Y al final, la plaza de San Marcos de noche, con las Procuratie encendidas como dos filas de farolillos y el campanile, enorme, recortado contra el cielo negro.</p>
{pareja(("2025-12-06-venecia-mascaron", "Un mascarón de piedra con la boca abierta sobre un portón de madera, iluminado de noche", "Cara de susto", None), ("2025-12-06-venecia-san-moise", "La fachada barroca de la iglesia de San Moisè iluminada de noche, llena de estatuas y relieves", "San Moisè", None))}
{foto("2025-12-06-venecia-plaza-noche", "La plaza de San Marcos de noche con las Procuratie iluminadas, la basílica y el campanile", "San Marcos de noche", ancha=True)}
<p>De camino al alojamiento, un último campanario recortado contra un cielo azul eléctrico, entre una farola y un balcón lleno de plantas.</p>
{foto("2025-12-06-venecia-campanile-noche", "Un campanario de ladrillo visto desde una calle estrecha de noche, con una farola encendida y un balcón con plantas", "Azul de noche", vertical=True)}
<p class="remate">Un día entero en Venecia y todavía no me he subido a una góndola. Mañana es el último día. Toca arreglarlo.</p>
"""


CUERPOS_VIAJES["venecia-de-san-marcos-a-la-accademia"] = cuerpo_venecia_2_2025


def cuerpo_venecia_3_2025():
    return f"""
<p>Último día en Venecia. Me levanto temprano para tener la plaza de San Marcos con poca gente, y la encuentro con charcos enormes: la marea ha subido por la noche y el agua aún no se ha retirado del todo. La basílica se refleja en el suelo, el campanile parece todavía más alto con el cielo tan azul y, con la luz baja de la mañana, todo brilla.</p>
{foto("2025-12-07-venecia-plaza-4", "Aitor de pie en la plaza de San Marcos con abrigo marrón y gafas de sol, con la basílica y el campanile detrás", "San Marcos por la mañana", vertical=True)}
<p>Ya que es el último día, me doy el capricho de la sesión de fotos completa: de frente, de lado, de espaldas mirando el campanile, con la mochila frente a la basílica y sus mosaicos dorados.</p>
{pareja(("2025-12-07-venecia-plaza-2", "Aitor de pie en la plaza de San Marcos con la basílica al fondo y el campanile a la derecha", "Frente a la basílica", None), ("2025-12-07-venecia-campanile", "Aitor de espaldas mirando el campanile y la basílica de San Marcos bajo un cielo azul", "Mirando hacia arriba", None))}
{foto("2025-12-07-venecia-plaza", "Aitor con las manos en los bolsillos en la plaza de San Marcos, con charcos, la basílica, el Palacio Ducal y el campanile", "Con los charcos de la marea", ancha=True)}
{pareja(("2025-12-07-venecia-basilica", "Aitor de espaldas con mochila mirando la fachada de la basílica de San Marcos con sus mosaicos dorados, junto a un gran charco", "Los mosaicos de la fachada", None), ("2025-12-07-venecia-arbol", "Aitor apoyado junto al árbol de Navidad de la plaza, con la basílica de San Marcos detrás", "Con el árbol", None))}

<h2>Las góndolas con los pies mojados</h2>
<p>Bajo a la orilla, junto a la Piazzetta, y aquí se nota de verdad la marea: el agua de la laguna invade el muelle y las losas de piedra quedan cubiertas por una lámina que brilla con el sol. Las góndolas se mecen amarradas a sus postes, con las fundas azules puestas, y al fondo, a contraluz, San Giorgio Maggiore. Me quedo de pie justo donde el agua todavía no llega. Casi.</p>
{foto("2025-12-07-venecia-gondolas", "Góndolas amarradas en la orilla de San Marcos con el muelle inundado por la marea y San Giorgio Maggiore al fondo a contraluz", "Góndolas y marea", ancha=True)}
{pareja(("2025-12-07-venecia-gondolas-aitor", "Aitor de pie en el muelle mojado con las góndolas y la laguna detrás, a contraluz", "En el borde", None), ("2025-12-07-venecia-gondolas-mochila", "Aitor con mochila mirando la laguna junto a las góndolas, con el sol reflejado en el agua del muelle", "Mirando la laguna", None))}

<h2>Por fin, una góndola</h2>
<p>Paso otra vez por el Campo Santo Stefano para saludar a Tommaseo. En el pedestal se lee la dedicatoria: los venecianos se la pusieron el 22 de marzo de 1882.</p>
{foto("2025-12-07-venecia-tommaseo", "Aitor de pie delante de la estatua de Niccolò Tommaseo en el Campo Santo Stefano, con palacios alrededor", "Otra vez con Tommaseo", vertical=True)}
<p>Y, como prometí ayer, me subo a una góndola. El gondolero rema de pie detrás de mí, con un solo remo apoyado en esa horquilla de madera tallada que tienen todas, y la barca avanza por el Gran Canal casi sin ruido, entre palacios naranjas y blancos. Desde abajo, a ras de agua, Venecia se ve distinta: los palacios parecen más altos y las lanchas, más grandes. Es un rato corto, pero es justo lo que faltaba.</p>
{foto("2025-12-07-venecia-gondola", "Selfie de Aitor sentado en una góndola en el Gran Canal, con el gondolero remando de pie detrás y palacios al fondo", "En góndola", vertical=True)}
<p class="remate">Tres días en Venecia y me voy con la sensación de haberla visto con todas sus luces: el oro del Palacio Ducal, la plata de la laguna, el azul de la noche y el agua subiendo hasta las góndolas. Vuelvo a Milán. Me quedan dos semanas en Italia.</p>
"""


CUERPOS_VIAJES["venecia-ultimo-dia-y-una-gondola"] = cuerpo_venecia_3_2025

CUERPOS = {1: cuerpo_capitulo_1, 2: cuerpo_capitulo_2, 3: cuerpo_capitulo_3, 4: cuerpo_capitulo_4, 5: cuerpo_capitulo_5, 6: cuerpo_capitulo_6, 7: cuerpo_capitulo_7, 8: cuerpo_capitulo_8, 9: cuerpo_capitulo_9, 10: cuerpo_capitulo_10, 11: cuerpo_capitulo_11, 12: cuerpo_capitulo_12, 13: cuerpo_capitulo_13, 14: cuerpo_capitulo_14, 15: cuerpo_capitulo_15, 16: cuerpo_capitulo_16, 17: cuerpo_capitulo_17, 18: cuerpo_capitulo_18, 19: cuerpo_capitulo_19, 20: cuerpo_capitulo_20, 21: cuerpo_capitulo_21, 22: cuerpo_capitulo_22, 23: cuerpo_capitulo_23, 24: cuerpo_capitulo_24, 25: cuerpo_capitulo_25, 26: cuerpo_capitulo_26, 27: cuerpo_capitulo_27, 28: cuerpo_capitulo_28, 29: cuerpo_capitulo_29, 30: cuerpo_capitulo_30, 31: cuerpo_capitulo_31, 32: cuerpo_capitulo_32, 33: cuerpo_capitulo_33, 34: cuerpo_capitulo_34, 35: cuerpo_capitulo_35, 36: cuerpo_capitulo_36, 37: cuerpo_capitulo_37, 38: cuerpo_capitulo_38, 39: cuerpo_capitulo_39, 40: cuerpo_capitulo_40, 41: cuerpo_capitulo_41, 42: cuerpo_capitulo_42, 43: cuerpo_capitulo_43, 44: cuerpo_capitulo_44, 45: cuerpo_capitulo_45, 46: cuerpo_capitulo_46, 47: cuerpo_capitulo_47, 48: cuerpo_capitulo_48, 49: cuerpo_capitulo_49, 50: cuerpo_capitulo_50, 51: cuerpo_capitulo_51, 52: cuerpo_capitulo_52, 53: cuerpo_capitulo_53, 54: cuerpo_capitulo_54, 55: cuerpo_capitulo_55, 56: cuerpo_capitulo_56, 57: cuerpo_capitulo_57, 58: cuerpo_capitulo_58, 59: cuerpo_capitulo_59, 60: cuerpo_capitulo_60, 61: cuerpo_capitulo_61, 62: cuerpo_capitulo_62, 63: cuerpo_capitulo_63, 64: cuerpo_capitulo_64, 65: cuerpo_capitulo_65, 66: cuerpo_capitulo_66, 67: cuerpo_capitulo_67, 68: cuerpo_capitulo_68, 69: cuerpo_capitulo_69, 70: cuerpo_capitulo_70, 71: cuerpo_capitulo_71, 72: cuerpo_capitulo_72, 73: cuerpo_capitulo_73, 74: cuerpo_capitulo_74, 75: cuerpo_capitulo_75, 76: cuerpo_capitulo_76, 77: cuerpo_capitulo_77, 78: cuerpo_capitulo_78, 79: cuerpo_capitulo_79, 80: cuerpo_capitulo_80, 81: cuerpo_capitulo_81, 82: cuerpo_capitulo_82, 83: cuerpo_capitulo_83, 84: cuerpo_capitulo_84, 85: cuerpo_capitulo_85, 86: cuerpo_capitulo_86, 87: cuerpo_capitulo_87, 88: cuerpo_capitulo_88, 89: cuerpo_capitulo_89, 90: cuerpo_capitulo_90, 91: cuerpo_capitulo_91, 92: cuerpo_capitulo_92, 93: cuerpo_capitulo_93, 94: cuerpo_capitulo_94, 95: cuerpo_capitulo_95, 96: cuerpo_capitulo_96, 97: cuerpo_capitulo_97, 98: cuerpo_capitulo_98, 99: cuerpo_capitulo_99, 100: cuerpo_capitulo_100, 101: cuerpo_capitulo_101, 102: cuerpo_capitulo_102, 103: cuerpo_capitulo_103, 104: cuerpo_capitulo_104, 105: cuerpo_capitulo_105, 106: cuerpo_capitulo_106, 107: cuerpo_capitulo_107, 108: cuerpo_capitulo_108, 109: cuerpo_capitulo_109, 110: cuerpo_capitulo_110, 111: cuerpo_capitulo_111, 112: cuerpo_capitulo_112, 113: cuerpo_capitulo_113, 114: cuerpo_capitulo_114, 115: cuerpo_capitulo_115, 116: cuerpo_capitulo_116, 117: cuerpo_capitulo_117, 118: cuerpo_capitulo_118, 119: cuerpo_capitulo_119, 120: cuerpo_capitulo_120, 121: cuerpo_capitulo_121, 122: cuerpo_capitulo_122}


def pagina_articulo(a, prev=None, coleccion=None):
    """Genera la página de un capítulo de la Working Holiday (coleccion=None) o de un viaje (coleccion=VIAJES)."""
    es_whv = coleccion is None
    lista = ARTICULOS if es_whv else sorted(coleccion, key=lambda v: v["fecha"])
    url = f"/experiencias/{a['slug']}/"
    hf, halt, hpos = a["hero"]
    kicker = (f"Diario de la Working Holiday · <time datetime=\"{a['fecha']}\">{a['fecha_txt']}</time>" if es_whv
              else f"<time datetime=\"{a['fecha']}\">{a['fecha_txt']}</time>")
    hero = f"""  <section class="hero hero-pagina hero-articulo">
    <div class="hero-foto">{dimg(hf, halt, sizes="100vw", eager=True, pos=hpos)}</div>
    <div class="wrap hero-inner">
      <div>
        <p class="kicker">{kicker}</p>
        <h1>{a['titulo']}</h1>
        <p>{a['lead']}</p>
      </div>
      <p class="pie-foto"><span class="mano">{a['pie_hero'][0]}</span><small>{a['pie_hero'][1]}</small></p>
    </div>
  </section>"""
    i = lista.index(a)
    prev = lista[i - 1] if i > 0 else None
    nxt = lista[i + 1] if i + 1 < len(lista) else None
    # los viajes se encadenan todos en orden cronológico
    sig_html = ""
    if nxt:
        meta_sig = f"Leer el capítulo {nxt['cap']}" if es_whv else "Seguir leyendo"
        sig_html = f"""
      <a class="siguiente aparece" href="/experiencias/{nxt['slug']}/">
        <span class="mano">{"Siguiente capítulo" if es_whv else "Siguiente"}</span>
        <h2>{nxt['titulo']}</h2>
        <p>{nxt['resumen']}</p>
        <span class="meta">{nxt['fecha_txt']}. {meta_sig}</span>
      </a>"""
    elif es_whv:
        sig_html = f"""
      <aside class="siguiente fin-etapa aparece" aria-label="Fin de la Working Holiday">
        <span class="mano">Fin de la Working Holiday</span>
        <h2>Aquí termina esta etapa</h2>
        <p>{WHV_N} capítulos, de noviembre de 2017 a junio de 2019. Gracias por haberla leído hasta el final. Los viajes que vinieron después se cuentan aparte.</p>
        <div class="acciones-fila">
          <a class="btn btn-claro" href="/working-holiday-visa/">Volver al índice del diario</a>
          <a class="btn btn-linea" href="/experiencias/">Ver otros viajes</a>
        </div>
      </aside>"""
    prev_txt = "Capítulo anterior" if es_whv else "Anterior"
    prev_html = f'\n          <a class="enlace" href="/experiencias/{prev["slug"]}/">{prev_txt}: {prev["titulo"]}</a>' if prev else ""
    if es_whv:
        chip = f'<span class="chip chip-lago">Capítulo {a["cap"]} de {WHV_N}</span>\n          <a class="sello" href="/working-holiday-visa/">Working Holiday · 2017–2019</a>'
        pie_links = ('\n          <a class="enlace" href="/working-holiday-visa/">Índice de la Working Holiday</a>'
                     '\n          <a class="enlace" href="/experiencias/">Otros viajes</a>')
        cuerpo = CUERPOS[a['cap']]()
        actual = '<a href="/working-holiday-visa/">Working Holiday Visa</a>'
    else:
        chip = f'<span class="chip chip-lago">{a["viaje"]}</span>'
        pie_links = '\n          <a class="enlace" href="/experiencias/">Volver a experiencias</a>'
        cuerpo = CUERPOS_VIAJES[a['slug']]()
        actual = '<a href="/experiencias/">Experiencias</a>'
    body = f"""  <div class="hoja">
    <div class="wrap hoja-contenido">
      <article class="articulo">
        <div class="articulo-meta">
          {chip}
          <span class="meta">{a['desde']}</span>
        </div>
        <div class="prosa">
{cuerpo}
        </div>
        <footer class="articulo-pie">{prev_html}{pie_links}
        </footer>
      </article>{sig_html}
    </div>
  </div>"""
    html = page(url, f"{a['titulo']} | Euforia Viajera", a["desc"], hero, body)
    og_img = f"https://euforiaviajera.es/assets/img/diario/{hf}-1600.webp"
    serie = ',"isPartOf":{"@type":"CreativeWorkSeries","name":"Diario de la Working Holiday Visa (2017–2019)"}' if es_whv else ""
    extra = f"""  <link rel="canonical" href="https://euforiaviajera.es{url}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{a['titulo']}">
  <meta property="og:description" content="{a['desc']}">
  <meta property="og:image" content="{og_img}">
  <meta property="og:url" content="https://euforiaviajera.es{url}">
  <meta property="article:published_time" content="{a['fecha']}">
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"BlogPosting","headline":"{a['titulo']}","datePublished":"{a['fecha']}","image":"{og_img}","inLanguage":"es","mainEntityOfPage":"https://euforiaviajera.es{url}","publisher":{{"@type":"Organization","name":"Euforia Viajera"}}{serie}}}</script>
"""
    html = html.replace('  <link rel="preload" href="/assets/fonts/archivo.woff2"', extra + '  <link rel="preload" href="/assets/fonts/archivo.woff2"', 1)
    # marca en el menú la sección a la que pertenece
    html = html.replace(actual, actual.replace('<a ', '<a aria-current="page" ', 1), 1)
    write(f"experiencias/{a['slug']}/index.html", html)


for a in ARTICULOS:
    pagina_articulo(a)
for v in VIAJES:
    pagina_articulo(v, coleccion=VIAJES)
print("articulos ok")
