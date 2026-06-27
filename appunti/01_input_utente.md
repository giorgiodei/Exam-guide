## Catene Chinook da sapere

```text
Artist -> Album -> Track
Track -> Genre
Customer -> Invoice -> InvoiceLine -> Track
Customer -> Invoice -> InvoiceLine -> Track -> Album -> Artist
Playlist -> PlaylistTrack -> Track
Employee -> Customer
```

# 01 - Input utente

## Dropdown singolo

View:
```python
self._ddGenre = ft.Dropdown(label="Genere", width=300)
```

Controller:
```python
def fillDDGenres(self):
    genres = self._model.getAllGenres()
    self._view._ddGenre.options.clear()
    for g in genres:
        self._view._ddGenre.options.append(ft.dropdown.Option(text=g.Name, data=g))
    self._view.update_page()
```

Model:
```python
def getAllGenres(self):
    return DAO.getAllGenres()
```

DAO:
```python
@staticmethod
def getAllGenres():
    conn = DBConnect.get_connection()
    result = []
    cursor = conn.cursor(dictionary=True)
    query = """
        select *
        from genre g
        order by g.Name
    """
    cursor.execute(query)
    for row in cursor:
        result.append(Genre(**row))
    cursor.close(); conn.close()
    return result
```

Query dropdown utili:
```sql
select * from genre order by Name;
select * from artist order by Name;
select * from album order by Title;
select * from playlist order by Name;
select distinct Country from customer order by Country;
select distinct BillingCountry from invoice order by BillingCountry;
select distinct year(InvoiceDate) as anno from invoice order by anno;
```

## TextField

```python
def leggiInteroPositivo(self, txt):
    try:
        valore = int(txt.value)
    except ValueError:
        self._view.create_alert("Inserisci un numero intero valido")
        return None
    if valore <= 0:
        self._view.create_alert("Il valore deve essere positivo")
        return None
    return valore


def leggiDurataMinutiInMs(self, txt):
    minuti = self.leggiInteroPositivo(txt)
    if minuti is None:
        return None
    return minuti * 60000
```

## Due dropdown indipendenti

```python
def fillDDYears(self):
    years = self._model.getAllYears()
    self._view._ddYear1.options.clear()
    self._view._ddYear2.options.clear()
    for y in years:
        self._view._ddYear1.options.append(ft.dropdown.Option(text=str(y)))
        self._view._ddYear2.options.append(ft.dropdown.Option(text=str(y)))
    self._view.update_page()
```

Validazione:
```python
anno1 = self._view._ddYear1.value
anno2 = self._view._ddYear2.value
if anno1 is None or anno2 is None:
    self._view.create_alert("Seleziona entrambi gli anni")
    return
anno1 = int(anno1); anno2 = int(anno2)
if anno1 > anno2:
    self._view.create_alert("Anno iniziale maggiore dell'anno finale")
    return
```

## Due dropdown dipendenti

Helper:
```python
def getSelectedOptionData(self, dd):
    for opt in dd.options:
        if opt.text == dd.value:
            return opt.data
    return None
```

Genere -> Artisti:
```python
def handleGenreSelected(self, e):
    genere = self.getSelectedOptionData(self._view._ddGenre)
    if genere is None:
        return
    self._view._ddArtist.options.clear()
    self._view._ddArtist.value = None
    artists = self._model.getArtistsByGenre(genere.GenreId)
    for a in artists:
        self._view._ddArtist.options.append(ft.dropdown.Option(text=a.Name, data=a))
    self._view.update_page()
```

DAO:
```python
@staticmethod
def getArtistsByGenre(genreId):
    conn = DBConnect.get_connection(); result = []
    cursor = conn.cursor(dictionary=True)
    query = """
        select distinct ar.*
        from artist ar, album al, track t
        where ar.ArtistId = al.ArtistId
        and al.AlbumId = t.AlbumId
        and t.GenreId = %s
        order by ar.Name
    """
    cursor.execute(query, (genreId,))
    for row in cursor:
        result.append(Artist(**row))
    cursor.close(); conn.close()
    return result
```
