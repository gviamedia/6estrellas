#!/usr/bin/env python3
"""Descarga los datos de Search Console de sc-domain:6estrellas.org con la API (cuenta de servicio).

Lo ejecuta .github/workflows/search-console.yml con el secreto GSC_CREDENCIALES (la clave JSON de la
cuenta de servicio, con permiso «Restringido» en Search Console). Los datos NO se suben al repositorio
(la web publica todo el repo): se guardan como artefacto de GitHub Actions, que es privado.

Salida en la carpeta indicada (por defecto datos-sc/):
- resumen.json      últimos 7 días frente a los 7 anteriores y últimos 28 días (clics, impresiones, CTR, posición)
- consultas-7d.csv  consulta + página, últimos 7 días (hasta 1000 filas, de más a menos impresiones)
- consultas-28d.csv lo mismo para 28 días
- paginas-28d.csv   por página, últimos 28 días

Las fechas acaban 3 días antes de hoy porque Search Console tarda en consolidar los datos.
Uso local (con la clave en un archivo): GSC_CREDENCIALES="$(cat clave.json)" python herramientas/search_console.py
"""
import csv, datetime as dt, json, os, pathlib, sys

from google.oauth2 import service_account
from google.auth.transport.requests import AuthorizedSession

SITIO = "sc-domain:6estrellas.org"
API = "https://searchconsole.googleapis.com/webmasters/v3/sites/{}/searchAnalytics/query"


def sesion():
    info = json.loads(os.environ["GSC_CREDENCIALES"])
    cred = service_account.Credentials.from_service_account_info(
        info, scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
    return AuthorizedSession(cred)


def consulta(s, ini, fin, dims=(), filas=1000):
    url = API.format(SITIO.replace(":", "%3A"))
    cuerpo = {"startDate": ini.isoformat(), "endDate": fin.isoformat(), "type": "web", "rowLimit": filas}
    if dims:
        cuerpo["dimensions"] = list(dims)
    r = s.post(url, json=cuerpo, timeout=60)
    if r.status_code != 200:
        sys.exit(f"Error {r.status_code} de la API: {r.text[:500]}")
    return r.json().get("rows", [])


def total(filas):
    if not filas:
        return {"clics": 0, "impresiones": 0, "ctr": 0.0, "posicion": None}
    f = filas[0]
    return {"clics": f["clicks"], "impresiones": f["impressions"], "ctr": round(f["ctr"] * 100, 2),
            "posicion": round(f["position"], 1)}


def guardar_csv(ruta, filas, dims):
    filas = sorted(filas, key=lambda f: -f["impressions"])
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(list(dims) + ["clics", "impresiones", "ctr_%", "posicion"])
        for f in filas:
            w.writerow(f["keys"] + [f["clicks"], f["impressions"], round(f["ctr"] * 100, 2), round(f["position"], 1)])


def main():
    salida = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "datos-sc")
    salida.mkdir(parents=True, exist_ok=True)
    s = sesion()
    fin = dt.date.today() - dt.timedelta(days=3)
    ini7 = fin - dt.timedelta(days=6)
    fin_ant, ini_ant = ini7 - dt.timedelta(days=1), ini7 - dt.timedelta(days=7)
    ini28 = fin - dt.timedelta(days=27)
    resumen = {
        "generado": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"),
        "ultimos_7": {"desde": ini7.isoformat(), "hasta": fin.isoformat(), **total(consulta(s, ini7, fin))},
        "7_anteriores": {"desde": ini_ant.isoformat(), "hasta": fin_ant.isoformat(), **total(consulta(s, ini_ant, fin_ant))},
        "ultimos_28": {"desde": ini28.isoformat(), "hasta": fin.isoformat(), **total(consulta(s, ini28, fin))},
    }
    (salida / "resumen.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")
    guardar_csv(salida / "consultas-7d.csv", consulta(s, ini7, fin, ("query", "page")), ("consulta", "pagina"))
    guardar_csv(salida / "consultas-28d.csv", consulta(s, ini28, fin, ("query", "page")), ("consulta", "pagina"))
    guardar_csv(salida / "paginas-28d.csv", consulta(s, ini28, fin, ("page",)), ("pagina",))
    print(json.dumps(resumen, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
