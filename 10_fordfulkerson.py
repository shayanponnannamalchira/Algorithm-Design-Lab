"""
Implement Ford-Fulkerson algorithm to find the optimal flow in the graph.

The Ford-Fulkerson method computes the maximum flow in a flow network.
It works by finding augmenting paths from source to sink and pushing flow through them.
"""

from collections import defaultdict, deque

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = defaultdict(lambda: defaultdict(int))
    
    def add_edge(self, u, v, capacity):
        """Add an edge with given capacity"""
        self.graph[u][v] += capacity
    
    def bfs(self, source, sink, parent):
        """
        Find if there is a path from source to sink using BFS.
        Also stores the path in parent array.
        """
        visited = set([source])
        queue = deque([source])
        
        while queue:
            u = queue.popleft()
            
            for v in self.graph[u]:
                if v not in visited and self.graph[u][v] > 0:
                    visited.add(v)
                    queue.append(v)
                    parent[v] = u
                    if v == sink:
                        return True
        
        return False
    
    def ford_fulkerson(self, source, sink):
        """
        Find maximum flow from source to sink.
        Returns the maximum flow value and the residual graph.
        """
        # Create a copy of the graph for residual capacities
        residual_graph = defaultdict(lambda: defaultdict(int))
        for u in self.graph:
            for v in self.graph[u]:
                residual_graph[u][v] = self.graph[u][v]
        
        parent = {}
        max_flow = 0
        flow_paths = []
        
        # While there exists an augmenting path from source to sink
        while self.bfs_residual(residual_graph, source, sink, parent):
            # Find minimum residual capacity of the edges along the path
            path_flow = float('inf')
            s = sink
            path = []
            
            while s != source:
                path.append((parent[s], s))
                path_flow = min(path_flow, residual_graph[parent[s]][s])
                s = parent[s]
            
            path.reverse()
            flow_paths.append((path, path_flow))
            
            # Update residual capacities of the edges and reverse edges
            v = sink
            while v != source:
                u = parent[v]
                residual_graph[u][v] -= path_flow
                residual_graph[v][u] += path_flow
                v = parent[v]
            
            max_flow += path_flow
            parent = {}
        
        return max_flow, flow_paths, residual_graph
    
    def bfs_residual(self, residual_graph, source, sink, parent):
        """BFS on residual graph to find augmenting path"""
        visited = set([source])
        queue = deque([source])
        
        while queue:
            u = queue.popleft()
            
            for v in residual_graph[u]:
                if v not in visited and residual_graph[u][v] > 0:
                    visited.add(v)
                    queue.append(v)
                    parent[v] = u
                    if v == sink:
                        return True
        
        return False
    
    def print_solution(self, max_flow, flow_paths):
        """Print the solution"""
        print("Maximum Flow:", max_flow)
        print("\nFlow paths:")
        for path, flow in flow_paths:
            path_str = " -> ".join([str(edge[0]) for edge in path] + [str(path[-1][1])])
            print(f"  {path_str}: {flow} units")


# Example usage
if __name__ == "__main__":
    g = Graph(6)
    
    # Add edges: (u, v, capacity)
    g.add_edge(0, 1, 16)
    g.add_edge(0, 2, 13)
    g.add_edge(1, 2, 10)
    g.add_edge(1, 3, 12)
    g.add_edge(2, 1, 9)
    g.add_edge(2, 4, 14)
    g.add_edge(3, 2, 3)
    g.add_edge(3, 5, 20)
    g.add_edge(4, 3, 7)
    g.add_edge(4, 5, 4)
    
    source = 0
    sink = 5
    
    max_flow, flow_paths, residual_graph = g.ford_fulkerson(source, sink)
    g.print_solution(max_flow, flow_paths)
    
    print(f"\nMaximum flow from {source} to {sink}: {max_flow}")