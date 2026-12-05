#!/usr/bin/env python3
"""Páginas de Navidad y Reyes (5/12/2026): guía para padres y guía de regalos, en castellano.
Su versión inglesa está en paginas_en.py. Crea las páginas a partir de un artículo existente, las añade
al índice de Preguntas y al sitemap. Idempotente: si la página ya existe, no la vuelve a crear.

Después: python herramientas/generar_en.py && python herramientas/rediseno.py
(rediseno añade hreflang, selector de idioma, imagen principal y la portada)."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = "2026-12-05T12:00:00+01:00"
REVISADO = ("2026-12-05", "Revisado el 5 de diciembre de 2026", "5 de diciembre de 2026")
HUB = {"preguntas": "Preguntas"}

PEGI = "https://pegi.info/search-pegi?q=grand+theft+auto+VI"
PEGI_LABELS = "https://pegi.info/what-do-the-labels-mean"
ESRB = "https://www.esrb.org/ratings/41627/grand-theft-auto-vi/"
PS_PARENTAL = "https://www.playstation.com/es-es/support/account/ps5-parental-controls-spending-limits/"
XBOX_FAMILY = "https://www.xbox.com/es-ES/family-hub"
XBOX_APP = "https://www.xbox.com/es-ES/apps/family-settings-app"
RS_ED = "https://support.rockstargames.com/articles/4QfG4FmZCf5W1gS8jy4UVT/grand-theft-auto-vi-platform-editions-and-versions"
RS_INST = "https://support.rockstargames.com/articles/M6h7B5fJZMwG1dnzQkt4Z/grand-theft-auto-vi-installation-requirements"
PS_STORE = "https://store.playstation.com/es-es/product/EP1004-PPSA01547_00-GTAVISTANDARD001/"
XBOX_STORE = "https://www.xbox.com/es-es/games/store/grand-theft-auto-vi/9p3h4968grsm"
PS_STORAGE = "https://www.playstation.com/es-es/accessories/storage-solutions/"

PAGINAS = [
    dict(dir="preguntas", slug="gta-6-para-padres",
         title="¿GTA 6 es para niños? Edad, PEGI 18 y control parental",
         h1="¿GTA 6 es para niños? Edad, PEGI 18 y control parental",
         desc="GTA 6 es PEGI 18 en Europa y M (17+) en EE. UU. Qué contiene según PEGI y ESRB y cómo limitar edad, tiempo, gasto y chat en PS5 y Xbox.",
         card="Es PEGI 18. Qué contiene según PEGI y ESRB y cómo poner límites de edad, tiempo, gasto y chat en PS5 y Xbox.",
         chip=("ok", "Según las fuentes citadas"),
         answer="No. GTA 6 tiene un PEGI 18 en Europa («solo adultos») y una M (17 años o más) en EE. UU., por violencia gráfica, contenido sexual y consumo de drogas. Si aun así va a jugarlo un menor, PS5 y Xbox permiten limitar la edad de los juegos, el tiempo de juego, el gasto y el chat.",
         body="""<h2>Qué dice la clasificación</h2>
<ul>
<li><strong>PEGI (Europa): 18.</strong> PEGI explica que restringe el juego a adultos «por violencia gráfica fuerte, temas sexuales fuertes y consumo de drogas ilegales».</li>
<li><strong>ESRB (EE. UU. y Canadá): M, 17 años o más</strong>, con siete avisos: sangre y vísceras, violencia intensa, humor adulto, desnudos, lenguaje fuerte, contenido sexual explícito y consumo de drogas y alcohol. Avisa también de compras dentro del juego.</li>
</ul>
<p>Según PEGI, el 18 es la clasificación para adultos: se da a juegos con violencia muy fuerte, sexo explícito o simulación de juegos de azar.</p>
<h2>Qué contiene el juego</h2>
<p>Resumen de lo que describen las fichas de PEGI y de la ESRB:</p>
<ul>
<li><strong>Violencia:</strong> se juega con dos delincuentes, Jason y Lucia, y las misiones incluyen robar coches, atracos y venta de drogas. Se puede atacar a cualquier personaje, incluidos civiles y policías; la violencia es realista y con sangre, con decapitaciones y mutilaciones, y aparecen víctimas de tortura.</li>
<li><strong>Sexo y desnudos:</strong> escenas de sexo, desnudos y bailes privados en clubes en los que el jugador puede tocar a las bailarinas.</li>
<li><strong>Drogas y alcohol:</strong> el personaje puede consumir cocaína, marihuana y otras drogas en cualquier momento, y hay escenas de consumo.</li>
<li><strong>Lenguaje:</strong> tacos fuertes y frecuentes; la ESRB señala también un insulto racista, y PEGI, lenguaje discriminatorio en la televisión y la radio del juego.</li>
</ul>
<h2>Online y compras</h2>
<p>GTA 6 se juega en solitario: de momento no tiene modo online (más en <a href="../novedades/gta-6-online.html">¿GTA 6 tiene online?</a>). Las dos clasificaciones avisan de compras dentro del juego; PEGI aclara que se puede jugar sin hacerlas. Aparte está la suscripción <a href="../novedades/gta-plus.html">GTA+</a>, que se paga cada mes. Un límite de gasto en la consola evita sorpresas.</p>
<h2>Control parental en PS5</h2>
<ol>
<li>Crea una familia en la consola, en <em>Ajustes &gt; Familia y control parental &gt; Administración de familia</em>. También se puede hacer desde la web de tu cuenta de PlayStation o con la app PlayStation Family.</li>
<li>Elige al menor y ajusta <em>Nivel de edad para juegos y aplicaciones</em>: solo podrá abrir juegos con una clasificación igual o menor que la edad que pongas.</li>
<li>En <em>Ajustes del tiempo de juego</em> puedes limitar cuánto juega cada día.</li>
<li>El <em>Límite de gasto mensual</em> viene a 0 por defecto, según Sony; las compras se pagan desde el monedero del adulto que administra la familia.</li>
<li>En <em>Comunicación y contenido generado por usuarios</em>, la opción <em>Restringir</em> desactiva los mensajes y el chat de voz con otros jugadores.</li>
</ol>
<h2>Control parental en Xbox Series X|S</h2>
<ol>
<li>Crea un grupo familiar con tu cuenta Microsoft e instala la app Xbox Family Settings (iOS y Android).</li>
<li>Filtra juegos y aplicaciones por edad, con las clasificaciones PEGI.</li>
<li>En <em>Tiempo de pantalla</em> pones límites diarios, generales o para un juego concreto.</li>
<li>Con <em>Preguntar para comprar</em> te llega un correo cuando el menor quiere comprar algo.</li>
<li>En <em>Amigos e interacciones online</em> permites o bloqueas el multijugador online y el chat.</li>
</ol>
<h2>Si lo vas a regalar</h2>
<p>Comprueba antes que la consola sea una PS5 o una Xbox Series: <a href="../problemas/xbox-one-ps4.html">en PS4 no funciona</a>. Ediciones, precios y qué más se puede regalar, en la <a href="regalos-gta-6.html">guía de regalos de GTA 6</a>.</p>""",
         sources=[(PEGI, "PEGI: ficha de Grand Theft Auto VI (PEGI 18)"),
                  (PEGI_LABELS, "PEGI: qué significan las etiquetas"),
                  (ESRB, "ESRB: ficha de Grand Theft Auto VI (M, Mature 17+)"),
                  (PS_PARENTAL, "PlayStation: control parental y límites de gasto en PS5"),
                  (XBOX_FAMILY, "Xbox: centro para familias"),
                  (XBOX_APP, "Xbox: app Xbox Family Settings")],
         related=[("preguntas/regalos-gta-6.html", "¿Qué regalar a un fan de GTA 6? Guía para Navidad y Reyes"),
                  ("novedades/precio-ediciones.html", "¿Cuánto cuesta GTA 6? Precio y ediciones en España"),
                  ("novedades/gta-plus.html", "GTA+ en GTA 6: qué incluye y cómo funciona el mes gratis")]),

    dict(dir="preguntas", slug="regalos-gta-6",
         title="Regalar GTA 6 en Navidad y Reyes: qué comprar y qué comprobar",
         h1="¿Qué regalar a un fan de GTA 6? Guía para Navidad y Reyes",
         desc="Antes de regalar GTA 6, comprueba la consola, la región y el espacio. Ediciones y precios, la caja sin disco y qué regalar si ya lo tiene.",
         card="Qué comprobar antes de regalar GTA 6, ediciones y precios, y qué regalar si ya lo tiene.",
         chip=("ok", "Según las fuentes citadas"),
         answer="Si aún no lo tiene, regala el juego: la Edición Estándar cuesta 79,99 € (en caja o digital) y la Ultimate, 99,99 € (solo digital). Antes, comprueba tres cosas: que tenga PS5 o Xbox Series, que la caja de PlayStation sea de la región de su cuenta y que le queden hasta 212 GB libres. Si ya lo tiene, abajo hay alternativas.",
         body="""<h2>Tres cosas que comprobar antes de comprar</h2>
<ol>
<li><strong>La consola.</strong> GTA 6 solo ha salido en PS5 y Xbox Series X|S. En PS4 no funciona, y en Xbox One solo se puede jugar por la nube (<a href="../problemas/xbox-one-ps4.html">GTA 6 en PS4 y Xbox One</a>).</li>
<li><strong>La región.</strong> La edición en caja no trae disco, sino un código de descarga. Rockstar indica que los códigos de PlayStation están bloqueados por la región de la cuenta; los de Xbox, no. Si la cuenta de quien lo recibe es de otro país, compruébalo (<a href="../problemas/edicion-fisica-sin-disco.html">la edición física, sin disco</a>).</li>
<li><strong>El espacio.</strong> Rockstar pide hasta 212 GB libres según la consola (<a href="../problemas/tamano-descarga.html">cuánto ocupa GTA 6</a>).</li>
</ol>
<h2>Si todavía no tiene el juego</h2>
<ul>
<li><strong>Edición Estándar, 79,99 €:</strong> en caja (con código) o digital. La caja es la opción que se puede envolver.</li>
<li><strong>Ultimate Edition, 99,99 €:</strong> solo digital, con vehículos, armas, negocios y otros extras (<a href="../novedades/precio-ediciones.html">qué añade la Ultimate</a>).</li>
</ul>
<p>Son los precios de la PlayStation Store y de la tienda de Xbox en España. Pueden cambiar con las ofertas: comprueba el precio el día que compres.</p>
<h2>Si ya lo tiene</h2>
<ul>
<li><strong>La mejora a Ultimate en Xbox:</strong> la tienda de Xbox la ofrece por 20 € a quien tiene la Estándar.</li>
<li><strong>Saldo para la tienda de su consola</strong> (tarjeta regalo de PlayStation Store o de Xbox), por ejemplo para pagar <a href="../novedades/gta-plus.html">GTA+</a>. Compra la tarjeta de la tienda del país de su cuenta.</li>
<li><strong>Más espacio en PS5:</strong> según Sony, la PS5 admite un SSD M.2 compatible de hasta 8 TB, desde el que se juega directamente. Revisa antes los requisitos de Sony: no todos los SSD M.2 valen. Un disco USB externo sirve para guardar juegos de PS5, pero hay que volver a pasarlos al SSD interno para jugar.</li>
</ul>
<h2>Si no tiene consola o tiene una PS4</h2>
<p>Hace falta una PS5 o una Xbox Series. Las diferencias entre modelos están en <a href="../problemas/ps5-pro-ps5-xbox.html">GTA 6 en PS5 Pro, PS5 y Xbox Series</a>.</p>
<h2>Cuidado con</h2>
<ul>
<li><strong>Versiones de PC:</strong> GTA 6 no ha salido en PC. Cualquier web que venda o regale una descarga para PC es falsa (<a href="../novedades/gta-6-pc.html">GTA 6 en PC</a>).</li>
<li><strong>Regalarlo a un menor:</strong> es PEGI 18. Qué contiene y cómo poner límites en la consola, en <a href="gta-6-para-padres.html">GTA 6 y los niños</a>.</li>
</ul>""",
         sources=[(RS_ED, "Rockstar Support: ediciones y versiones de GTA VI"),
                  (RS_INST, "Rockstar Support: requisitos de instalación de GTA VI"),
                  (PS_STORE, "PlayStation Store (España): GTA VI"),
                  (XBOX_STORE, "Tienda de Xbox (España): GTA VI"),
                  (PS_STORAGE, "PlayStation: almacenamiento adicional para PS5 (SSD M.2 y USB)")],
         related=[("preguntas/gta-6-para-padres.html", "¿GTA 6 es para niños? Edad, PEGI 18 y control parental"),
                  ("problemas/edicion-fisica-sin-disco.html", "¿La edición física de GTA 6 trae disco?"),
                  ("problemas/ps5-pro-ps5-xbox.html", "GTA 6 en PS5 Pro, PS5 y Xbox Series: diferencias")]),
]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def jsonld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def sub1(pat, rep, s, flags=re.S):
    s, n = re.subn(pat, rep, s, count=1, flags=flags)
    assert n == 1, pat
    return s


def crear(p, tpl):
    rel = f"{p['dir']}/{p['slug']}.html"
    url = f"https://6estrellas.org/{rel}"
    dest = ROOT / rel
    if dest.exists():
        print("ya existe:", rel)
        return
    s = tpl
    s = sub1(r"<title>.*?</title>", lambda m: f"<title>{esc(p['title'])}</title>", s)
    s = sub1(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + esc(p["desc"]), s)
    s = sub1(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + esc(p["h1"]), s)
    s = sub1(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + esc(p["desc"]), s)
    s = sub1(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, s)
    s = sub1(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, s)
    # hreflang, selector de idioma e imagen: los pone rediseno.py
    s = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n?', "", s)
    art = {"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["desc"],
           "image": ["https://6estrellas.org/assets/og.png"], "datePublished": PUB, "dateModified": PUB, "inLanguage": "es",
           "author": {"@type": "Organization", "name": "Redacción 6 Estrellas", "url": "https://6estrellas.org/sobre.html"},
           "publisher": {"@type": "Organization", "name": "6 Estrellas", "url": "https://6estrellas.org/",
                         "logo": {"@type": "ImageObject", "url": "https://6estrellas.org/assets/logo-512.png", "width": 512, "height": 512}},
           "mainEntityOfPage": url}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://6estrellas.org/"},
        {"@type": "ListItem", "position": 2, "name": HUB[p["dir"]], "item": f"https://6estrellas.org/{p['dir']}/"},
        {"@type": "ListItem", "position": 3, "name": p["h1"], "item": url}]}
    s = sub1(r'<script type="application/ld\+json">.*?</script>\s*<script type="application/ld\+json">.*?</script>',
             lambda m: jsonld(art) + "\n" + jsonld(bc), s)
    crumbs = (f'<nav class="crumbs" aria-label="Migas de pan"><a href="../">Inicio</a> <span aria-hidden="true">›</span> '
              f'<a href="../{p["dir"]}/">{HUB[p["dir"]]}</a> <span aria-hidden="true">›</span> <span aria-current="page">{esc(p["h1"])}</span></nav>')
    s = sub1(r'<nav class="crumbs".*?</nav>', lambda m: crumbs, s)
    cls, chip = p["chip"]
    src = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{esc(t)}</a></li>' for u, t in p["sources"])
    article = f'''<article>
<h1>{esc(p["h1"])}</h1>
<p class="meta"><time datetime="{REVISADO[0]}">{REVISADO[1]}</time><span>Por <a href="../sobre.html">Redacción 6 Estrellas</a></span><span class="chip {cls}">{chip}</span></p>
<div class="answer"><p class="answer-label">Respuesta corta</p><p>{p["answer"]}</p></div><div class="prose">
{p["body"]}
</div>
<section class="sources"><h2>Fuentes</h2><ul>{src}</ul>
<p class="small">Resumen redactado por 6 Estrellas a partir de las fuentes citadas, revisadas el {REVISADO[2]}. Si ves un error, cuéntanoslo desde <a href="../sobre.html">Quiénes somos</a>.</p></section>
</article>'''
    s = sub1(r"<article>.*?</article>", lambda m: article, s)
    rel_li = "".join(f'<li><a href="../{r}">{esc(t)}</a></li>' for r, t in p["related"])
    s = sub1(r'<section class="related".*?</section>',
             lambda m: f'<section class="related" aria-labelledby="rel-t"><h2 id="rel-t">También te puede interesar</h2><ul>{rel_li}</ul></section>', s)
    dest.write_text(s, encoding="utf-8", newline="")
    print("creada:", rel)


def enlazar(p):
    rel = f"{p['dir']}/{p['slug']}.html"
    idx = ROOT / p["dir"] / "index.html"
    t = idx.read_text(encoding="utf-8")
    if rel not in t:
        li = f'<li class="item"><a href="../{rel}"><span class="item-t">{esc(p["h1"])}</span><span class="item-d">{esc(p["card"])}</span></a></li>'
        t = sub1(r'(<ul class="list">)', lambda m: m.group(1) + li, t)  # arriba del todo: es de temporada
        idx.write_text(t, encoding="utf-8", newline="")
    sm = ROOT / "sitemap.xml"
    t = sm.read_text(encoding="utf-8")
    loc = f"https://6estrellas.org/{rel}"
    if loc not in t:
        t = t.replace("</urlset>", f"  <url><loc>{loc}</loc><lastmod>{PUB}</lastmod></url>\n</urlset>")
        sm.write_text(t, encoding="utf-8", newline="")


if __name__ == "__main__":
    tpl = (ROOT / "preguntas" / "cuanto-dura.html").read_text(encoding="utf-8")
    for p in PAGINAS:
        crear(p, tpl)
        enlazar(p)
