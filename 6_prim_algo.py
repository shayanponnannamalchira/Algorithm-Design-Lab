# Find Minimum Cost Spanning Tree of a given undirected graph using Prim's
# algorithm

import heapq
from collections import defaultdict

def prim_algorithm(vertices, edges):
    """
    Find Minimum Spanning Tree using Prim's Algorithm
    
    Args:
        vertices: List of vertex labels
        edges: List of tuples (u, v, weight) representing edges
    
    Returns:
        mst_edges: List of edges in the MST
        total_cost: Total weight of the MST
    """
    
    # Create adjacency list representation
    graph = defaultdict(list)
    for u, v, weight in edges:
        graph[u].append((weight, v))
        graph[v].append((weight, u))
    
    # Start from the first vertex
    start_vertex = vertices[0]
    visited = set()
    mst_edges = []
    total_cost = 0
    
    # Min heap: (weight, source, destination)
    min_heap = [(0, start_vertex, start_vertex)]
    
    while min_heap and len(visited) < len(vertices):
        weight, u, v = heapq.heappop(min_heap)
        
        # If vertex already visited, skip
        if v in visited:
            continue
        
        # Mark vertex as visited
        visited.add(v)
        total_cost += weight
        
        # Add edge to MST (skip the first iteration where u == v)
        if u != v:
            mst_edges.append((u, v, weight))
        
        # Add all adjacent edges to the heap
        for next_weight, next_vertex in graph[v]:
            if next_vertex not in visited:
                heapq.heappush(min_heap, (next_weight, v, next_vertex))
    
    return mst_edges, total_cost


# Main execution
if __name__ == "__main__":
    # Example graph
    vertices = ['A', 'B', 'C', 'D', 'E']
    edges = [
        ('A', 'B', 4),
        ('A', 'C', 2),
        ('B', 'C', 1),
        ('B', 'D', 5),
        ('C', 'D', 8),
        ('C', 'E', 10),
        ('D', 'E', 2),
        ('B', 'E', 3)
    ]
    
    print("Prim's Algorithm - Minimum Spanning Tree")
    print("=" * 40)
    print(f"Vertices: {vertices}")
    print(f"Edges: {edges}")
    print("=" * 40)
    
    mst_edges, total_cost = prim_algorithm(vertices, edges)
    
    print("\nMinimum Spanning Tree Edges:")
    for u, v, weight in mst_edges:
        print(f"  {u} - {v}: {weight}")
    
    print(f"\nTotal Cost of MST: {total_cost}")
    print("=" * 40)