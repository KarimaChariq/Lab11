import networkx as nx
from database.dao import DAO
from collections import deque


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self._stazioni_map = {}

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        self.G.clear()
        self._stazioni_map = DAO.get_stazioni() or {}
        tratte = DAO.get_tratte_fino_anno(year) or []

        for id_s1, id_s2 in tratte:
            s1 = self._stazioni_map.get(id_s1)
            s2 = self._stazioni_map.get(id_s2)
            if s1 is not None and s2 is not None:
                self.G.add_node(s1)
                self.G.add_node(s2)
                self.G.add_edge(s1, s2)

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        return list(self.G.nodes())

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        if node not in self.G:
            return 0
        return self.G.degree[node]

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        return nx.number_connected_components(self.G)

    def get_reachable_bfs_tree(self, start):
        """Tecnica 1: albero BFS di NetworkX a partire da start."""
        if start not in self.G:
            return []
        tree = nx.bfs_tree(self.G, source=start)
        return [n for n in tree.nodes() if n != start]

    def get_reachable_iterative(self, start):
        """Tecnica 2: visita iterativa con deque, visitati e da_visitare."""
        if start not in self.G:
            return []

        da_visitare = deque([start])
        visitati = {start}
        raggiungibili = []

        while da_visitare:
            curr = da_visitare.popleft()
            for vicino in self.G.neighbors(curr):
                if vicino not in visitati:
                    visitati.add(vicino)
                    da_visitare.append(vicino)
                    raggiungibili.append(vicino)

        return raggiungibili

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

        raggiungibili_bfs = self.get_reachable_bfs_tree(start)
        raggiungibili_iter = self.get_reachable_iterative(start)

        # Verifica di coerenza tra le due tecniche
        assert set(raggiungibili_bfs) == set(raggiungibili_iter)
        return raggiungibili_bfs


