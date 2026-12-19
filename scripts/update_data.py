#!/usr/bin/env python3
"""Genera alberi.geojson (solo i campi usati dalla mappa) dal portale CKAN.

package_show individua la risorsa GeoJSON corrente, senza URL cablati.
Il DataStore non è usato perché la tabella non contiene le coordinate.
"""
import html
import json
import urllib.request
from pathlib import Path

API = "https://dati.comune.messina.it/api/3/action"
DATASET = "alberi-messina"
OUT = Path(__file__).resolve().parent.parent / "alberi.geojson"
FIELDS = ["CPC", "VIGORIA", "SPECIE_VL", "ALTEZZA", "DIAMETRO", "DATA_RILIE", "LUOGO"]


def get_json(url):
    with urllib.request.urlopen(url, timeout=120) as response:
        return json.load(response)


def clean(value):
    # Nel GeoJSON di origine gli apostrofi sono scritti come &#39;
    return html.unescape(value) if isinstance(value, str) else value


def main():
    package = get_json(f"{API}/package_show?id={DATASET}")
    if not package["success"]:
        raise SystemExit(f"Errore CKAN: {package.get('error')}")

    resource = next(
        (r for r in package["result"]["resources"] if r["format"].lower() == "geojson"), None
    )
    if resource is None:
        raise SystemExit("Nessuna risorsa GeoJSON nel dataset")

    features = []
    for f in get_json(resource["url"])["features"]:
        if not f["geometry"]:
            continue
        missing = [k for k in FIELDS if k not in f["properties"]]
        if missing:
            raise SystemExit(f"Campi mancanti nella sorgente: {missing}")
        lon, lat = f["geometry"]["coordinates"][:2]
        features.append({
            "type": "Feature",
            "properties": {k: clean(f["properties"][k]) for k in FIELDS},
            # 6 decimali = circa 10 cm
            "geometry": {"type": "Point", "coordinates": [round(lon, 6), round(lat, 6)]},
        })
    if not features:
        raise SystemExit("Sorgente vuota: mantengo i dati esistenti")

    data = {
        "type": "FeatureCollection",
        # CKAN restituisce date UTC senza indicare il fuso
        "last_modified": (resource.get("last_modified") or resource["created"]) + "Z",
        "features": features,
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(features)} alberi, {OUT.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
