from networkx.algorithms import threshold

from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()

        dao = DAO()
        listaFiliali = dao.get_filiali()
        mappaId = {}
        for i in listaFiliali:
            mappaId[i.id] = i

        self.G.add_nodes_from(listaFiliali)


        listaBonifici = dao.get_bonifici()
        for b in listaBonifici:
            importo = 0
            conto = 0
            ris = 0
            ori = b.id_filiale_origine
            dest = b.id_filiale_destinazione
            for i in listaBonifici:
                ori2 = i.id_filiale_origine
                dest2 = i.id_filiale_destinazione
                if (ori==ori2 and dest==dest2) or(ori2 == dest and dest2 == ori):
                    importo += i.importo
                    conto +=1

            ris = importo/conto
            if ris >= threshold:
                if ori in mappaId and dest in mappaId:
                    self.G.add_edge(mappaId[ori], mappaId[dest], weight = ris)
            else:
                pass

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.G.number_of_edges()


    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        return list(self.G.edges(data=True))
