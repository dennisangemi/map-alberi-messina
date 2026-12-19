# map-alberi-messina

Rappresentazione del dataset degli alberi del Comune di Messina con attenzione alla propensione al cedimento

**[Apri la mappa](https://dennisangemi.github.io/map-alberi-messina/)**

![Anteprima della dashboard](preview.png)

Demo per intervento a conferenza "Idee aperte: come la condivisione sta cambiando il mondo. 14 febbraio 2026, Messina"

## Dati

La pagina interroga in diretta il DataStore CKAN del dataset [Alberi Messina](https://dati.comune.messina.it/dataset/alberi-messina), chiedendo solo le colonne che usa. Quando la risorsa CSV viene aggiornata sul portale, la mappa si aggiorna da sola.

I nomi delle colonne sono elencati in `FIELDS` dentro `index.html`: se cambiano sul portale vanno aggiornati anche lì.

Dalla rete comunale `dati.comune.messina.it` risolve in un IP privato, quindi Chrome chiede il permesso di accesso alla rete locale: va consentito per vedere gli alberi. Dalle altre reti non succede.

## Sviluppo

Non ci sono dipendenze da installare. Per provare la pagina in locale:

```
python3 -m http.server
```

Mappa di sfondo: [OpenFreeMap](https://openfreemap.org), stile Positron.
