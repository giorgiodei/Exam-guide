# =============================================================================
# SCHEMA CHINOOK ESAME TdP - FILE UNICO
# =============================================================================
#
# Cerca con Ctrl+F:
# CASO 1 - INPUT
# CASO 2 - NODI
# CASO 3 - ARCHI
# CASO 4 - DIREZIONE
# CASO 5 - PESO
# CASO 6 - MODEL
# CASO 7 - CONTROLLER
# CASO 8 - ANALISI
#
# Metodo: View -> Controller -> Model -> DAO -> Query
#
# Catene Chinook:
# Artist -> Album -> Track
# Track -> Genre
# Customer -> Invoice -> InvoiceLine -> Track
# Customer -> Invoice -> InvoiceLine -> Track -> Album -> Artist
# Playlist -> PlaylistTrack -> Track
# Employee -> Customer
# =============================================================================


# =============================================================================
# CASO 1 - INPUT
# =============================================================================

# Dropdown singolo Controller:
def esempio_fillDDGenres(self):
    genres = self._model.getAllGenres()
    self._view._ddGenre.options.clear()
    for g in genres:
        self._view._ddGenre.options.append(ft.dropdown.Option(text=g.Name, data=g))
    self._view.update_page()


# Helper fondamentale per data=oggetto nei dropdown:
def esempio_getSelectedOptionData(self, dd):
    for opt in dd.options:
        if opt.text == dd.value:
            return opt.data
    return None


# TextField intero positivo:
def esempio_leggiInteroPositivo(self, txt):
    try:
        valore = int(txt.value)
    except ValueError:
        self._view.create_alert("Inserisci un numero intero valido")
        return None
    if valore <= 0:
        self._view.create_alert("Il valore deve essere positivo")
        return None
    return valore


# Durata minuti -> millisecondi:
def esempio_leggiDurataMinutiInMs(self, txt):
    minuti = self.leggiInteroPositivo(txt)
    if minuti is None:
        return None
    return minuti * 60000


# =============================================================================
# CASO 2 - NODI
# =============================================================================

# Model nodi generico:
def esempio_creaGrafo_solo_nodi(self, parametro):
    self._grafo.clear()
    self._nodes = DAO.getNodes(parametro)
    self._idMap = {n.Id: n for n in self._nodes}  # cambia Id con ArtistId, CustomerId, ecc.
    self._grafo.add_nodes_from(self._nodes)


# ID corretti:
# Artist -> ArtistId
# Customer -> CustomerId
# Album -> AlbumId
# Track -> TrackId
# Playlist -> PlaylistId
# Genre -> GenreId


# =============================================================================
# CASO 3 - ARCHI
# =============================================================================

# Model archi con peso già in SQL:
def esempio_add_edges_da_query(self, parametro):
    edges = DAO.getEdges(parametro)
    for row in edges:
        idA = row["idA"]
        idB = row["idB"]
        peso = row["peso"]
        nodoA = self._idMap[idA]
        nodoB = self._idMap[idB]
        self._grafo.add_edge(nodoA, nodoB, weight=peso)


# Graph: usa idA < idB nella query.
# DiGraph: usa idA <> idB e una regola di direzione.


# =============================================================================
# CASO 4 - DIREZIONE
# =============================================================================

# Non orientato:
# self._grafo = nx.Graph()
# and idA < idB

# Orientato temporale:
# self._grafo = nx.DiGraph()
# and i1.InvoiceDate < i2.InvoiceDate
# and idA <> idB

# Orientato per valore nel Model:
def esempio_add_edges_by_valore(self, valori):
    for i in range(len(self._nodes)):
        for j in range(len(self._nodes)):
            if i != j:
                nodoA = self._nodes[i]
                nodoB = self._nodes[j]
                valoreA = valori.get(nodoA.Id, 0)
                valoreB = valori.get(nodoB.Id, 0)
                if valoreA > valoreB:
                    self._grafo.add_edge(nodoA, nodoB, weight=valoreA + valoreB)


# =============================================================================
# CASO 5 - PESO
# =============================================================================

# Peso in SQL:
# count(distinct ...) as peso
# sum(il.Quantity) as peso
# sum(il.UnitPrice * il.Quantity) as peso
# sum(t.Milliseconds) as peso

# Peso nel Model:
# peso = abs(valoreA - valoreB)
# peso = valoreA + valoreB


# =============================================================================
# CASO 6 - MODEL COMPLETO
# =============================================================================

MODEL_GRAPH_PESO_SQL = r'''
class Model:
    def __init__(self):
        self._grafo = nx.Graph()
        self._artists = []
        self._idMapArtists = {}

    def creaGrafo(self, parametro):
        self._grafo.clear()
        self._artists = DAO.getNodes(parametro)
        self._idMapArtists = {a.ArtistId: a for a in self._artists}
        self._grafo.add_nodes_from(self._artists)

        edges = DAO.getEdges(parametro)
        for row in edges:
            idA = row["idA"]
            idB = row["idB"]
            peso = row["peso"]
            self._grafo.add_edge(self._idMapArtists[idA], self._idMapArtists[idB], weight=peso)

    def getGraphDetails(self):
        return len(self._grafo.nodes), len(self._grafo.edges)

    def getNodesInGraph(self):
        return list(self._grafo.nodes)
'''


# =============================================================================
# CASO 7 - CONTROLLER
# =============================================================================

CONTROLLER_HANDLE_CREAGRAFO = r'''
def handleCreaGrafo(self, e):
    country = self._view._ddCountry.value

    if country is None:
        self._view.create_alert("Seleziona un paese")
        return

    self._model.creaGrafo(country)
    n, m = self._model.getGraphDetails()

    self._view.txt_result.controls.clear()
    self._view.txt_result.controls.append(ft.Text(f"Grafo creato correttamente: {n} nodi e {m} archi"))

    self.fillDDNodes()
    self._view.update_page()
'''


# =============================================================================
# CASO 8 - ANALISI
# =============================================================================

def esempio_getTopKArchi(self, k=5, massimo=True):
    archi = []
    for u, v, data in self._grafo.edges(data=True):
        peso = data.get("weight", 0)
        archi.append((u, v, peso))
    archi.sort(key=lambda x: x[2], reverse=massimo)
    return archi[:k]


def esempio_getViciniNodo(self, nodo):
    result = []
    for vicino in self._grafo.neighbors(nodo):
        peso = self._grafo[nodo][vicino].get("weight", 0)
        result.append((vicino, peso))
    result.sort(key=lambda x: x[1], reverse=True)
    return result


# =============================================================================
# QUERY SQL IMPORTANTI - COPIA RAPIDA
# =============================================================================

QUERY_ARTISTI_CLIENTI_COMUNI = r'''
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
group by a1.ArtistId, a2.ArtistId
'''
