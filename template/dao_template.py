from database.DB_connect import DBConnect
from model.artist import Artist

class DAO:
    @staticmethod
    def getAllCountries():
        conn = DBConnect.get_connection(); result = []
        cursor = conn.cursor(dictionary=True)
        query = """
            select distinct i.BillingCountry
            from invoice i
            order by i.BillingCountry
        """
        cursor.execute(query)
        for row in cursor:
            result.append(row["BillingCountry"])
        cursor.close(); conn.close()
        return result

    @staticmethod
    def getNodes(country):
        conn = DBConnect.get_connection(); result = []
        cursor = conn.cursor(dictionary=True)
        query = """
            select distinct ar.*
            from artist ar, album al, track t, invoiceline il, invoice i
            where ar.ArtistId = al.ArtistId
            and al.AlbumId = t.AlbumId
            and t.TrackId = il.TrackId
            and il.InvoiceId = i.InvoiceId
            and i.BillingCountry = %s
            order by ar.Name
        """
        cursor.execute(query, (country,))
        for row in cursor:
            result.append(Artist(**row))
        cursor.close(); conn.close()
        return result

    @staticmethod
    def getEdges(country):
        conn = DBConnect.get_connection(); result = []
        cursor = conn.cursor(dictionary=True)
        query = """
            select a1.ArtistId as idA, a2.ArtistId as idB, count(distinct i1.CustomerId) as peso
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
            group by a1.ArtistId, a2.ArtistId
        """
        cursor.execute(query, (country, country))
        for row in cursor:
            result.append(row)
        cursor.close(); conn.close()
        return result
