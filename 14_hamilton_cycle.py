import time

class HamiltonianCycle:
    def __init__(self, num_vertices, adj_matrix):
        self.N = num_vertices
        self.graph = adj_matrix
        self.path = [-1] * self.N
        self.cycles = []
    
    def is_safe(self, v, pos):
        # Check if this vertex is adjacent to the previously added vertex
        if self.graph[self.path[pos - 1]][v] == 0:
            return False
        
        # Check if the vertex has already been included in the path
        if v in self.path:
            return False
        
        return True
    
    def find_cycles(self, pos):
        # Base Case: If all vertices are included, check if there is an edge from the
        # last vertex to the first vertex
        if pos == self.N:
            # Check if there is an edge from the last vertex to the first vertex
            if self.graph[self.path[pos - 1]][self.path[0]] == 1:
                # Add a copy of the path (plus the start vertex to close the loop)
                self.cycles.append(list(self.path) + [self.path[0]])
            return
        
        # Try different vertices as the next candidate in Hamiltonian Cycle
        for v in range(1, self.N):
            if self.is_safe(v, pos):
                self.path[pos] = v
                
                # Recur to construct the rest of the cycle
                self.find_cycles(pos + 1)
                
                # Backtrack
                self.path[pos] = -1
    
    def solve(self):
        # Start from vertex 0
        self.path[0] = 0
        
        # Start timer right before the recursive algorithm begins
        start_time = time.perf_counter()
        
        self.find_cycles(1)
        
        # End timer after algorithm completes
        end_time = time.perf_counter()
        execution_time = end_time - start_time
        
        if not self.cycles:
            print("\nNo Hamiltonian Cycle exists.")
        else:
            print(f"\nFound {len(self.cycles)} Hamiltonian Cycle(s):")
            for cycle in self.cycles:
                print(" -> ".join(map(str, cycle)))
        
        print(f"\nTotal Execution Time: {execution_time:.6f} seconds")

def get_input():
    """
    Function to handle user input for vertices and the adjacency matrix.
    Must be defined before the main execution block.
    """
    try:
        n = int(input("Enter the number of vertices: "))
        print(f"Enter the adjacency matrix ({n}x{n}) row by row (space-separated):")
        
        matrix = []
        for i in range(n):
            row = list(map(int, input(f"Row {i}: ").split()))
            if len(row) != n:
                print(f"Error: Expected {n} elements in Row {i}.")
                return None
            matrix.append(row)
        
        return n, matrix
    except ValueError:
        print("Invalid input. Please integers only.")
        return None

# ================================================
# Main Execution
# ================================================

if __name__ == "__main__":
    # Now get_input() is defined and available for use
    data = get_input()
    if data:
        num_v, adj_m = data
        hc = HamiltonianCycle(num_v, adj_m)
        hc.solve()
