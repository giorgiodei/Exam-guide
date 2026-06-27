# 03 - Archi del grafo

Domanda fondamentale: **quando due nodi sono collegati?**

## Regole

Non orientato:
```python
self._grafo = nx.Graph()
```
```sql
and idA < idB
```

Orientato:
```python
self._grafo = nx.DiGraph()
```
```sql
and idA <> idB
```

## Artisti collegati se hanno clienti comuni
```sql
select a1.ArtistId as idA,
       a2.ArtistId as idB,
       count(distinct i1.CustomerId) as peso
from artist a1, album al1, track t1, invoiceline il1, invoice i1,
     artist a2, album al2, track t2, invoiceline il2, invoice i2
where a1.ArtistId = al1.ArtistId
and al1.AlbumId = t1.AlbumId
and t1.TrackId = il1.TrackId
and il1.InvoiceId = i1.InvoiceId
and a2.ArtistId = al2.ArtistId
and al2.AlbumId = t2.AlbumId
and t2.TrackId = il2.TrackId
and il2.InvoiceId = i2.InvoiceId
and i1.CustomerId = i2.CustomerId
and a1.ArtistId < a2.ArtistId
and i1.BillingCountry = %s
and i2.BillingCountry = %s
group by a1.ArtistId, a2.ArtistId;
```

## Clienti collegati se hanno artisti comuni
```sql
select c1.CustomerId as idA,
       c2.CustomerId as idB,
       count(distinct ar.ArtistId) as peso
from customer c1, invoice i1, invoiceline il1, track t1, album al1, artist ar,
     customer c2, invoice i2, invoiceline il2, track t2, album al2
where c1.CustomerId = i1.CustomerId
and i1.InvoiceId = il1.InvoiceId
and il1.TrackId = t1.TrackId
and t1.AlbumId = al1.AlbumId
and al1.ArtistId = ar.ArtistId
and c2.CustomerId = i2.CustomerId
and i2.InvoiceId = il2.InvoiceId
and il2.TrackId = t2.TrackId
and t2.AlbumId = al2.AlbumId
and al2.ArtistId = ar.ArtistId
and c1.CustomerId < c2.CustomerId
and c1.Country = %s
and c2.Country = %s
group by c1.CustomerId, c2.CustomerId;
```

## Playlist collegate se condividono tracce
```sql
select p1.PlaylistId as idA,
       p2.PlaylistId as idB,
       count(distinct pt1.TrackId) as peso
from playlist p1, playlisttrack pt1,
     playlist p2, playlisttrack pt2
where p1.PlaylistId = pt1.PlaylistId
and p2.PlaylistId = pt2.PlaylistId
and pt1.TrackId = pt2.TrackId
and p1.PlaylistId < p2.PlaylistId
group by p1.PlaylistId, p2.PlaylistId;
```

## Album collegati se condividono generi
```sql
select al1.AlbumId as idA,
       al2.AlbumId as idB,
       count(distinct t1.GenreId) as peso
from album al1, track t1,
     album al2, track t2
where al1.AlbumId = t1.AlbumId
and al2.AlbumId = t2.AlbumId
and t1.GenreId = t2.GenreId
and al1.AlbumId < al2.AlbumId
group by al1.AlbumId, al2.AlbumId;
```

## Arco orientato temporale
```sql
select a1.ArtistId as idA,
       a2.ArtistId as idB,
       count(distinct i1.CustomerId) as peso
from artist a1, album al1, track t1, invoiceline il1, invoice i1,
     artist a2, album al2, track t2, invoiceline il2, invoice i2
where a1.ArtistId = al1.ArtistId
and al1.AlbumId = t1.AlbumId
and t1.TrackId = il1.TrackId
and il1.InvoiceId = i1.InvoiceId
and a2.ArtistId = al2.ArtistId
and al2.AlbumId = t2.AlbumId
and t2.TrackId = il2.TrackId
and il2.InvoiceId = i2.InvoiceId
and i1.CustomerId = i2.CustomerId
and i1.InvoiceDate < i2.InvoiceDate
and a1.ArtistId <> a2.ArtistId
and i1.BillingCountry = %s
and i2.BillingCountry = %s
group by a1.ArtistId, a2.ArtistId;
```

## Archi in Python per differenza entro K
```python
def addEdgesByDifference(self, soglia_ms):
    for i in range(len(self._tracks)):
        for j in range(i + 1, len(self._tracks)):
            trackA = self._tracks[i]
            trackB = self._tracks[j]
            diff = abs(trackA.Milliseconds - trackB.Milliseconds)
            if diff <= soglia_ms:
                self._grafo.add_edge(trackA, trackB, weight=diff)
```
