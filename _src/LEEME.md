# Generador de la web

Las páginas se generan con: cat head.py tail.py > build.py && python3 build.py /ruta/al/repo
Esta carpeta no se sirve en la web (.htaccess).

## Working Holiday Visa (etapa cerrada, 2017–2019)
- El diario está en ARTICULOS y CUERPOS (tail.py): 122 capítulos, del 5/11/2017 al 14/6/2019.
- Está COMPLETO. No se añaden capítulos nuevos a ARTICULOS.
- Su índice vive en /working-holiday-visa/, agrupado por WHV_ETAPAS. Los capítulos siguen en /experiencias/<slug>/.

## Otros viajes (a partir de 2019)
- Cada artículo nuevo va en VIAJES, con el campo "viaje" (p. ej. "Japón, 2023"), y su texto en CUERPOS_VIAJES[slug].
- Aparecen en /experiencias/ (más recientes primero) y en la portada («Últimos viajes»).
- Los artículos de un mismo viaje se encadenan entre sí (anterior / siguiente) por fecha.
