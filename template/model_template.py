import networkx as nx
from database.DAO import DAO

class Model:
    def __init__(self):
        self._grafo = nx.Graph()
        self._artists = []
        self._idMapArtists = {}

    def getAllCountries(self):
        return DAO.getAllCountries()

    def creaGrafo(self, country):
        self._grafo.clear()
        self._artists = DAO.getNodes(country)
        self._idMapArtists = {a.ArtistId: a for a in self._artists}
        self._grafo.add_nodes_from(self._artists)
        edges = DAO.getEdges(country)
        for row in edges:
            idA, idB, peso = row["idA"], row["idB"], row["peso"]
            self._grafo.add_edge(self._idMapArtists[idA], self._idMapArtists[idB], weight=peso)

    def getGraphDetails(self):
        return len(self._grafo.nodes), len(self._grafo.edges)

    def getNodesInGraph(self):
        return list(self._grafo.nodes)
