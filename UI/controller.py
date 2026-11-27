import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO

        if self._view.importo_medio_minimo.value == "":
            self._view.show_alert("Inserisci un importo medio minimo!")
            return
        try:
            threshold = float(self._view.importo_medio_minimo.value)
        except ValueError:
            self._view.show_alert("Inserisci un importo medio minimo valido!")
            return

        if threshold < 0:
            self._view.show_alert("Inserisci un importo medio valido > 0!")

        self._view.lista_visualizzazione.controls.clear()

        self._model.costruisci_grafo(threshold)
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Filiali: {self._model.get_num_nodes()}"))
        self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero di Collegamenti: {self._model.get_num_edges()}"))
        n=1
        for u,v,peso in self._model.get_all_edges():
            riga = ft.Text(f"{n}) [{u} -> {v} -- Importo medio per bonifico: {peso['weight']:.2f}")
            self._view.lista_visualizzazione.controls.append(riga)
            n+=1