from typing import Dict, List, Set
import matplotlib.pyplot as plt
from collections import defaultdict


class CommunityGraph:
    
    def __init__(self, adjacency_list: Dict[str, List[str]]):

        self.graph = adjacency_list
        self.nodes = set(adjacency_list.keys())
        self._ensure_symmetric()
    
    def _ensure_symmetric(self):

        for node in list(self.graph.keys()):
            for neighbor in self.graph[node]:
                if neighbor not in self.graph:
                    self.graph[neighbor] = []
                if node not in self.graph[neighbor]:
                    self.graph[neighbor].append(node)
        
        self.nodes = set(self.graph.keys())
    
    def calculate_clustering_coefficient(self, node: str) -> float:

        if node not in self.graph:
            return 0.0
        
        neighbors = self.graph[node]
        k = len(neighbors)
        
        #Se tem 0 ou 1 vizinho, coeficiente é 0
        if k < 2:
            return 0.0
        
        #Conta conexões entre vizinhos
        connections_between_neighbors = 0
        
        for i, neighbor1 in enumerate(neighbors):
            for neighbor2 in neighbors[i+1:]:
                #Verifica se neighbor1 está conectado a neighbor2
                if neighbor2 in self.graph.get(neighbor1, []):
                    connections_between_neighbors += 1
        
        #Número máximo de conexões possíveis = k * (k-1) / 2
        max_possible_connections = (k * (k - 1)) / 2
        
        if max_possible_connections == 0:
            return 0.0
        
        coefficient = connections_between_neighbors / max_possible_connections
        
        return coefficient