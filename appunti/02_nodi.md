## Catene Chinook da sapere

```text
Artist -> Album -> Track
Track -> Genre
Customer -> Invoice -> InvoiceLine -> Track
Customer -> Invoice -> InvoiceLine -> Track -> Album -> Artist
Playlist -> PlaylistTrack -> Track
Employee -> Customer
```

# 02 - Nodi del grafo

Regola Model:
```python
self._grafo.clear()
self._nodes = DAO.getNodes(parametro)
self._idMap = {n.Id: n for n in self._nodes}
self._grafo.add_nodes_from(self._nodes)
```

ID corretti:
```text
Artist -> ArtistId
Customer -> CustomerId
Album -> AlbumId
Track -> TrackId
Playlist -> PlaylistId
Genre -> GenreId
```

## Artisti di un genere
```sql
select distinct ar.*
from artist ar, album al, track t
where ar.ArtistId = al.ArtistId
and al.AlbumId = t.AlbumId
and t.GenreId = %s
order by ar.Name;
```

## Artisti acquistati in un paese
```sql
select distinct ar.*
from artist ar, album al, track t, invoiceline il, invoice i
where ar.ArtistId = al.ArtistId
and al.AlbumId = t.AlbumId
and t.TrackId = il.TrackId
and il.InvoiceId = i.InvoiceId
and i.BillingCountry = %s
order by ar.Name;
```

## Clienti di un paese
```sql
select distinct c.*
from customer c
where c.Country = %s
order by c.LastName, c.FirstName;
```

## Clienti che hanno acquistato un genere
```sql
select distinct c.*
from customer c, invoice i, invoiceline il, track t
where c.CustomerId = i.CustomerId
and i.InvoiceId = il.InvoiceId
and il.TrackId = t.TrackId
and t.GenreId = %s
order by c.LastName, c.FirstName;
```

## Album di un genere
```sql
select distinct al.*
from album al, track t
where al.AlbumId = t.AlbumId
and t.GenreId = %s
order by al.Title;
```

## Tracce con durata minima
Controller: `durata_ms = durata_minuti * 60000`
```sql
select distinct t.*
from track t
where t.Milliseconds >= %s
order by t.Milliseconds desc;
```

## Tracce di una playlist
```sql
select distinct t.*
from track t, playlisttrack pt
where t.TrackId = pt.TrackId
and pt.PlaylistId = %s
order by t.Name;
```

## Playlist che contengono un genere
```sql
select distinct p.*
from playlist p, playlisttrack pt, track t
where p.PlaylistId = pt.PlaylistId
and pt.TrackId = t.TrackId
and t.GenreId = %s
order by p.Name;
```

## Generi acquistati in un paese
```sql
select distinct g.*
from genre g, track t, invoiceline il, invoice i
where g.GenreId = t.GenreId
and t.TrackId = il.TrackId
and il.InvoiceId = i.InvoiceId
and i.BillingCountry = %s
order by g.Name;
```
