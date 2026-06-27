# TdP Chinook Exam Guide

Guida operativa per l'esame TdP su database **Chinook**, organizzata nel modo pratico:

```text
View -> Controller -> Model -> DAO -> Query
```

## Come usarla all'esame

1. Leggi la traccia.
2. Identifica: input, nodi, archi, direzione, peso, analisi.
3. Apri `schema_chinook_esame.py` e cerca il caso corretto.
4. Copia il template nel progetto.
5. Adatta nomi, idMap, classi entità e query.
6. Per le query SQL apri `query_bank_chinook.html` oppure `appunti/07_query_chinook.md`.

## Indice rapido

| Sezione | File | Cosa contiene |
|---|---|---|
| Input utente | `appunti/01_input_utente.md` | dropdown, TextField, dropdown dipendenti |
| Nodi | `appunti/02_nodi.md` | Artist, Customer, Album, Track, Playlist, Genre |
| Archi | `appunti/03_archi.md` | clienti comuni, artisti comuni, tracce comuni, temporali |
| Direzione e pesi | `appunti/04_direzione_pesi.md` | Graph/DiGraph, weight, popolarità, ricavi, durate |
| Model/Controller | `appunti/05_model_controller.md` | creaGrafo, addEdges, handleCreaGrafo, fillDDNodes |
| Analisi | `appunti/06_analisi_punto1.md` | top archi, componenti, gradi, influenza, cammini, ricorsione |
| Query | `appunti/07_query_chinook.md` | SQL Chinook pronte |

## File principali

- `schema_chinook_esame.py`: file unico con tutti gli schemi copiabili.
- `query_bank_chinook.html`: la tua query bank HTML navigabile.
- `index.html`: pagina locale per aprire velocemente tutti i file.
- `template/`: template pronti per View, Controller, Model, DAO, Entity.

## Checklist finale

```text
1. INPUT: dropdown / textfield / range / dropdown dipendenti?
2. NODI: Artist / Customer / Album / Track / Playlist / Genre?
3. ARCHI: condividono qualcosa / ordine temporale / differenza entro K?
4. DIREZIONE: Graph o DiGraph?
5. PESO: SQL o Model? count(distinct), sum, abs, valoreA+valoreB?
6. MODEL: clear, getNodes, idMap, add_nodes_from, getEdges, add_edge.
7. CONTROLLER: leggo input, valido, creaGrafo, stampo n,m, fillDDNodes.
8. ANALISI: top archi, componenti, degree, in/out degree, influenza, vicini, cammino, ricorsione.
```
