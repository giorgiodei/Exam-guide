## Catene Chinook da sapere

```text
Artist -> Album -> Track
Track -> Genre
Customer -> Invoice -> InvoiceLine -> Track
Customer -> Invoice -> InvoiceLine -> Track -> Album -> Artist
Playlist -> PlaylistTrack -> Track
Employee -> Customer
```

# 07 - Query Chinook pronte

## Dropdown
```sql
select * from genre order by Name;
select * from artist order by Name;
select * from album order by Title;
select * from playlist order by Name;
select distinct Country from customer order by Country;
select distinct BillingCountry from invoice order by BillingCountry;
select distinct year(InvoiceDate) as anno from invoice order by anno;
```

## Pattern DAO
```python
@staticmethod
def nomeMetodo(parametro):
    conn = DBConnect.get_connection()
    result = []
    cursor = conn.cursor(dictionary=True)
    query = """
        select ...
        from ...
        where campo = %s
    """
    cursor.execute(query, (parametro,))
    for row in cursor:
        result.append(row)
    cursor.close(); conn.close()
    return result
```

## Errori SQL da evitare
```text
1. count(*) invece di count(distinct ...)
2. WHERE con aggregati: serve HAVING
3. dimenticare GROUP BY idA, idB negli archi
4. dimenticare InvoiceLine negli acquisti
5. confondere Customer.Country e Invoice.BillingCountry
6. non usare idA < idB nei Graph
7. usare idA < idB nei DiGraph
```
