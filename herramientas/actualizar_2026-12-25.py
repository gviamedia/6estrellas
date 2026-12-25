#!/usr/bin/env python3
"""Revisión semanal del 24/12/2026, hecha el 25/12 (páginas en español; la inglesa está en paginas_en.py).

Correcciones de lo publicado por la tarea diaria:
- repetir-misiones: el título prometía «hay truco»; ahora dice lo que hay (volver atrás con un guardado).
- armas: respuesta corta sin el arranque de palabras clave, «Lucia» sin tilde (nombre oficial) y la lista
  de Beebom, anterior al lanzamiento, marcada «Sin confirmar».
- trofeos-logros: fuera la frase sobre «la copia de GTABase que pudimos leer».
Idempotente. Uso: python herramientas/actualizar_2026-12-25.py
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def cambiar(rel, pares, titulo=None):
    f = ROOT / rel
    s0 = f.read_text(encoding="utf-8")
    s = s0
    for viejo, nuevo in pares:
        if nuevo in s and viejo not in s:
            continue
        assert viejo in s, f"{rel}: no encuentro {viejo[:70]!r}"
        s = s.replace(viejo, nuevo)
    if titulo:
        s = re.sub(r"<title>.*?</title>", f"<title>{titulo}</title>", s, count=1)
        s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + titulo, s, count=1)
    if s != s0:
        f.write_text(s, encoding="utf-8", newline="")
        print("ok", rel)
    else:
        print("sin cambios", rel)


cambiar("preguntas/repetir-misiones.html", [], titulo="¿Se pueden repetir misiones en GTA 6? No, pero puedes volver atrás")

cambiar("preguntas/armas.html", [
    ("<p>Armas de GTA 6: según GTABase hay 205 confirmadas,", "<p>Según GTABase, GTA 6 tiene 205 armas confirmadas,"),
    ("Lucía", "Lucia"),
    ("<p>Los nombres concretos que sí circulan vienen de Beebom,",
     '<p><span class="chip warn">Sin confirmar</span> Los nombres concretos que sí circulan vienen de Beebom,'),
])

cambiar("preguntas/trofeos-logros.html", [
    (" El 22 de diciembre la copia de GTABase que pudimos leer aún mostraba la tabla como «por anunciar», así que no pudimos volver a comprobar ahí las cifras; por eso las damos como «según» y no como dato oficial.",
     " Por eso damos la cifra como «según» esas webs y no como dato oficial."),
])
