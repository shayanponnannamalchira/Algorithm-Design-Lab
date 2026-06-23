import heapq
from collections import defaultdict
import matplotlib.pyplot as plt
import networkx as nx

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        return True


class MST:
    def __init__(self):
        self.edges = []
        self.adj = defaultdict(list)
        self.vertices = set()
    
    def add_edge(self, u, v, w):
        self.edges.append((w, u, v))
        self.adj[u].append((v, w))
        self.adj[v].append((u, w))
        self.vertices.add(u)
        self.vertices.add(v)
    
    def kruskal(self):
        self.edges.sort()
        uf = UnionFind(len(self.vertices))
        v_map = {v: i for i, v in enumerate(sorted(self.vertices))}
        
        mst = []
        total = 0
        print("  Step-by-step:")
        for w, u, v in self.edges:
            if uf.union(v_map[u], v_map[v]):
                mst.append((u, v, w))
                total += w
                print(f"    Step {len(mst)}: Add edge {u}--{w}--{v} (total: {total})")
            else:
                print(f"    Skip edge {u}--{w}--{v} (creates cycle)")
        return mst, total
    
    def prim(self, start):
        visited = set()
        heap = [(0, start)]
        mst = []
        total = 0
        step = 0
        
        print(f"  Start from vertex: {start}")
        print("  Step-by-step:")
        
        while heap:
            w, u = heapq.heappop(heap)
            if u in visited:
                continue
            visited.add(u)
            
            if w > 0:
                step += 1
                mst.append((u, w))
                total += w
                print(f"    Step {step}: Visit vertex {u}, edge weight {w} (total: {total})")
            
            for v, weight in self.adj[u]:
                if v not in visited:
                    heapq.heappush(heap, (weight, v))
        
        return mst, total


def visualize_graph(edges, mst_edges=None):
    G = nx.Graph()
    
    # Add all edges
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)
    
    # Create layout
    pos = nx.spring_layout(G, seed=42, k=2)
    
    if mst_edges:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Original Graph
        ax1.set_title("Original Graph", fontsize=14, fontweight='bold')
        nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=800, ax=ax1)
        nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold', ax=ax1)
        nx.draw_networkx_edges(G, pos, width=2, ax=ax1)
        
        edge_labels = {(u, v): G[u][v]['weight'] for u, v in G.edges()}
        nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=10, ax=ax1)
        ax1.axis('off')
        
        # MST Graph
        mst_graph = nx.Graph()
        for u, v, w in mst_edges:
            mst_graph.add_edge(u, v, weight=w)
        
        ax2.set_title("Minimum Spanning Tree", fontsize=14, fontweight='bold')
        nx.draw_networkx_nodes(mst_graph, pos, node_color='lightgreen', node_size=800, ax=ax2)
        nx.draw_networkx_labels(mst_graph, pos, font_size=12, font_weight='bold', ax=ax2)
        nx.draw_networkx_edges(mst_graph, pos, width=2, edge_color='red', ax=ax2)
        
        mst_labels = {(u, v): mst_graph[u][v]['weight'] for u, v in mst_graph.edges()}
        nx.draw_networkx_edge_labels(mst_graph, pos, mst_labels, font_size=10, ax=ax2)
        ax2.axis('off')
        
        plt.tight_layout()
        plt.savefig('mst_graph.png', dpi=150, bbox_inches='tight')
        print("Graph saved as 'mst_graph.png'")
        plt.show()


if __name__ == "__main__":
    mst = MST()
    
    edges = [('A', 'B', 2), ('A', 'D', 1), ('B', 'C', 3), 
             ('B', 'E', 5), ('C', 'E', 4), ('D', 'E', 1), ('E', 'F', 2)]
    
    for u, v, w in edges:
        mst.add_edge(u, v, w)
    
    print("="*60)
    print("MINIMUM SPANNING TREE")
    print("="*60)
    print("\nGraph Edges:")
    for u, v, w in edges:
        print(f"  {u}--{w}--{v}")
    
    print("\n" + "="*60)
    print("KRUSKAL'S ALGORITHM - O(E log E)")
    print("="*60)
    print("Approach: Sort edges by weight, add if no cycle")
    print()
    k_mst, k_weight = mst.kruskal()
    print(f"\nFinal MST (Weight: {k_weight}):")
    for u, v, w in k_mst:
        print(f"  {u}--{w}--{v}")
    
    print("\n" + "="*60)
    print("PRIM'S ALGORITHM - O((V+E) log V)")
    print("="*60)
    print("Approach: Start from vertex, grow MST with min edges")
    print()
    p_mst, p_weight = mst.prim('A')
    print(f"\nFinal MST (Weight: {p_weight}):")
    for u, w in p_mst:
        print(f"  Edge to {u}: {w}")
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"Kruskal Total:  {k_weight}")
    print(f"Prim Total:     {p_weight}")
    print(f"Match: {k_weight == p_weight} ✓\n")
    
    # Visualize
    visualize_graph(edges, k_mst)
