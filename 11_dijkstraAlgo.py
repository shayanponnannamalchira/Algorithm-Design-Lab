import heapq
from collections import defaultdict

class Graph:
    def __init__(self):
        self.graph = defaultdict(list)
        self.nodes = set()
    
    def add_edge(self, u, v, weight):
        self.graph[u].append((v, weight))
        self.nodes.add(u)
        self.nodes.add(v)
    
    def dijkstra(self, start):
        distances = {node: float('inf') for node in self.nodes}
        distances[start] = 0
        predecessors = {node: None for node in self.nodes}
        
        priority_queue = [(0, start)]
        visited = set()
        
        while priority_queue:
            current_distance, current_node = heapq.heappop(priority_queue)
            
            if current_node in visited:
                continue
            
            visited.add(current_node)
            
            if current_distance > distances[current_node]:
                continue
            
            for neighbor, weight in self.graph[current_node]:
                distance = current_distance + weight
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    predecessors[neighbor] = current_node
                    heapq.heappush(priority_queue, (distance, neighbor))
        
        return distances, predecessors
    
    def get_path(self, start, end, predecessors):
        path = []
        current = end
        
        if predecessors[current] is None and current != start:
            return None
        
        while current is not None:
            path.append(current)
            current = predecessors[current]
        
        return path[::-1]


# Test the algorithm
if __name__ == "__main__":
    g = Graph()
    
    # Add edges (u, v, weight)
    edges = [
        ('A', 'B', 4),
        ('A', 'C', 2),
        ('B', 'C', 1),
        ('B', 'D', 5),
        ('C', 'D', 8),
        ('C', 'E', 10),
        ('D', 'E', 2)
    ]
    
    for u, v, w in edges:
        g.add_edge(u, v, w)
    
    start_vertex = 'A'
    distances, predecessors = g.dijkstra(start_vertex)
    
    print(f"Shortest distances from {start_vertex}:")
    for node in sorted(distances.keys()):
        print(f"  {start_vertex} -> {node}: {distances[node]}")
    
    print(f"\nShortest paths from {start_vertex}:")
    for end_vertex in sorted(distances.keys()):
        if end_vertex != start_vertex:
            path = g.get_path(start_vertex, end_vertex, predecessors)
            print(f"  {start_vertex} -> {end_vertex}: {' -> '.join(path)}")