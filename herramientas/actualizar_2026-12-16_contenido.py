"""Ampliación de páginas cortas (16/12/2026), tras el rechazo de AdSense por «contenido de poco valor».

Idempotente: reescribe respuesta, cuerpo, fuentes y fechas de cada página. Uso: python herramientas/actualizar_2026-12-16_contenido.py
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FECHA_ISO, FECHA = "2026-12-16", "16 de diciembre de 2026"


def fuentes(lista):
    return "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{t}</a></li>' for u, t in lista)


PAGINAS = {
"preguntas/notas-analisis.html": dict(
 answer="Un 99 en Metacritic, la nota más alta de la historia empatada con Zelda: Ocarina of Time, y un 98 en OpenCritic con 166 análisis (a 16 de diciembre de 2026). Además, ganó el premio al juego del año en The Game Awards 2026.",
 prose="""<h2>Las medias</h2>
<table>
<thead><tr><th>Agregador</th><th>Nota</th><th>Análisis</th><th>Fecha del dato</th></tr></thead>
<tbody>
<tr><td>Metacritic</td><td>99</td><td>109</td><td>18/11/2026 (Dexerto)</td></tr>
<tr><td>Metacritic (PS5)</td><td>99</td><td>unos 150</td><td>19/11/2026 (Vandal)</td></tr>
<tr><td>OpenCritic</td><td>98</td><td>166</td><td>16/12/2026 (OpenCritic)</td></tr>
</tbody>
</table>
<p>Con el 99, GTA 6 empata con The Legend of Zelda: Ocarina of Time como el juego mejor valorado de Metacritic, según Dexerto y Vandal. La cifra de análisis sube según se publican más, pero la media apenas se ha movido desde el lanzamiento.</p>
<h2>Algunas notas</h2>
<ul>
<li><strong>10/10:</strong> IGN, Push Square y Vandal.</li>
<li><strong>Sin nota:</strong> Kotaku, que no puntúa los juegos.</li>
</ul>
<h2>Premios: The Game Awards 2026</h2>
<p>GTA 6 ganó ocho premios, el de juego del año entre ellos, según Wccftech y The Loadout (11 y 14 de diciembre). Es el primer juego del año de Rockstar en esta gala.</p>
<ul>
<li>Juego del año</li>
<li>Mejor dirección</li>
<li>Mejor narrativa</li>
<li>Mejor banda sonora y música</li>
<li>Mejor diseño de sonido</li>
<li>Mejor interpretación: Manni L. Perez, la actriz de Lucia (más sobre el reparto en <a href="../lugares/personajes-actores.html">actores y voces</a>)</li>
<li>Mejor juego de acción y aventura</li>
<li>Premio del público (Players' Voice), el único que vota la gente</li>
</ul>
<p>Sumando los dos premios al juego más esperado de 2024 y 2025, es el juego con más premios en la historia de la gala, según Wccftech. En una sola edición no supera los nueve de Clair Obscur: Expedition 33 en 2025.</p>
<h2>Nota de la crítica y opinión de los jugadores</h2>
<p>La nota de Metacritic y OpenCritic es la media de los medios especializados. Las notas de los usuarios van aparte y se mueven más con los problemas del momento, como los fallos de los primeros días (ver <a href="../problemas/no-carga-errores.html">errores y fallos de carga</a>) o los cambios de los parches (ver <a href="../novedades/actualizaciones-parches.html">actualizaciones</a>). Si te interesa saber si te va a gustar, mira también <a href="cuanto-dura.html">cuánto dura</a> y <a href="../problemas/ps5-pro-ps5-xbox.html">en qué consola se ve mejor</a>.</p>""",
 fuentes=[("https://www.dexerto.com/gta/gta-6-is-the-joint-best-reviewed-game-of-the-all-time-3429300/", "Dexerto: GTA 6 empata como el juego mejor valorado (18/11/2026)"),
          ("https://opencritic.com/game/15398/x/reviews", "OpenCritic: análisis de Grand Theft Auto VI (consultado el 16/12/2026)"),
          ("https://www.thewrap.com/industry-news/tech/gta-vi-review-roundup/", "TheWrap: resumen de análisis de GTA 6"),
          ("https://vandal.elespanol.com/noticia/2026322031/gta-6-en-directo-ltimas-noticias-reacciones-y-todo-sobre-el-lanzamiento-del-juego-de-rockstar/", "Vandal: GTA 6 en directo (lanzamiento)"),
          ("https://wccftech.com/grand-theft-auto-vi-wins-goty-tga-2026-most-awarded-game/", "Wccftech: GTA VI gana el juego del año en The Game Awards 2026 (11/12/2026)"),
          ("https://theloadout.com/gta-6-wins-game-of-the-year-and-8-awards-at-the-game-awards-2026", "The Loadout: GTA 6 gana ocho premios (14/12/2026)")]),

"preguntas/primera-persona.html": dict(
 answer="No. A 16 de diciembre de 2026, GTA 6 no tiene modo en primera persona y Rockstar no ha anunciado que vaya a llegar. Solo pasas a primera persona al apuntar con algunas armas. El truco del teléfono que lo activaba se corrigió en el parche del 30 de noviembre.",
 prose="""<p>GTA V permite jugar todo en primera persona desde su versión de PS4, Xbox One y PC. GTA 6 no lo incluye. Lo explicó Rob Nelson, de Rockstar North, en una entrevista con el youtuber Davy Jones recogida por VICE antes del lanzamiento.</p>
<p>Lo que sí existe es una vista en primera persona al apuntar con determinadas armas.</p>
<h2>El truco del teléfono (ya corregido)</h2>
<p>En las primeras semanas, los jugadores descubrieron que, usando el teléfono del juego dentro de un vehículo con cierta combinación de botones, la cámara se quedaba fija en primera persona. Se podía conducir, pasear y disparar así; para volver a tercera persona había que cargar una partida (Dexerto, 30/11/2026).</p>
<p>La actualización del 30 de noviembre lo eliminó. Sus notas oficiales dicen que se arregló «un problema por el que el jugador se quedaba atascado en vista en primera persona tras usar el teléfono del juego».</p>
<p>Horas después circuló otro método, que según Notebookcheck necesita un garaje lleno, un coche propio «y algo de suerte» (1/12/2026). <strong>Sin confirmar:</strong> no hemos encontrado una segunda fuente con los pasos, y Rockstar puede volver a corregirlo en cualquier parche. Si lo pruebas, guarda antes, porque es un fallo del juego y no una opción.</p>
<h2>¿Llegará más adelante?</h2>
<p>No hay ningún anuncio. Tras el parche, muchos jugadores han pedido un modo oficial, según Dexerto, pero Rockstar no ha dicho nada. En GTA V la primera persona llegó con la versión de PS4 y Xbox One (noviembre de 2014), más de un año después del lanzamiento original de 2013, pero eso no garantiza nada para GTA 6. Lo que cambie lo veremos en las <a href="../novedades/actualizaciones-parches.html">notas de cada actualización</a>.</p>
<h2>Relacionado</h2>
<ul>
<li>Cómo se cambia de personaje: <a href="cambiar-jason-lucia.html">cambiar entre Jason y Lucia</a>.</li>
<li>Qué se ve mejor en cada consola: <a href="../problemas/ps5-pro-ps5-xbox.html">PS5 Pro, PS5 y Xbox Series</a>.</li>
</ul>""",
 fuentes=[("https://www.vice.com/en/article/will-gta-6-have-first-person-mode/", "VICE: ¿tendrá GTA 6 primera persona? (28/08/2026)"),
          ("https://www.dexerto.com/gaming/gta-6-players-demand-first-person-mode-after-rockstar-patches-out-glitch-to-access-it-3432167/", "Dexerto: los jugadores piden la primera persona tras el parche (30/11/2026)"),
          ("https://www.notebookcheck.net/GTA-6-first-person-mode-is-back-just-a-few-hours-after-the-fix.1464576.0.html", "Notebookcheck: vuelve la primera persona horas después del parche (1/12/2026)")]),

"dinero/coches-garajes.html": dict(
 answer="Para quedarte un coche robado, regístralo en un Pay 'n' Spray y guárdalo en un garaje. Hay cuatro garajes gratis que se desbloquean con la historia (8 plazas en total) y ocho en venta, de una plaza cada uno, desde 5.000 $ (4.000 $ con BuckMe Gold).",
 prose="""<h2>Registrar coches robados</h2>
<p>Según PC Games, los coches robados hay que registrarlos en Pay 'n' Spray para poder conservarlos. Los que no registres salen en gris en el radar y desaparecen al reiniciar.</p>
<h2>Garajes gratis de la historia</h2>
<p>Se desbloquean al avanzar en la historia, según KeenGamer (2/12/2026). No damos los nombres de las misiones para no destripar nada.</p>
<table>
<thead><tr><th>Garaje</th><th>Zona</th><th>Plazas</th><th>Cuándo</th></tr></thead>
<tbody>
<tr><td>Port Gellhorn Station</td><td>Port Gellhorn</td><td>1</td><td>Capítulo 2 (el primero)</td></tr>
<tr><td>Thompson Court</td><td>Ocean Beach</td><td>2</td><td>Capítulo 4</td></tr>
<tr><td>NE 15th Street</td><td>Stockyard</td><td>2</td><td>Capítulo 5</td></tr>
<tr><td>Pegassi Residences</td><td>Tequesta Retreat</td><td>3</td><td>Capítulo 5</td></tr>
</tbody>
</table>
<p>Las ediciones especiales suman uno más: la Ultimate trae el de Paradise y el Pack Vintage Vice City de las reservas, el de Shore Court (Beebom).</p>
<h2>Garajes en venta</h2>
<p>Se compran con la app Vice City Real Estate del teléfono. Cada uno tiene una plaza. Precios según KeenGamer; Beebom da los mismos importes con el descuento ya aplicado.</p>
<table>
<thead><tr><th>Garaje</th><th>Zona</th><th>Precio</th><th>Con BuckMe Gold</th></tr></thead>
<tbody>
<tr><td>Mitchell Auto Center</td><td>Port Gellhorn</td><td>5.000 $</td><td>4.000 $</td></tr>
<tr><td>Persistence Road</td><td>Belville oeste</td><td>9.500 $</td><td>7.600 $</td></tr>
<tr><td>7th Avenue</td><td>Salton, junto al aeropuerto</td><td>15.000 $</td><td>12.000 $</td></tr>
<tr><td>Store n' Bolt</td><td>Ambrosia norte</td><td>21.000 $</td><td>16.800 $</td></tr>
<tr><td>Wyatt Motors</td><td>Ambrosia</td><td>27.000 $</td><td>21.600 $</td></tr>
<tr><td>Vela Rota Drive</td><td>Capri</td><td>30.000 $</td><td>24.000 $</td></tr>
<tr><td>Bonita Court</td><td>Washington Island</td><td>42.500 $</td><td>34.000 $</td></tr>
<tr><td>Atlantic Court</td><td>Ocean Beach</td><td>50.000 $</td><td>40.000 $</td></tr>
</tbody>
</table>
<p>Comprarlos todos cuesta 200.000 $ (160.000 $ con descuento) y da 8 plazas más. Si vas justo de dinero, empieza por los baratos: todos dan una sola plaza. Ideas para conseguirlo en <a href="ganar-dinero.html">cómo ganar dinero</a> y qué es BuckMe Gold en <a href="banco-y-ahorros.html">el banco BuckMe</a>.</p>
<p>Antes del lanzamiento, PC Games (8/09/2026, citando una entrevista de Famitsu con Rockstar) contaba que al principio solo caben 3 vehículos propios.</p>
<h2>Que te traigan el coche</h2>
<p>El servicio Scooter Bros te acerca un coche que pidas, según Push Square.</p>
<h2>Vender en lugar de guardar</h2>
<p>Si no quieres quedarte el coche, Pay 'n' Spray también lo compra. Es una forma de <a href="ganar-dinero.html">ganar dinero al principio</a>. ¿Buscas el más rápido para guardarlo? Mira <a href="coche-mas-rapido.html">el coche más rápido</a>.</p>""",
 fuentes=[("https://www.keengamer.com/articles/guides/gta-6-all-garage-locations-and-prices/", "KeenGamer: todos los garajes y precios de GTA 6 (2/12/2026)"),
          ("https://beebom.com/gta-6-garage-locations/", "Beebom: garajes de GTA 6 y sus precios (actualizado el 25/11/2026)"),
          ("https://www.pushsquare.com/reviews/ps5/grand-theft-auto-6", "Push Square: análisis de GTA 6"),
          ("https://www.pcgames.de/GTA-6-Spiel-55239/News/Garage-Diebstahl-Autos-Fahrzeuge-1553128/", "PC Games: garajes y vehículos en GTA 6 (8/09/2026)"),
          ("https://www.gamesradar.com/games/grand-theft-auto/gta-6-make-money-fast/", "GamesRadar: dinero rápido en GTA 6")]),

"problemas/tamano-descarga.html": dict(
 answer="Hasta 212 GB libres según la consola, según Rockstar, más lo que ocupan los parches (de 0,6 a 2,3 GB cada uno hasta el 8 de diciembre). En PS5 y Xbox Series el juego tiene que estar en el almacenamiento interno o en una ampliación compatible para poder jugar.",
 prose="""<h2>Espacio</h2>
<p>Rockstar pide hasta 212 GB de espacio libre según el dispositivo. La edición en caja tampoco te lo ahorra: no trae disco, sino un código de descarga (ver <a href="edicion-fisica-sin-disco.html">edición física sin disco</a>).</p>
<h2>Cuánto ocupan los parches</h2>
<p>Rockstar no publica los tamaños. Estos son los que dan los medios; detalle de cada versión en <a href="../novedades/actualizaciones-parches.html">actualizaciones y parches</a>.</p>
<table>
<thead><tr><th>Actualización</th><th>PS5</th><th>Xbox Series</th><th>Según</th></tr></thead>
<tbody>
<tr><td>13/11 (antes del lanzamiento)</td><td>~1 GB</td><td>~2,2 GB</td><td>Forbes</td></tr>
<tr><td>16/11 (antes del lanzamiento)</td><td>~600 MB</td><td>~1,6 GB</td><td>Forbes</td></tr>
<tr><td>30/11 (01.003.000)</td><td>~1,18 GB</td><td>~2,34 GB</td><td>Vice y Rockstar Intel</td></tr>
<tr><td>8/12 (01.003.001)</td><td>~612 MB</td><td>~1,77 GB</td><td>Insider Gaming</td></tr>
</tbody>
</table>
<p>Deja unos gigas de margen además de los 212 GB: cada parche necesita espacio para descargarse antes de instalarse.</p>
<h2>Si no te cabe</h2>
<ul>
<li><strong>PS5:</strong> según Sony, admite un SSD M.2 compatible de hasta 8 TB, desde el que se juega directamente. Un disco USB externo sirve para guardar juegos de PS5, pero hay que pasarlos al SSD interno o al M.2 para jugar.</li>
<li><strong>Xbox Series X|S:</strong> según Xbox, los juegos optimizados para Series se juegan desde el SSD interno o desde la tarjeta de expansión de almacenamiento. Un disco USB sirve para guardarlos y moverlos, no para jugarlos.</li>
<li><strong>Borra lo que no uses:</strong> en las dos consolas puedes ver cuánto ocupa cada juego en los ajustes de almacenamiento y desinstalar sin perder las partidas guardadas en la nube.</li>
</ul>
<h2>Precarga y hora de desbloqueo (lanzamiento)</h2>
<p>La precarga empezó el 10 de noviembre: en PS5, a medianoche hora local; en Xbox, a las 00:00 GMT en todo el mundo (la 1:00 en la España peninsular). El juego se desbloqueó el 19 de noviembre a las 00:00 hora local (en Canarias, a la 1:00 peninsular). Si veías el 18 de noviembre como fecha en las tiendas, era por la conversión horaria.</p>
<p>¿Problemas al descargar o al iniciar? Mira <a href="no-carga-errores.html">GTA 6 no carga: errores y soluciones</a>.</p>""",
 fuentes=[("https://support.rockstargames.com/articles/M6h7B5fJZMwG1dnzQkt4Z/grand-theft-auto-vi-installation-requirements", "Rockstar Support: requisitos de instalación de GTA VI"),
          ("https://support.rockstargames.com/articles/29jV3Cv2cCgvwM1XgtMO5o/grand-theft-auto-vi-regional-pre-load-and-release-times-on-playstation-5-and-xbox-series-x-or-s", "Rockstar Support: precarga y horas de lanzamiento"),
          ("https://www.forbes.com/sites/erikkain/2026/11/16/gta-6-release-date-time-ps5-xbox-series-x-download-size-day-one-update/", "Forbes: hora, tamaño y actualizaciones de GTA 6 (16/11/2026)"),
          ("https://insider-gaming.com/gta-6-december-8-update-full-patch-notes-download-size/", "Insider Gaming: tamaño de la actualización del 8 de diciembre"),
          ("https://www.playstation.com/es-es/accessories/storage-solutions/", "PlayStation: soluciones de almacenamiento para PS5"),
          ("https://news.xbox.com/en-us/2020/09/24/xbox-series-x-and-xbox-series-s-custom-storage-solution-primer/", "Xbox Wire: almacenamiento en Xbox Series X|S"),
          ("https://www.eldiario.es/spin/horarios-lanzamiento-gta-6-paises-hora-empieza-jugarse-pm_1_13654645.html", "elDiario.es: horarios de lanzamiento de GTA 6")]),
}


def aplicar(ruta, d):
    p = RAIZ / ruta
    s = p.read_text(encoding="utf-8")
    s, n1 = re.subn(r'(<div class="answer"><p class="answer-label">Respuesta corta</p><p>).*?(</p></div>)',
                    lambda m: m.group(1) + d["answer"] + m.group(2), s, count=1, flags=re.S)
    s, n2 = re.subn(r'(<div class="prose">\n).*?(\n</div>\n<section class="sources">)',
                    lambda m: m.group(1) + d["prose"] + m.group(2), s, count=1, flags=re.S)
    s, n3 = re.subn(r'(<section class="sources"><h2>Fuentes</h2><ul>).*?(</ul>)',
                    lambda m: m.group(1) + fuentes(d["fuentes"]) + m.group(2), s, count=1, flags=re.S)
    s = re.sub(r'revisadas el \d+ de \w+ de 2026', f"revisadas el {FECHA}", s)
    s = re.sub(r'<time datetime="[\d-]+">Revisado el [^<]*</time>', f'<time datetime="{FECHA_ISO}">Revisado el {FECHA}</time>', s, count=1)
    assert (n1, n2, n3) == (1, 1, 1), (ruta, n1, n2, n3)
    p.write_text(s, encoding="utf-8")
    print("ok", ruta)


if __name__ == "__main__":
    for r, d in PAGINAS.items():
        aplicar(r, d)
