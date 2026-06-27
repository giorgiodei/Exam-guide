import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def getSelectedOptionData(self, dd):
        for opt in dd.options:
            if opt.text == dd.value:
                return opt.data
        return None

    def fillDDCountries(self):
        countries = self._model.getAllCountries()
        self._view._ddCountry.options.clear()
        for c in countries:
            self._view._ddCountry.options.append(ft.dropdown.Option(text=c))
        self._view.update_page()

    def handleCreaGrafo(self, e):
        country = self._view._ddCountry.value
        if country is None:
            self._view.create_alert("Seleziona un paese")
            return
        self._model.creaGrafo(country)
        n, m = self._model.getGraphDetails()
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {n} nodi e {m} archi"))
        self.fillDDNodes()
        self._view.update_page()

    def fillDDNodes(self):
        self._view._ddNode.options.clear()
        self._view._ddNode.value = None
        for n in self._model.getNodesInGraph():
            self._view._ddNode.options.append(ft.dropdown.Option(text=str(n), data=n))
        self._view.update_page()

    def handleAnalizza(self, e):
        pass
