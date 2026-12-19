# map-alberi-messina

Rappresentazione del dataset degli alberi del Comune di Messina con attenzione alla propensione al cedimento

**[Apri la mappa](https://dennisangemi.github.io/map-alberi-messina/)**

![Anteprima della dashboard](preview.png)

Demo per intervento a conferenza "Idee aperte: come la condivisione sta cambiando il mondo. 14 febbraio 2026, Messina"

## Dati

La fonte è il dataset [Alberi Messina](https://dati.comune.messina.it/dataset/alberi-messina) del portale open data comunale. La pagina legge `alberi.geojson`, una copia con i soli campi usati dalla mappa, ricavata dal DataStore CKAN.

Il browser non interroga direttamente il portale perché dalla rete comunale `dati.comune.messina.it` risolve in un IP privato e Chrome chiede il permesso di accesso alla rete locale.

Quando il dataset cambia, rigenera la copia e fai commit e push:

```
python3 scripts/update_data.py
```

## Sviluppo

Non ci sono dipendenze da installare. Per provare la pagina in locale:

```
python3 -m http.server
```

Mappa di sfondo: [OpenFreeMap](https://openfreemap.org), stile Positron.
