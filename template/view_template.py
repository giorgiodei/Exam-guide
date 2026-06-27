import flet as ft

class View(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        self._page = page
        self._page.title = "TdP Chinook Exam"
        self._controller = None

    def load_interface(self):
        self._ddGenre = ft.Dropdown(label="Genere", width=300)
        self._ddCountry = ft.Dropdown(label="Paese", width=300)
        self._txtK = ft.TextField(label="Valore K", width=200)
        self._btnCreaGrafo = ft.ElevatedButton(text="Crea grafo", on_click=self._controller.handleCreaGrafo)
        self._ddNode = ft.Dropdown(label="Nodo del grafo", width=300)
        self._btnAnalizza = ft.ElevatedButton(text="Analizza", on_click=self._controller.handleAnalizza)
        self.txt_result = ft.Column(scroll=ft.ScrollMode.AUTO)
        self._page.add(ft.Row([self._ddGenre, self._ddCountry, self._txtK]), self._btnCreaGrafo, ft.Row([self._ddNode, self._btnAnalizza]), self.txt_result)

    def set_controller(self, controller):
        self._controller = controller

    def update_page(self):
        self._page.update()

    def create_alert(self, message):
        self._page.snack_bar = ft.SnackBar(ft.Text(message))
        self._page.snack_bar.open = True
        self._page.update()
