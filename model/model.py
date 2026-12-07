import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self.G = nx.Graph()

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G = nx.Graph()
        tratta = DAO.get_tratte(year)
        for t in tratta:
            id_stazione1 = t.id_stazione1
            id_stazione2 = t.id_stazione2
            self.G.add_edge(id_stazione1, id_stazione2)

    def get_nodes(self):
        stazioni = DAO.get_stazioni()
        risultato = []

        for stazione in stazioni:
            if stazione.id in self.G.nodes():
                risultato.append(stazione)

        return risultato

    def get_num_neighbors(self, node):
        return self.G.degree(node.id)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        componenti = list(nx.connected_components(self.G))
        numero_componenti = len(componenti)
        return numero_componenti

    def get_reachable_iterative(self, start):
        # Creo un set delle stazioni già scoperte
        # Inserisco subito la stazione di partenza
        visitati = {start}

        # Creo una lista delle stazioni ancora da esplorare
        da_visitare = [start]

        # Continuo finché ci sono stazioni da esplorare
        while da_visitare:

            # Prendo la prima stazione della lista e la elimino
            stazione = da_visitare.pop()

            # Esamino tutte le stazioni collegate direttamente
            # alla stazione corrente
            for vicino in self.G.neighbors(stazione):

                # Controllo se la stazione vicina è già stata scoperta
                if vicino not in visitati:
                    # Segno la stazione come già scoperta
                    visitati.add(vicino)

                    # Aggiungo la stazione alla lista da esplorare
                    da_visitare.append(vicino)

        # Elimino la stazione di partenza dal risultato
        visitati.remove(start)

        # Restituisco tutte le stazioni raggiungibili
        return visitati

    def get_reachable_bfs_tree(self, start):
        # Creo un albero BFS partendo dalla stazione iniziale
        albero = nx.bfs_tree(self.G, start)

        # Recupero tutte le stazioni presenti nell'albero
        visitati = list(albero.nodes())

        # Elimino la stazione di partenza
        visitati.remove(start)

        # Restituisco le stazioni raggiungibili
        return visitati
    def get_reachable(self, start):
        raggiungibili = self.get_reachable_iterative(start.id)

        risultato = []
        stazioni = self.get_nodes()

        for stazione in stazioni:
            if stazione.id in raggiungibili:
                risultato.append(stazione)

        return risultato