"""
Find Minimum Cost Spanning Tree of a given connected undirected graph using
Kruskal's algorithm with Union-Find data structure.
"""

class UnionFind:
    """Union-Find (Disjoint Set Union) data structure"""
    
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        """Find root with path compression"""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        """Union two sets with rank optimization"""
        root_x = self.find(x)
        root_y = self.find(y)
        
        if root_x == root_y:
            return False
        
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        
        return True


def kruskal(vertices, edges):
    """
    Kruskal's algorithm to find Minimum Spanning Tree
    Args:
        vertices: number of vertices
        edges: list of (u, v, weight) tuples
    Returns:
        List of edges in MST and total weight
    """
    # Sort edges by weight
    edges.sort(key=lambda x: x[2])
    
    uf = UnionFind(vertices)
    mst = []
    total_weight = 0
    
    for u, v, weight in edges:
        if uf.union(u, v):
            mst.append((u, v, weight))
            total_weight += weight
            print(f"Add edge ({u}, {v}) weight={weight}")
        else:
            print(f"Skip edge ({u}, {v}) - creates cycle")
        
        if len(mst) == vertices - 1:
            break
    
    return mst, total_weight


def main():
    print("=" * 60)
    print("KRUSKAL'S ALGORITHM - MINIMUM SPANNING TREE")
    print("=" * 60)
    
    # Example 1
    print("\nExample 1: 7 vertices")
    print("-" * 60)
    edges1 = [
        (0, 1, 1), (0, 2, 4), (1, 2, 2), (1, 3, 6),
        (2, 3, 3), (3, 4, 1), (4, 5, 4), (4, 6, 2),
        (5, 6, 5), (3, 5, 2)
    ]
    
    mst1, cost1 = kruskal(7, edges1)
    print(f"\nMST Edges: {mst1}")
    print(f"Total Cost: {cost1}")
    
    # Example 2
    print("\n" + "=" * 60)
    print("Example 2: 6 vertices")
    print("-" * 60)
    edges2 = [
        (0, 1, 4), (0, 2, 2), (1, 2, 1), (1, 3, 5),
        (2, 3, 8), (2, 4, 10), (3, 4, 2), (3, 5, 6),
        (4, 5, 3)
    ]
    
    mst2, cost2 = kruskal(6, edges2)
    print(f"\nMST Edges: {mst2}")
    print(f"Total Cost: {cost2}")
    
    print("\n" + "=" * 60)
    print("ALGORITHM DETAILS")
    print("=" * 60)
    print("""
Time Complexity: O(E log E)
  - Sorting edges: O(E log E)
  - Union-Find operations: O(E × α(n)) ≈ O(E)

Space Complexity: O(V + E)
  - Union-Find: O(V)
  - Edges: O(E)

Correctness: Greedy approach - always picks minimum weight
edges that don't create cycles. Guaranteed optimal solution.
    """)


if __name__ == "__main__":
    main()