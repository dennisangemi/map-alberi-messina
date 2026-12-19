# map-alberi-messina
Rappresentazione del dataset degli alberi del Comune di Messina con attenzione alla propensione al cedimento

Demo per intervento a conferenza "Idee aperte: come la condivisione sta cambiando il mondo. 14 febbraio 2026, Messina"

## Dati

La pagina legge `alberi.geojson`, una copia ridotta del dataset [Alberi Messina](https://dati.comune.messina.it/dataset/alberi-messina) con i soli campi usati dalla mappa. Il browser non contatta il portale: dalla rete comunale risolve in un IP privato e Chrome chiederebbe il permesso di accesso alla rete locale.

Quando il dataset cambia sul portale, rigenera il file e fai commit e push:

```
python3 scripts/update_data.py
```
