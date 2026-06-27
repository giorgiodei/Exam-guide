# 06 - Analisi punto 1

## Numero nodi e archi
```python
def getGraphDetails(self):
    return len(self._grafo.nodes), len(self._grafo.edges)
```

## Top K archi
```python
def getTopKArchi(self, k=5, massimo=True):
    archi = []
    for u, v, data in self._grafo.edges(data=True):
        peso = data.get("weight", 0)
        archi.append((u, v, peso))
    archi.sort(key=lambda x: x[2], reverse=massimo)
    return archi[:k]
```

## Componenti connesse
```python
def getNumeroComponenti(self):
    return len(list(nx.connected_components(self._grafo)))


def getDimensioneComponenteMaggiore(self):
    componenti = list(nx.connected_components(self._grafo))
    if len(componenti) == 0:
        return 0
    return len(max(componenti, key=len))
```

## Vicini
```python
def getViciniNodo(self, nodo):
    result = []
    for vicino in self._grafo.neighbors(nodo):
        peso = self._grafo[nodo][vicino].get("weight", 0)
        result.append((vicino, peso))
    result.sort(key=lambda x: x[1], reverse=True)
    return result
```

## Gradi
```python
def getNodiGradoMassimo(self):
    if len(self._grafo.nodes) == 0:
        return 0, []
    gradi = dict(self._grafo.degree())
    maxGrado = max(gradi.values())
    result = [n for n in self._grafo.nodes if self._grafo.degree(n) == maxGrado]
    return maxGrado, result
```

## In-degree / out-degree
```python
def getNodoMaxOutDegree(self):
    maxNodo = None; maxGrado = -1
    for nodo in self._grafo.nodes:
        grado = self._grafo.out_degree(nodo)
        if grado > maxGrado:
            maxGrado = grado; maxNodo = nodo
    return maxNodo, maxGrado
```

## Influenza
```python
def getInfluenzaNodi(self):
    result = []
    for nodo in self._grafo.nodes:
        pesoUscente = sum(data.get("weight", 0) for _, _, data in self._grafo.out_edges(nodo, data=True))
        pesoEntrante = sum(data.get("weight", 0) for _, _, data in self._grafo.in_edges(nodo, data=True))
        result.append((nodo, pesoUscente, pesoEntrante, pesoUscente - pesoEntrante))
    result.sort(key=lambda x: x[3], reverse=True)
    return result
```

## Cammino minimo
```python
def getCamminoMinimo(self, nodo1, nodo2):
    if not nx.has_path(self._grafo, nodo1, nodo2):
        return None
    return nx.shortest_path(self._grafo, source=nodo1, target=nodo2, weight="weight")
```

## Ricorsione percorso migliore
```python
def cercaPercorsoMigliore(self, source):
    self._bestPath = []
    self._bestScore = 0
    self._ricorsione([source])
    return self._bestPath, self._bestScore


def _ricorsione(self, parziale):
    ultimo = parziale[-1]
    score = self.calcolaScore(parziale)
    if score > self._bestScore:
        self._bestScore = score
        self._bestPath = copy.deepcopy(parziale)
    for vicino in self._grafo.neighbors(ultimo):
        if vicino not in parziale:
            parziale.append(vicino)
            self._ricorsione(parziale)
            parziale.pop()
```
