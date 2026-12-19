#!/usr/bin/env python3
"""Genera alberi.geojson dal DataStore CKAN, con i soli campi usati dalla mappa."""
import html
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

API = "https://dati.comune.messina.it/api/3/action"
RESOURCE_ID = "8acd50ac-28c6-4f9b-950d-ffdb4ce8d5ef"
OUT = Path(__file__).resolve().parent.parent / "alberi.geojson"
FIELDS = [
    "classe_propensione_cedimento",
    "vigoria",
    "specie_volgare",
    "altezza",
    "diametro_cm",
    "data_rilievo",
    "luogo",
]
LIMIT = 32000  # massimo di righe per richiesta previsto da CKAN


def call(action, **params):
    # Un campo inesistente o un errore CKAN risponde con HTTP 4xx: urlopen solleva l'eccezione
    with urlopen(f"{API}/{action}?{urlencode(params)}", timeout=120) as response:
        return json.load(response)["result"]


def clean(value):
    # Il dataset contiene qualche entità HTML (&#39;) e celle vuote come ""
    return html.unescape(value) or None if isinstance(value, str) else value


def to_feature(record):
    return {
        "type": "Feature",
        "properties": {field: clean(record[field]) for field in FIELDS},
        # 6 decimali = circa 10 cm
        "geometry": {
            "type": "Point",
            "coordinates": [round(record["lon"], 6), round(record["lat"], 6)],
        },
    }


def main():
    resource = call("resource_show", id=RESOURCE_ID)
    result = call(
        "datastore_search",
        resource_id=RESOURCE_ID,
        fields=",".join([*FIELDS, "lat", "lon"]),
        sort="_id",
        limit=LIMIT,
    )
    records = result["records"]
    if not records or len(records) != result["total"]:
        raise SystemExit(f"Dati incompleti: {len(records)} righe su {result['total']}")

    data = {
        "type": "FeatureCollection",
        # CKAN restituisce date UTC senza indicare il fuso
        "last_modified": resource["last_modified"] + "Z",
        "features": [to_feature(record) for record in records],
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(records)} alberi, {OUT.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
