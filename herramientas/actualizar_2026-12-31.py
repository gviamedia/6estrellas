#!/usr/bin/env python3
"""Revisión semanal del 31/12/2026 (español; el inglés está en paginas_en.py).

actualizaciones-parches: a 31/12 no consta ninguna actualización posterior a la 01.003.001 (8/12);
la fecha del 4 de enero que circula es una suposición de Game Rant (26/12), no un anuncio.
Idempotente. Uso: python herramientas/actualizar_2026-12-31.py
"""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
f = ROOT / "novedades/actualizaciones-parches.html"
s0 = s = f.read_text(encoding="utf-8")
nuevo = (" A 31 de diciembre de 2026 no consta ninguna posterior; la fecha del 4 de enero que circula es una suposición "
         "de la prensa (Game Rant, 26/12), no un anuncio de Rockstar.")
viejo = "La anterior, la 01.003.000 del 30 de noviembre, trajo más de 100 arreglos.</p></div>"
if nuevo not in s:
    assert viejo in s
    s = s.replace(viejo, "La anterior, la 01.003.000 del 30 de noviembre, trajo más de 100 arreglos." + nuevo + "</p></div>", 1)
s = s.replace("Revisado el 16 de diciembre de 2026", "Revisado el 31 de diciembre de 2026")
s = s.replace('<time datetime="2026-12-16">', '<time datetime="2026-12-31">')
if s != s0:
    f.write_text(s, encoding="utf-8", newline="")
    print("ok")
