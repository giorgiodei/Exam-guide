# 04 - Direzione e pesi

## Direzione

Usa `nx.Graph()` se la relazione è simmetrica. Usa `nx.DiGraph()` se c'è un verso.

Direzioni possibili:
```text
dataA < dataB
popA > popB
durataA > durataB
spesaA > spesaB
```

## Direzione diversa dal peso

```python
def addEdgesDirezioneDiversaDaPeso(self, popolarita, clientiComuni):
    for row in clientiComuni:
        idA = row["idA"]
        idB = row["idB"]
        peso = row["peso"]

        artistaA = self._idMapArtists[idA]
        artistaB = self._idMapArtists[idB]

        popA = popolarita.get(idA, 0)
        popB = popolarita.get(idB, 0)

        if popA > popB:
            self._grafo.add_edge(artistaA, artistaB, weight=peso)
        elif popB > popA:
            self._grafo.add_edge(artistaB, artistaA, weight=peso)
```

## Pesi

| Tipo peso | Dove | Formula |
|---|---|---|
| elementi comuni | SQL | `count(distinct ...)` |
| quantità | SQL/DAO dizionario | `sum(il.Quantity)` |
| ricavo | SQL/DAO dizionario | `sum(il.UnitPrice * il.Quantity)` |
| durata | SQL/DAO dizionario | `sum(t.Milliseconds)` |
| differenza | Model | `abs(valoreA-valoreB)` |
| somma valori nodo | Model | `valoreA + valoreB` |

## Popolarità artisti
```sql
select ar.ArtistId,
       sum(il.Quantity) as popolarita
from artist ar, album al, track t, invoiceline il
where ar.ArtistId = al.ArtistId
and al.AlbumId = t.AlbumId
and t.TrackId = il.TrackId
and t.GenreId = %s
group by ar.ArtistId;
```

Model:
```python
popA = popolarita.get(idA, 0)
popB = popolarita.get(idB, 0)
peso = popA + popB
```
