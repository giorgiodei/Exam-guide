# 05 - Model e Controller completi

## Model con peso già nella query
```python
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
            artistaA = self._idMapArtists[idA]
            artistaB = self._idMapArtists[idB]
            self._grafo.add_edge(artistaA, artistaB, weight=peso)

    def getGraphDetails(self):
        return len(self._grafo.nodes), len(self._grafo.edges)

    def getNodesInGraph(self):
        return list(self._grafo.nodes)
```

## Model con archi in Python
```python
def creaGrafo(self, genreId, soglia_ms):
    self._grafo.clear()
    self._tracks = DAO.getNodes(genreId)
    self._idMapTracks = {t.TrackId: t for t in self._tracks}
    self._grafo.add_nodes_from(self._tracks)
    self.addEdgesByDurata(soglia_ms)


def addEdgesByDurata(self, soglia_ms):
    for i in range(len(self._tracks)):
        for j in range(i + 1, len(self._tracks)):
            trackA = self._tracks[i]
            trackB = self._tracks[j]
            peso = abs(trackA.Milliseconds - trackB.Milliseconds)
            if peso <= soglia_ms:
                self._grafo.add_edge(trackA, trackB, weight=peso)
```

## Controller handleCreaGrafo
```python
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
```

## fillDDNodes dopo creaGrafo
```python
def fillDDNodes(self):
    self._view._ddNode.options.clear()
    self._view._ddNode.value = None
    nodes = self._model.getNodesInGraph()
    for n in nodes:
        self._view._ddNode.options.append(ft.dropdown.Option(text=str(n), data=n))
    self._view.update_page()
```
