import networkx as nx
from database.dao import DAO
from operator import attrgetter
from collections import deque


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._stazioni = None
        self._tratte_year= None

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.G.clear()
        if self._stazioni is None:
            self._stazioni = DAO.read_all_stazioni()
        self._tratte_year = DAO.read_tratte_by_year(year)

        id_map = {}
        for s in self._stazioni:
            id_map[s.id] = s

        for t in self._tratte_year:
            u = id_map[t.id_stazione1]
            v = id_map[t.id_stazione2]
            self.G.add_edge(u, v)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return sorted(self.G.nodes(), key=attrgetter('id'))

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree[node]

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        c = self.get_reachable_recursive(start)

        return a

    def get_reachable_bfs_tree(self, start):
        tree = nx.bfs_tree(self.G, start)
        nodes = list(tree.nodes())
        nodes.remove(start)
        return nodes

    def get_reachable_iterative(self, start):
        visitati = []
        da_visitare = deque([start])

        while da_visitare:
            nodo = da_visitare.popleft()  # BFS (con .pop() sarebbe DFS)
            if nodo not in visitati:
                visitati.append(nodo)
                for vicino in self.G.neighbors(nodo):
                    if vicino not in visitati:
                        da_visitare.append(vicino)

        visitati.remove(start)
        return visitati

    def get_reachable_recursive(self, start, visitati=None):
        if visitati is None:
            visitati = []
            self.get_reachable_recursive(start, visitati)
            visitati.remove(start)
            return visitati

        visitati.append(start)
        for vicino in self.G.neighbors(start):
            if vicino not in visitati:
                self.get_reachable_recursive(vicino, visitati)
        return visitati
