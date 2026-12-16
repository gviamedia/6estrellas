#!/usr/bin/env python3
"""Actualización semanal del 16/12/2026 (páginas en español). La inglesa está en paginas_en.py.

- Parches: la 01.003.001 del 8 de diciembre (notas oficiales en Rockstar Support).
- Online: informe de Kotaku del 9/12 (fuentes anónimas: no antes del verano de 2027), marcado «Sin confirmar».
- Trucos: 7 códigos nuevos publicados solo por PC Gamer (actualizado el 30/11), marcados «una sola fuente».
- Correcciones de la tarea diaria: errata en perder-a-la-policia y frase rara en cooperativo.
- Página nueva novedades/ventas-gta-6.html (cifras oficiales de Take-Two y estimación de GameDiscoverCo).
Idempotente. Uso: python herramientas/actualizar_2026-12-16.py
Después: python herramientas/generar_en.py && python herramientas/rediseno.py
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "herramientas"))
import paginas_reyes as PR  # reutiliza crear() y enlazar()

HOY = '<time datetime="2026-12-16">Revisado el 16 de diciembre de 2026</time>'
RS_TU3 = "https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s"
IG_DIC8 = "https://insider-gaming.com/gta-6-december-8-update-full-patch-notes-download-size/"
KOTAKU_ON = "https://kotaku.com/sources-grand-theft-auto-6s-multiplayer-mode-might-not-arrive-until-summer-2027-or-later-2001006683"
PCG_TRUCOS = "https://www.pcgamer.com/games/grand-theft-auto/gta-6-cheats-list/"
T2_DIA1 = "https://www.take2games.com/ir/news/grand-theft-auto-vi-shatters-entertainment-box-office-records"
TT_VENTAS = "https://www.tweaktown.com/news/115150/gta-6-is-approaching-60-million-sales-and-5-billion-in-revenue-with-ps5-driving-77-of-sales/index.html"


def leer(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def escribir(rel, s, orig):
    if s != orig:
        (ROOT / rel).write_text(s, encoding="utf-8", newline="")
        print("ok", rel)
    else:
        print("sin cambios", rel)


def rep(s, viejo, nuevo, rel=""):
    """Sustituye una vez; si ya está lo nuevo, no hace nada (idempotente)."""
    if nuevo in s:
        return s
    assert viejo in s, f"{rel}: no encuentro {viejo[:70]!r}"
    return s.replace(viejo, nuevo, 1)


def fecha(s):
    return re.sub(r'<time datetime="[^"]+">Revisado el [^<]+</time>', HOY, s, count=1)


def fuente(s, url, texto):
    if f'href="{url}"' in s:
        return s
    li = f'<li><a href="{url}" rel="noopener" target="_blank">{texto}</a></li>'
    return re.sub(r'(<section class="sources"><h2>Fuentes</h2><ul>.*?)(</ul>)', lambda m: m.group(1) + li + m.group(2), s, count=1, flags=re.S)


def meta(s, title=None, desc=None, h1=None, rel=""):
    """Cambia título, descripción (meta, og y JSON-LD) y, si se pide, h1 (también en JSON-LD y migas)."""
    if title:
        s = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", s, count=1)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, s, count=1)
    if desc:
        viejo = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
        s = s.replace(viejo, desc)
    if h1:
        viejo = re.search(r"<h1>(.*?)</h1>", s).group(1)
        s = s.replace(viejo, h1)
    return s


cambios_desc = {}  # descripción vieja -> nueva, para las tarjetas de los índices


def articulo(rel, fn):
    s0 = leer(rel)
    d0 = re.search(r'<meta name="description" content="([^"]*)"', s0).group(1)
    s = fn(s0)
    d1 = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    if d0 != d1:
        cambios_desc[d0] = d1
    escribir(rel, s, s0)


# ------------------------------------------------------------------ correcciones de la tarea diaria
def policia(s):
    s = rep(s, "acércete por la espalda", "acércate por la espalda")
    s = rep(s, "</strong> si te detectan, y mejor usa otra ranura de guardado por si no te recuperas.",
            "</strong> si te detectan, y guarda en otra ranura por si el perfil ya no se recupera.")
    return s


def cooperativo(s):
    s = rep(s, ', que no hemos leído entero.</p>', ', que llega a la misma conclusión: GTA 6 es para un jugador y las tiendas de PlayStation y Xbox lo listan así.</p>')
    s = rep(s, "Algunos filtradores han hablado de una campaña para dos jugadores. Rockstar no lo ha confirmado, así que lo tratamos como rumor. En octubre,",
            "Algunos filtradores han hablado de una campaña para dos jugadores, pero Rockstar no lo ha confirmado. En octubre,")
    return s


# ------------------------------------------------------------------ parches
def parches(s):
    s = fecha(s)
    s = meta(s, title="Parches de GTA 6: notas de la actualización 1.003.001 (8 de diciembre)",
             desc="Notas oficiales de las actualizaciones de GTA 6: la 01.003.001 del 8 de diciembre, que desbloquea tres misiones, y la 01.003.000 del 30 de noviembre.")
    s = rep(s, "<p>La última es la 01.003.000 (Title Update 930.087.001), del 30 de noviembre de 2026. Según las notas oficiales de Rockstar, arregla bloqueos de la historia, cierres, pantallas en negro, el clima, el GPS, la policía y los intereses de BuckMe, sin añadir contenido. Antes salió la 01.002.002, el 23 de noviembre, con 7 arreglos.</p>",
            "<p>La última es la 01.003.001, del 8 de diciembre de 2026. Según las notas oficiales de Rockstar, desbloquea tres misiones que no dejaban avanzar (Fully Catered, Power Play y The Cartel Heist) y arregla el autoguardado, el nivel de búsqueda y varios fallos gráficos, sin contenido nuevo. La anterior, la 01.003.000 del 30 de noviembre, trajo más de 100 arreglos.</p>")
    s = rep(s, "<tr><td>01.003.000 (1.0.3.0 en Xbox; Rockstar la llama Title Update 930.087.001)</td><td>30/11/2026</td><td>Más de 100 arreglos, sin contenido nuevo. Es la última a 4 de diciembre.</td></tr>",
            "<tr><td>01.003.001 (1.0.3.1 en Xbox)</td><td>08/12/2026</td><td>Tres misiones desbloqueadas y 10 arreglos generales, sin contenido nuevo. Es la última a 16 de diciembre.</td></tr>\n"
            "<tr><td>01.003.000 (1.0.3.0 en Xbox; Rockstar la llama Title Update 930.087.001)</td><td>30/11/2026</td><td>Más de 100 arreglos, sin contenido nuevo.</td></tr>")
    bloque = """<h2>Qué arregla la 01.003.001 (8 de diciembre)</h2>
<p>Rockstar la publicó en la misma página de notas que la del 30 de noviembre. Lo principal son tres misiones de la historia que se quedaban bloqueadas:</p>
<ul>
<li><strong>Fully Catered:</strong> salía dos veces en la lista de misiones y el juego se cerraba al completarla.</li>
<li><strong>Power Play:</strong> no se podían fotografiar los objetos del objetivo ni girar la pizarra.</li>
<li><strong>The Cartel Heist:</strong> si morías durante la misión, las bolsas de explosivos desaparecían de la furgoneta.</li>
</ul>
<p>Además corrige el autoguardado que no funcionaba bien (ver <a href="../preguntas/guardar-partida.html">cómo guardar</a>), el nivel de búsqueda que no se aplicaba correctamente, personajes invisibles o fundidos entre sí, quedarte atascado en el taller Joey's Mod Shop, atravesar el mapa al usar el móvil, el efecto de calima, objetos que aparecían de golpe, enlaces erróneos de la tienda y textos del juego en varios idiomas.</p>
<p><strong>Tamaño:</strong> unos 612 MB en PS5 y 1,77 GB en Xbox Series, según Insider Gaming (Rockstar no publica tamaños).</p>
"""
    if "Qué arregla la 01.003.001" not in s:
        s = rep(s, "<h2>Qué arregla la 01.003.000 (30 de noviembre)</h2>", bloque + "<h2>Qué arregla la 01.003.000 (30 de noviembre)</h2>")
    s = rep(s, "<p><span class=\"chip warn\">Sin confirmar</span> Un medio mexicano, El Informador, publicó el 1 de diciembre que habría otra actualización el 7 de diciembre, a partir de una filtración. Rockstar no ha anunciado nada. Lo actualizaremos aquí si sale.</p>",
            "<p>Rockstar no anuncia las actualizaciones con antelación. La filtración que recogió El Informador el 1 de diciembre hablaba del día 7, y la actualización llegó el 8. A 16 de diciembre no hay fecha para la siguiente; la añadiremos aquí cuando salga.</p>")
    s = rep(s, "Si la misión Catering Truck te salía dos veces", "Si la misión Fully Catered te salía dos veces")
    s = rep(s, "<p>Ninguna de las dos menciona", "<p>Ninguna de las notas menciona")
    s = rep(s, "<ul><li>04/12/2026: notas oficiales", "<ul><li>16/12/2026: notas oficiales de la 01.003.001 (8 de diciembre).</li><li>04/12/2026: notas oficiales")
    s = fuente(s, IG_DIC8, "Insider Gaming: notas y tamaño de la actualización del 8 de diciembre")
    return s


# ------------------------------------------------------------------ online
def online(s):
    s = fecha(s)
    s = meta(s, desc="GTA 6 sigue sin modo online a 16 de diciembre de 2026. Qué han dicho Rockstar y Take-Two, qué cuenta Kotaku de una fecha en 2027 y qué pasa con GTA Online.")
    s = rep(s, "a 3 de diciembre de 2026, Rockstar no ha anunciado ningún modo online, ni fecha ni nombre.</p>",
            "a 16 de diciembre de 2026, Rockstar no ha anunciado ningún modo online, ni fecha ni nombre. Según fuentes de Kotaku, no llegaría antes del verano de 2027 (sin confirmar).</p>")
    s = rep(s, "Las dos actualizaciones publicadas hasta ahora solo corrigen fallos",
            "A 16 de diciembre sigue igual, y las tres actualizaciones publicadas desde el lanzamiento solo corrigen fallos")
    s = rep(s, "<h2>Lo que es rumor</h2>\n<p>Lo más concreto",
            "<h2>Lo que es rumor</h2>\n<p><span class=\"chip warn\">Sin confirmar</span> Lo más reciente es un artículo de Kotaku del 9 de diciembre de 2026, basado en varias fuentes anónimas: Rockstar se habría planteado lanzar el online unos seis meses después del juego, quizá como beta, pero aún le quedaría mucho trabajo y podría retrasarse más allá del verano de 2027. Rockstar no lo ha comentado.</p>\n<p>Antes, lo más concreto")
    s = rep(s, "<ul><li>04/12/2026: sigue sin anuncio", "<ul><li>16/12/2026: sigue sin anuncio; informe de Kotaku (9/12) sobre el verano de 2027.</li><li>04/12/2026: sigue sin anuncio")
    s = fuente(s, KOTAKU_ON, "Kotaku: el online de GTA 6 podría no llegar hasta el verano de 2027 (9-12-2026; fuentes anónimas)")
    return s


# ------------------------------------------------------------------ trucos
NUEVOS = {  # nombre en la tabla -> código (solo PC Gamer, actualizado el 30/11/2026)
    "Todas las armas explosivas": "→ ↑ ← ↑ → ↑ ← ↑ ←",
    "Botellas explosivas": "↓ ↑ ← ← → ↓ ↓ ↑ ←",
    "Escopeta explosiva (Mason &amp; Keen Shortstraw)": "↓ ↑ → ↓ ← ↓ ↑ → ↓ ←",
    "Lanzacohetes Hauners H-AT": "→ ↑ ← ↑ → ↑ ← ↑ ↑",
    "Estenopeica": "↓ ↓ ↑ → → ↑ ← ← ↑ ↓",
    "Cinta de vídeo": "↓ ↓ ↑ → → ↑ ← ← → ↓",
    "Espejo oscuro": "↓ ↓ ↑ → → ↑ ← ← → ←",
}


def trucos(s):
    s = fecha(s)
    for nombre, cod in NUEVOS.items():
        viejo = f"<tr><td>{nombre}</td><td>Sin descubrir</td>"
        nuevo = f'<tr><td>{nombre}</td><td><span class="code">{cod}</span> <small>(una sola fuente: PC Gamer)</small></td>'
        if nuevo not in s:
            if nombre.replace("&amp;", "&") != nombre and viejo not in s:
                viejo = viejo.replace("&amp;", "&")
            assert viejo in s, nombre
            s = s.replace(viejo, nuevo, 1)
    s = s.replace("los 19 códigos que ya se conocen", "los 26 códigos que ya se conocen")
    s = rep(s, "A 22 de noviembre se conocen 19 códigos; abajo tienes",
            "A 16 de diciembre se conocen 26 códigos (7 de ellos solo los publica PC Gamer); abajo tienes")
    s = rep(s, "A 22 de noviembre se conocen 19 códigos y no ha aparecido ninguno nuevo desde el 20.",
            "A 16 de diciembre se conocen 26 códigos. Los 19 primeros salieron entre el 18 y el 20 de noviembre; los otros 7 solo los publica PC Gamer (lista actualizada el 30 de noviembre) y no los hemos visto en otra guía, así que van marcados como «una sola fuente».")
    s = rep(s, "<li><strong>No te fíes de las listas con los 61 códigos.</strong> A 22 de noviembre ninguna guía seria tiene más de 19; si una web te los da todos, se los está inventando.</li>",
            "<li><strong>No te fíes de las listas con los 61 códigos.</strong> A 16 de diciembre ninguna guía seria tiene más de 26; si una web te los da todos, se los está inventando.</li>")
    s = fuente(s, PCG_TRUCOS, "PC Gamer: todos los trucos de GTA 6 (actualizado el 30-11-2026)")
    return s


# ------------------------------------------------------------------ página nueva: ventas
VENTAS = dict(dir="novedades", slug="ventas-gta-6",
    title="¿Cuántas copias ha vendido GTA 6? Ventas oficiales y estimaciones",
    h1="¿Cuántas copias ha vendido GTA 6?",
    desc="GTA 6 vendió 32,5 millones de copias antes de salir y 3.790 millones de dólares el primer día, según Take-Two. Lo oficial y las estimaciones posteriores.",
    card="32,5 millones antes de salir y 3.790 millones de dólares el primer día, según Take-Two. Lo oficial y lo estimado.",
    chip=("warn", "Parcialmente confirmado"),
    answer="Take-Two no ha dado una cifra total. Lo oficial es que GTA 6 vendió 32,5 millones de copias antes del lanzamiento y facturó 3.790 millones de dólares en tiendas el primer día (19 de noviembre de 2026), un récord del entretenimiento. Una estimación de la consultora GameDiscoverCo habla de unos 58,5 millones de copias a 30 de noviembre, pero no es un dato oficial.",
    body=f"""<h2>Lo oficial (Take-Two, 20 de noviembre de 2026)</h2>
<ul>
<li><strong>32,5 millones de copias</strong> vendidas antes del lanzamiento, en todas las plataformas.</li>
<li><strong>3.790 millones de dólares</strong> de ventas en tiendas el primer día, en todo el mundo, según estimaciones de la propia compañía hasta el final del 19 de noviembre. Take-Two lo presenta como récord del entretenimiento en cualquier medio.</li>
<li>La saga Grand Theft Auto suma casi 480 millones de copias, y GTA V, casi 235 millones.</li>
</ul>
<p>Take-Two no ha separado las cifras por consola ni entre copias físicas y digitales.</p>
<h2>Lo estimado</h2>
<p><span class="chip warn">Sin confirmar</span> Según TweakTown (8 de diciembre de 2026), la consultora GameDiscoverCo calcula unos <strong>58,5 millones de copias</strong> y unos 5.000 millones de dólares hasta el 30 de noviembre, con cerca del 77 % de las ventas en PS5. Es una estimación externa, no una cifra de Take-Two, y el propio artículo da repartos por consola que no cuadran del todo.</p>
<h2>¿Cuándo habrá una cifra oficial nueva?</h2>
<p>Lo normal es que Take-Two actualice las ventas en su próxima presentación de resultados trimestrales. Lo añadiremos aquí cuando la publique.</p>
<h2>Relacionado</h2>
<p>Si aún no lo tienes, mira <a href="precio-ediciones.html">cuánto cuesta GTA 6 y sus ediciones</a>. Y si te preguntas por la versión de ordenador, <a href="gta-6-pc.html">cuándo sale GTA 6 en PC</a>.</p>
<h2>Historial de cambios</h2>
<ul><li>16/12/2026: página creada con las cifras oficiales del 20/11 y la estimación de GameDiscoverCo.</li></ul>""",
    sources=[(T2_DIA1, "Take-Two: Grand Theft Auto VI bate récords con 3.790 millones de dólares el primer día (20-11-2026)"),
             (TT_VENTAS, "TweakTown: estimación de GameDiscoverCo, cerca de 60 millones de copias (8-12-2026)")],
    related=[("novedades/precio-ediciones.html", "¿Cuánto cuesta GTA 6? Precio y ediciones en España"),
             ("novedades/gta-6-online.html", "¿GTA 6 tiene online? Estado a diciembre de 2026"),
             ("novedades/actualizaciones-parches.html", "Parches de GTA 6: qué arregla cada actualización")])


def nueva_pagina():
    PR.PUB = "2026-12-16T12:00:00+01:00"
    PR.REVISADO = ("2026-12-16", "Revisado el 16 de diciembre de 2026", "16 de diciembre de 2026")
    PR.HUB = {"novedades": "Novedades"}
    tpl = leer("novedades/gta-6-pc.html")
    PR.crear(VENTAS, tpl)
    rel = "novedades/ventas-gta-6.html"
    idx = leer("novedades/index.html")
    if rel not in idx:
        li = (f'<li class="item"><a href="../{rel}"><span class="item-t">{VENTAS["h1"]}</span>'
              f'<span class="item-d">{VENTAS["desc"]}</span></a></li>')
        nuevo = re.sub(r'(<ul class="list">.*?)(</ul>)', lambda m: m.group(1) + li + m.group(2), idx, count=1, flags=re.S)
        nuevo = re.sub(r'<p class="kicker">(\d+) respuestas</p>', lambda m: f'<p class="kicker">{int(m.group(1)) + 1} respuestas</p>', nuevo, count=1)
        escribir("novedades/index.html", nuevo, idx)
    sm = leer("sitemap.xml")
    loc = f"https://6estrellas.org/{rel}"
    if loc not in sm:
        escribir("sitemap.xml", sm.replace("</urlset>", f"  <url><loc>{loc}</loc><lastmod>{PR.PUB}</lastmod></url>\n</urlset>"), sm)


def tarjetas():
    """Lleva las descripciones nuevas a las tarjetas de los índices y la portada."""
    for f in list(ROOT.glob("*.html")) + list(ROOT.glob("*/index.html")):
        s0 = f.read_text(encoding="utf-8")
        s = s0
        for a, b in cambios_desc.items():
            s = s.replace(f'<span class="item-d">{a}</span>', f'<span class="item-d">{b}</span>')
        if s != s0:
            f.write_text(s, encoding="utf-8", newline="")
            print("ok", f.relative_to(ROOT))


if __name__ == "__main__":
    articulo("preguntas/perder-a-la-policia.html", policia)
    articulo("preguntas/cooperativo.html", cooperativo)
    articulo("novedades/actualizaciones-parches.html", parches)
    articulo("novedades/gta-6-online.html", online)
    articulo("preguntas/trucos.html", trucos)
    nueva_pagina()
    tarjetas()
