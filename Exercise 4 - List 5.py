import heapq
from typing import Dict, List, Set, Tuple, Optional

class UrbanGraph:
    
    def __init__(self, graph: Dict[str, Dict[str, int]]):
        self.graph = graph
        self.nodes = set(graph.keys())
    
    def dijkstra_standard(self, start: str, end: str) -> Tuple[List[str], int]:
        #Inicialização
        distances = {node: float('inf') for node in self.nodes}
        distances[start] = 0
        previous = {node: None for node in self.nodes}
        
        #Fila de prioridade: (distância, nó)
        priority_queue = [(0, start)]
        visited = set()
        
        while priority_queue:
            current_distance, current_node = heapq.heappop(priority_queue)
            
            #Se já visitou, ignora
            if current_node in visited:
                continue
            
            visited.add(current_node)
            
            #Se chegou ao destino, pode parar
            if current_node == end:
                break
            
            #Explora os vizinhos
            if current_node in self.graph:
                for neighbor, weight in self.graph[current_node].items():
                    if neighbor not in visited:
                        distance = current_distance + weight
                        
                        #Se encontrou um caminho melhor
                        if distance < distances[neighbor]:
                            distances[neighbor] = distance
                            previous[neighbor] = current_node
                            heapq.heappush(priority_queue, (distance, neighbor))
        
        #Reconstrói o caminho
        path = self._reconstruct_path(previous, start, end)
        
        return path, distances[end]
    
    def dijkstra_restricted(self, start: str, end: str, 
                           forbidden_nodes: Set[str]) -> Tuple[List[str], int, List[str]]:
        
        #Valida que início e fim não estão proibidos
        if start in forbidden_nodes:
            return [], float('inf'), []
        if end in forbidden_nodes:
            return [], float('inf'), []
        
        #Inicialização
        distances = {node: float('inf') for node in self.nodes}
        distances[start] = 0
        previous = {node: None for node in self.nodes}
        
        #Fila de prioridade: (distância, nó)
        priority_queue = [(0, start)]
        visited = set()
        avoided_nodes = []
        
        while priority_queue:
            current_distance, current_node = heapq.heappop(priority_queue)
            
            #Se já visitou, ignora
            if current_node in visited:
                continue
            
            visited.add(current_node)
            
            #Se chegou ao destino, pode parar
            if current_node == end:
                break
            
            #Explora os vizinhos
            if current_node in self.graph:
                for neighbor, weight in self.graph[current_node].items():
                    #Modificação: Verifica se o vizinho está proibido
                    if neighbor in forbidden_nodes:
                        if neighbor not in avoided_nodes:
                            avoided_nodes.append(neighbor)
                        continue
                    
                    if neighbor not in visited:
                        distance = current_distance + weight
                        
                        #Se encontrou um caminho melhor
                        if distance < distances[neighbor]:
                            distances[neighbor] = distance
                            previous[neighbor] = current_node
                            heapq.heappush(priority_queue, (distance, neighbor))
        
        #Reconstrói o caminho
        path = self._reconstruct_path(previous, start, end)
        
        return path, distances[end], avoided_nodes