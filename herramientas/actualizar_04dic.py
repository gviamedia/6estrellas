#!/usr/bin/env python3
"""Actualización semanal del 04/12/2026 (páginas en español).

- Parches: notas oficiales de la 01.002.002 (23/11) y la 01.003.000 / TU 930.087.001 (30/11).
- Online: estado a 3 de diciembre (sigue sin anuncio).
- BuckMe, guardado y policía: lo que arreglan esos parches.
- Títulos y descripciones alineados con las búsquedas que más impresiones dan en Search Console
  (últimos 3 meses, leídos el 04/12/2026) y con CTR del 0 %.
Idempotente. Uso: python herramientas/actualizar_04dic.py
"""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
FECHA = '<time datetime="2026-12-04">Revisado el 4 de diciembre de 2026</time>'

RS_TU3 = "https://support.rockstargames.com/articles/2Xfk96a8GyQSMKFrogTzNL/gtavi-title-update-930-087-001-notes-ps5-xbox-series-x-or-s"
RS_TU2 = "https://support.rockstargames.com/articles/sN5pEdFYZdlvijKXd6xpJ/grand-theft-auto-vi-launch-updates-ps5-xbox-series-x-or-s"
VGC_TU3 = "https://videogameschronicle.com/news/gta-6-has-a-new-update-which-fixes-around-120-bugs-and-other-issues"
CUT_TU3 = "https://cut.pro/es/blog/gta-6-actualizacion-01-003-000-notas-parche-2026"
FW_TU3 = "https://finalweapon.net/2026/11/30/grand-theft-auto-vi-title-update-930-087-001-patch-notes/"
TALK_TU3 = "https://www.talkesport.com/gta-6/gta-6-title-update-930-087-001-patch-notes/"
EXP_TU2 = "https://exputer.com/?p=446495"
BOOM_PRE = "https://www.gtaboom.com/gta-6-update-1-002-002-autosave-story-call-fixes-1b03"
INFORMADOR = "https://www.informador.mx/entretenimiento/gta-6-filtran-la-fecha-de-su-proxima-actualizacion-tras-el-parche-1.003-20261201-0072.html"

cambios_titulo = {}  # h1 antiguo -> h1 nuevo, para los enlaces "También te puede interesar" y los índices
cambios_desc = {}


def leer(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def escribir(rel, s):
    (ROOT / rel).write_text(s, encoding="utf-8", newline="")
    print("ok", rel)


def articulo(rel, *, answer=None, body=None, extra=None, sources=None, add_sources=None, chip=None,
             title=None, h1=None, desc=None):
    s = leer(rel)
    s = re.sub(r'<time datetime="[^"]+">Revisado el [^<]+</time>', FECHA, s, count=1)
    if answer:
        s = re.sub(r'(<p class="answer-label">Respuesta corta</p><p>).*?(</p>)', lambda m: m.group(1) + answer + m.group(2), s, count=1, flags=re.S)
    if body is not None:
        s = re.sub(r'(<div class="prose">\n).*?(\n</div>\n<section class="sources">)', lambda m: m.group(1) + body + m.group(2), s, count=1, flags=re.S)
    if extra:  # bloque que se añade al final del texto, una sola vez (marcado con su id)
        marca, bloque = extra
        if f'id="{marca}"' not in s:
            s = re.sub(r'(\n</div>\n<section class="sources">)', lambda m: "\n" + bloque + m.group(1), s, count=1)
        else:
            s = re.sub(rf'<h2 id="{marca}">.*?(?=\n<h2|\n</div>\n<section class="sources">)', lambda m: bloque, s, count=1, flags=re.S)
    if sources or add_sources:
        actual = re.search(r'<section class="sources"><h2>Fuentes</h2><ul>(.*?)</ul>', s, re.S).group(1)
        if sources:
            actual = ""
        nuevos = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{html.escape(t)}</a></li>'
                         for u, t in (sources or add_sources) if f'href="{u}"' not in actual)
        s = re.sub(r'(<section class="sources"><h2>Fuentes</h2><ul>).*?(</ul>)', lambda m: m.group(1) + actual + nuevos + m.group(2), s, count=1, flags=re.S)
    if chip:
        s = re.sub(r'<span class="chip [a-z]+">[^<]*</span>', f'<span class="chip {chip[0]}">{chip[1]}</span>', s, count=1)
    if title:
        s = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title, quote=False)}</title>", s, count=1)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + html.escape(title), s, count=1)
    if h1:
        viejo = html.unescape(re.search(r"<h1>(.*?)</h1>", s).group(1))
        if viejo != h1:
            cambios_titulo[viejo] = h1
        s = re.sub(r"<h1>.*?</h1>", f"<h1>{html.escape(h1, quote=False)}</h1>", s, count=1)
        s = re.sub(r'(<span aria-current="page">)[^<]*(</span></nav>)', lambda m: m.group(1) + html.escape(h1, quote=False) + m.group(2), s, count=1)
        s = re.sub(r'("@type": "Article", "headline": ")[^"]*', lambda m: m.group(1) + h1.replace('"', '\\"'), s, count=1)
        s = re.sub(r'("position": 3, "name": ")[^"]*', lambda m: m.group(1) + h1.replace('"', '\\"'), s, count=1)
    if desc:
        viejo = html.unescape(re.search(r'<meta name="description" content="([^"]*)', s).group(1))
        if viejo != desc:
            cambios_desc[viejo] = desc
        s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc), s, count=1)
        s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc), s, count=1)
        s = re.sub(r'("@type": "Article", "headline": "[^"]*", "description": ")[^"]*', lambda m: m.group(1) + desc.replace('"', '\\"'), s, count=1)
    escribir(rel, s)


# ---------------------------------------------------------------- parches
PARCHES = f"""<h2>Todas las actualizaciones</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="Tabla (desliza para ver más)">
<table>
<thead><tr><th>Versión</th><th>Fecha</th><th>Qué hace</th></tr></thead>
<tbody>
<tr><td>01.003.000 (1.0.3.0 en Xbox; Rockstar la llama Title Update 930.087.001)</td><td>30/11/2026</td><td>Más de 100 arreglos, sin contenido nuevo. Es la última a 4 de diciembre.</td></tr>
<tr><td>01.002.002 (1.0.2.2 en Xbox)</td><td>23/11/2026</td><td>Primera tras el lanzamiento: 7 arreglos.</td></tr>
<tr><td>01.002.001</td><td>16/11/2026</td><td>Antes del lanzamiento, sin notas.</td></tr>
<tr><td>01.002.000</td><td>13/11/2026</td><td>Antes del lanzamiento, obligatoria en PS5, sin notas.</td></tr>
</tbody>
</table>
</div>
<p>Las notas oficiales están en el soporte de Rockstar (enlaces en Fuentes). Los medios cuentan entre 100 y 120 arreglos en la del 30 de noviembre según cómo agrupen las líneas; TalkEsport cuenta 117.</p>
<h2>Qué arregla la 01.003.000 (30 de noviembre)</h2>
<ul>
<li><strong>Historia:</strong> bloqueos que impedían avanzar en todos los capítulos, misiones de la historia que no aparecían y misiones opcionales que se quedaban atascadas. En el Capítulo 2, la hora del día ya avanza. Si la misión Catering Truck te salía dos veces y no se podía completar, Rockstar dice que basta con reiniciar el juego después de instalar el parche.</li>
<li><strong>Estabilidad:</strong> muchos cierres inesperados, bloqueos con la pantalla en negro y fallos de audio.</li>
<li><strong>Clima:</strong> el tiempo que se quedaba atascado o cambiaba demasiado rápido.</li>
<li><strong>Policía:</strong> nivel de búsqueda que subía, bajaba o se aplicaba sin testigos. Más en <a href="../preguntas/perder-a-la-policia.html">cómo perder a la policía</a>.</li>
<li><strong>Dinero y tiendas:</strong> los intereses de la cuenta BuckMe no se cobraban (ver <a href="../dinero/banco-y-ahorros.html">BuckMe y ahorros</a>), precios mal mostrados, dependientes que no aparecían, tiendas que seguían cerradas demasiado tiempo o no cerraban tras un atraco, Pay 'n' Spray no disponibles y ropa comprada que desaparecía del armario.</li>
<li><strong>Teléfono:</strong> quedarte atrapado en primera persona después de usar el móvil, no poder sacarlo o guardarlo, todas las aplicaciones «no disponibles» y la galería de la cámara llena sin estarlo.</li>
<li><strong>Guardado:</strong> el aviso de que no se pudo autoguardar salía sin motivo.</li>
<li><strong>GPS:</strong> avisos de giro demasiado pronto y rutas a un destino equivocado.</li>
<li><strong>Vehículos:</strong> daños poco realistas con el ajuste de daño reducido, coches que atravesaban el suelo y parachoques que se caían con demasiada facilidad.</li>
<li><strong>Gráficos:</strong> sombras que parpadeaban, estelas y bordes dentados alrededor de los personajes, texturas, y hierba, agua o luces que aparecían de golpe.</li>
<li><strong>Xbox Series X|S:</strong> corrige la tasa de fotogramas incorrecta al reanudar el juego. Según VGC y Final Weapon, eso acaba con el truco de Quick Resume que hacía que el juego fuera a 60 fps.</li>
</ul>
<p><strong>Tamaño:</strong> Rockstar no lo publica. VGC habla de algo más de 1 GB; Vice y Rockstar Intel, recogidos por Cut.Pro, dan 1,18 GB en PS5 y 2,34 GB en Xbox.</p>
<h2>Qué arregló la 01.002.002 (23 de noviembre)</h2>
<ul>
<li>Varios cierres del juego.</li>
<li>El clima que no cambiaba durante mucho tiempo.</li>
<li>El autoguardado, que no funcionaba bien (ver <a href="../preguntas/guardar-partida.html">cómo guardar</a>).</li>
<li>Llamadas que no llegaban, incluidas las que hacen avanzar la historia o desbloquean misiones.</li>
<li>No poder perder el nivel de búsqueda.</li>
<li>La barra de peso muerto del gimnasio, que no se podía usar.</li>
<li>Los compañeros que no entregaban las bolsas del botín para venderlas a los peristas.</li>
</ul>
<p>Pesaba unos 604 MB en PS5 y 1,6 GB en Xbox, según Exputer (Rockstar no publica tamaños).</p>
<h2>Lo que no está en las notas</h2>
<p>Ninguna de las dos menciona trucos de dinero infinito ni contenido nuevo. Según Cut.Pro, a 30 de noviembre nadie había confirmado si el truco de dinero que circula sigue funcionando tras la 01.003.000.</p>
<h2>¿Viene otra?</h2>
<p><span class="chip warn">Sin confirmar</span> Un medio mexicano, El Informador, publicó el 1 de diciembre que habría otra actualización el 7 de diciembre, a partir de una filtración. Rockstar no ha anunciado nada. Lo actualizaremos aquí si sale.</p>
<h2>Qué hacer</h2>
<p>Instala las actualizaciones pendientes antes de jugar. Si el juego no arranca, mira <a href="../problemas/no-carga-errores.html">GTA 6 no carga o no arranca</a>, y para el espacio que necesitas, <a href="../problemas/tamano-descarga.html">cuánto ocupa GTA 6</a>.</p>
<h2>Historial de cambios</h2>
<ul><li>04/12/2026: notas oficiales de la 01.002.002 y la 01.003.000.</li><li>20/11/2026: página creada con las actualizaciones previas al lanzamiento.</li></ul>"""

articulo("novedades/actualizaciones-parches.html",
         title="Parches de GTA 6: notas de la actualización 1.003 (30 de noviembre)",
         h1="Parches de GTA 6: qué arregla cada actualización",
         desc="Notas oficiales de las actualizaciones de GTA 6: la 01.003.000 del 30 de noviembre, con más de 100 arreglos, y la 01.002.002 del 23. Qué cambia y qué no.",
         chip=("ok", "Según las fuentes citadas"),
         answer="La última es la 01.003.000 (Title Update 930.087.001), del 30 de noviembre de 2026. Según las notas oficiales de Rockstar, arregla bloqueos de la historia, cierres, pantallas en negro, el clima, el GPS, la policía y los intereses de BuckMe, sin añadir contenido. Antes salió la 01.002.002, el 23 de noviembre, con 7 arreglos.",
         body=PARCHES,
         sources=[(RS_TU3, "Rockstar Support: notas de la Title Update 930.087.001 (30-11-2026)"),
                  (RS_TU2, "Rockstar Support: actualizaciones de lanzamiento de GTA VI (23-11-2026)"),
                  (VGC_TU3, "VGC: GTA 6 recibe una actualización que corrige unos 120 fallos"),
                  (TALK_TU3, "TalkEsport: las 117 entradas de las notas, por apartados"),
                  (FW_TU3, "Final Weapon: la actualización corrige el truco de Quick Resume"),
                  (CUT_TU3, "Cut.Pro: notas de la 01.003.000, tamaños y lo que no arregla"),
                  (EXP_TU2, "Exputer: primera actualización tras el lanzamiento (23-11-2026)"),
                  (BOOM_PRE, "GTA Boom: las versiones 1.002.000 y 1.002.001 antes del lanzamiento"),
                  (INFORMADOR, "El Informador: filtración de una actualización el 7 de diciembre (sin confirmar)")])

# ---------------------------------------------------------------- online
ONLINE = """<h2>Lo confirmado</h2>
<ul>
<li>Take-Two lo dice en su comunicado oficial de reservas (24 de junio de 2026): «Grand Theft Auto VI features a single-player experience», es decir, el juego incluye una experiencia para un jugador.</li>
<li>La PlayStation Store describe GTA 6 como una experiencia para un jugador.</li>
<li>A 3 de diciembre de 2026, dos semanas después del lanzamiento, Rockstar no ha anunciado un modo online, ni fecha, ni nombre, según Saffarazzi, Techloy y GTABase. Las dos actualizaciones publicadas hasta ahora solo corrigen fallos (ver <a href="actualizaciones-parches.html">parches</a>).</li>
<li>GTA Online (el de GTA V) sigue: Strauss Zelnick, director de Take-Two, dijo en mayo de 2026 que seguirá a la venta.</li>
</ul>
<h2>Lo que es rumor</h2>
<p>Lo más concreto es una declaración no oficial: en septiembre de 2026, Dan Clancy, CEO de Twitch, dijo a Bloomberg que el multijugador llegaría «el año que viene», es decir, en 2027. Según Techloy (2 de diciembre), Clancy matizó después que no sabe la fecha. Rockstar no ha confirmado nada.</p>
<p>Si ves fechas concretas (diciembre de 2026, una «beta» en primavera), vienen de filtradores o de estimaciones de la prensa, no de Rockstar.</p>
<h2>¿Se puede jugar con amigos?</h2>
<p>No. Sin modo online no hay cooperativo ni partidas con otros jugadores. Lo explicamos en <a href="../preguntas/cooperativo.html">¿GTA 6 tiene cooperativo?</a></p>
<h2>Historial de cambios</h2>
<ul><li>04/12/2026: sigue sin anuncio a 3 de diciembre; matiz de Clancy.</li><li>20/11/2026: añadida la declaración oficial de Take-Two sobre la experiencia para un jugador.</li><li>19/11/2026: el juego sale sin modo online.</li></ul>
<h2>Página viva</h2>
<p>Actualizaremos esta página cuando haya un anuncio oficial. La fecha de revisión y el historial de cambios indican cuándo se tocó por última vez.</p>"""

articulo("novedades/gta-6-online.html",
         title="¿GTA 6 tiene online? No, y sigue sin fecha (diciembre de 2026)",
         h1="¿GTA 6 tiene online? Estado a diciembre de 2026",
         desc="GTA 6 sigue sin modo online a 3 de diciembre de 2026. Qué han dicho Rockstar y Take-Two, de dónde sale el rumor de 2027 y qué pasa con GTA Online.",
         answer="No. GTA 6 salió como experiencia para un jugador y, a 3 de diciembre de 2026, Rockstar no ha anunciado ningún modo online, ni fecha ni nombre.",
         body=ONLINE,
         add_sources=[("https://www.saffarazzi.com/games/gta-6-online-release-date/", "Saffarazzi: fecha de GTA 6 Online, lo que se sabe a 3 de diciembre de 2026"),
                      ("https://www.techloy.com/gta-6-online-release-date/", "Techloy: lo que han dicho Rockstar y Take-Two (02-12-2026)"),
                      ("https://www.gtabase.com/articles/gta-6/when-is-gta-6-online-coming-out", "GTABase: cuándo sale GTA 6 Online")])

# ---------------------------------------------------------------- BuckMe
articulo("dinero/banco-y-ahorros.html",
         title="¿Se pierde el dinero al morir en GTA 6? El efectivo sí: usa BuckMe",
         desc="En GTA 6 pierdes el efectivo si mueres o te arrestan, pero no lo que tienes en BuckMe. Cómo funciona la cuenta, los intereses y cuidado con los ahorros familiares.",
         extra=("intereses", """<h2 id="intereses">Intereses de BuckMe: arreglados el 30 de noviembre</h2>
<p>Según las notas oficiales de Rockstar, la actualización del 30 de noviembre corrige un fallo que bloqueaba el cobro de intereses de los saldos de BuckMe. Si no veías intereses, instala la actualización. Más en <a href="../novedades/actualizaciones-parches.html">parches de GTA 6</a>.</p>"""),
         add_sources=[(RS_TU3, "Rockstar Support: notas de la Title Update 930.087.001 (intereses de BuckMe)")])

# ---------------------------------------------------------------- guardado
articulo("preguntas/guardar-partida.html",
         title="Cómo guardar en GTA 6: 15 ranuras y cómo va el autoguardado",
         extra=("fallos-guardado", """<h2 id="fallos-guardado">Fallos del autoguardado, ya corregidos</h2>
<ul>
<li><strong>23 de noviembre:</strong> la actualización 01.002.002 arregla que el juego no autoguardara bien.</li>
<li><strong>30 de noviembre:</strong> la 01.003.000 quita el aviso de que no se pudo autoguardar cuando salía sin motivo.</li>
</ul>
<p>Las dos están en las notas oficiales de Rockstar. Aun así, guarda a mano en otra ranura antes de cada misión importante. Detalles en <a href="../novedades/actualizaciones-parches.html">parches de GTA 6</a>.</p>"""),
         add_sources=[(RS_TU2, "Rockstar Support: actualización del 23-11-2026 (autoguardado)"),
                      (RS_TU3, "Rockstar Support: Title Update 930.087.001 (aviso de autoguardado)")])

# ---------------------------------------------------------------- policía
articulo("preguntas/perder-a-la-policia.html",
         title="Cómo perder a la policía en GTA 6: nivel de búsqueda y perfil criminal",
         extra=("fallos-busqueda", """<h2 id="fallos-busqueda">Si el nivel de búsqueda no baja</h2>
<p>Era un fallo. Según las notas oficiales de Rockstar, la actualización del 23 de noviembre arregla que no se pudiera perder el nivel de búsqueda, y la del 30 de noviembre corrige que subiera, bajara o se aplicara sin que hubiera testigos. Instala la última versión (ver <a href="../novedades/actualizaciones-parches.html">parches</a>).</p>"""),
         add_sources=[(RS_TU2, "Rockstar Support: actualización del 23-11-2026 (nivel de búsqueda)"),
                      (RS_TU3, "Rockstar Support: Title Update 930.087.001 (policía y nivel de búsqueda)")])

# ---------------------------------------------------------------- solo títulos (CTR)
articulo("preguntas/jugar-sin-internet.html",
         title="¿Se puede jugar GTA 6 sin internet? Sí, pero no para instalarlo")
articulo("dinero/coches-garajes.html",
         title="Cómo quedarte un coche robado en GTA 6: Pay 'n' Spray y garajes",
         h1="¿Cómo quedarte un coche robado en GTA 6?")
articulo("problemas/xbox-one-ps4.html",
         title="¿GTA 6 se puede jugar en PS4? No, y en Xbox One solo en la nube",
         h1="¿Se puede jugar GTA 6 en PS4 o Xbox One?")

# ---------------------------------------------------------------- sin internet (mejora para subir posiciones, 04/12 tarde)
PS_HELP = "https://www.playstation.com/es-es/support/games/gta-vi-game/"
PS_SHARE = "https://www.playstation.com/es-es/support/account/ps5-console-sharing-offline-play/"
SIN_INTERNET = """<h2>Jugar sin conexión</h2>
<p>La ficha de la PlayStation Store de España indica que es compatible con el juego offline. La tienda de Xbox avisa de que algunas funciones pueden requerir conexión o una cuenta de Rockstar Games. La campaña es lo único que hay: GTA 6 no tiene modo online (ver <a href="../novedades/gta-6-online.html">estado de GTA 6 Online</a>).</p>
<h2>Cómo prepararlo en PS5</h2>
<p>Hazlo con internet, antes de desconectarte, y con la cuenta que compró el juego:</p>
<ol>
<li>Ve a <strong>Ajustes › Usuarios y cuentas › Otros › Compartir consola y juego sin conexión</strong>.</li>
<li>Elige <strong>Habilitar</strong>.</li>
<li>Abre GTA 6 una vez con conexión para comprobar que arranca.</li>
</ol>
<p>Según PlayStation, esta opción viene activada en la primera PS5 en la que iniciaste sesión, y solo puede estar activa en una consola a la vez. Si juegas con otro usuario de la consola, la cuenta propietaria tiene que tenerla activada en esa PS5.</p>
<h2>Cómo prepararlo en Xbox Series X|S</h2>
<ol>
<li>Ve a <strong>Configuración › Personalización › Mi Xbox principal</strong>.</li>
<li>Elige <strong>Convertir en mi Xbox principal</strong>.</li>
</ol>
<p>Según Shacknews, solo se puede cambiar la Xbox principal cinco veces al año.</p>
<h2>¿Te echa a la hora sin internet?</h2>
<p><span class="chip warn">Sin confirmar</span> Una web francesa, Gamewave, contó el 18 de noviembre, antes del lanzamiento, que en su prueba la PS5 pedía volver a verificar la licencia tras unos 60 minutos sin conexión. games.gg dice que esa reconexión cada hora no está confirmada y no lo hemos visto en ninguna fuente oficial. Lo que sí explicó Sony, según GTA Boom, es que los juegos digitales necesitan una comprobación en línea tras la compra y que después la licencia queda permanente. Si te pasa, conéctate un momento y vuelve a desconectarte.</p>
<h2>Descargarlo sí exige internet</h2>
<p>La edición física no trae disco: es una caja con un código de descarga (ver <a href="../problemas/edicion-fisica-sin-disco.html">edición física sin disco</a>). Siempre hay que bajar el juego entero, que ocupa unos 212 GB según las fuentes citadas (la cifra varía con la versión; ver <a href="../problemas/tamano-descarga.html">cuánto ocupa</a>). Las actualizaciones también necesitan conexión, y conviene instalarlas: la del 30 de noviembre corrige muchos fallos (ver <a href="../novedades/actualizaciones-parches.html">parches</a>).</p>
<h2>Qué no funciona sin internet</h2>
<ul>
<li>Descargar el juego y sus actualizaciones.</li>
<li>Jugar en la nube (Xbox Cloud Gaming), que siempre necesita conexión. Ver <a href="../problemas/xbox-one-ps4.html">GTA 6 en PS4 y Xbox One</a>.</li>
<li>Las funciones que piden cuenta de Rockstar, según la tienda de Xbox.</li>
</ul>
<h2>Si PlayStation Network falla</h2>
<p>Con «Compartir consola y juego sin conexión» activado puedes jugar aunque PSN esté caído. Si aun así no arranca, revisa las <a href="../problemas/no-carga-errores.html">soluciones cuando GTA 6 no carga</a> y la <a href="../problemas/psn-caido-inicio-sesion.html">página de PSN caído</a>.</p>"""

articulo("preguntas/jugar-sin-internet.html",
         desc="Sí: GTA 6 se juega sin internet una vez descargado. Cómo activarlo en PS5 y Xbox paso a paso, qué pasa con la licencia y qué no funciona sin conexión.",
         answer="Sí. Es un juego para un jugador y la PlayStation Store lo marca como compatible con juego sin conexión. Para que funcione, activa antes «Compartir consola y juego sin conexión» en PS5 o «Mi Xbox principal» en Xbox. Lo que sí necesita internet es descargarlo, también con la edición física, y las actualizaciones.",
         chip=("ok", "Según las fuentes citadas"),
         body=SIN_INTERNET,
         add_sources=[(PS_SHARE, "PlayStation: cómo activar Compartir consola y juego sin conexión"),
                      (PS_HELP, "PlayStation: solución de problemas de GTA VI"),
                      ("https://www.shacknews.com/article/151439/how-to-play-gta6-offline", "Shacknews: cómo jugar a GTA 6 sin conexión (19-11-2026)"),
                      ("https://games.gg/grand-theft-auto-vi/guides/can-you-play-grand-theft-auto-6-offline/", "games.gg: ¿se puede jugar a GTA 6 sin conexión?"),
                      ("https://gamewave.fr/gta-6/gta-6-peut-on-jouer-hors-ligne-sans-connexion-internet/", "Gamewave (francés): prueba sin conexión en PS5 (18-11-2026)"),
                      ("https://www.gtaboom.com/sony-playstation-30-day-drm-timer-explained-9a9a", "GTA Boom: Sony explica la comprobación de licencia de los juegos digitales")])

# ---------------------------------------------------------------- enlaces e índices con el título o la descripción antiguos
for p in ROOT.rglob("*.html"):
    rel = p.relative_to(ROOT).as_posix()
    if rel.startswith((".git", "en/", "herramientas/")):
        continue
    s0 = s = p.read_text(encoding="utf-8")
    for viejo, nuevo in cambios_titulo.items():
        for v in {viejo, html.escape(viejo, quote=False), html.escape(viejo)}:
            s = s.replace(f">{v}</a></li>", f">{html.escape(nuevo, quote=False)}</a></li>")
            s = s.replace(f'<span class="item-t">{v}</span>', f'<span class="item-t">{html.escape(nuevo, quote=False)}</span>')
    for viejo, nuevo in cambios_desc.items():
        for v in {viejo, html.escape(viejo, quote=False), html.escape(viejo)}:
            s = s.replace(f'<span class="item-d">{v}</span>', f'<span class="item-d">{html.escape(nuevo, quote=False)}</span>')
    if s != s0:
        escribir(rel, s)
print("títulos cambiados:", len(cambios_titulo), "descripciones:", len(cambios_desc))

