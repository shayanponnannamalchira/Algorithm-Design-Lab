INF = float('inf')

def get_matrix_input():
    """
    Prompts the user to enter the size and elements of the adjacency matrix.
    """
    try:
        V = int(input("Enter the number of vertices: "))
        print("\nEnter the adjacency matrix row by row.")
        print("Use 'INF' (or 'inf') for missing edges (no direct path between vertices).")
        print("Example for a 3-vertex row: 0 5 INF\n")
        
        graph = []
        for i in range(V):
            while True:
                row_input = input(f"Row {i+1} ({V} values): ").strip().split()
                
                # Verify the correct number of elements were entered
                if len(row_input) != V:
                    print(f" -> Error: Please enter exactly {V} values separated by spaces.")
                    continue
                
                row = []
                for val in row_input:
                    if val.upper() == 'INF':
                        row.append(INF)
                    else:
                        row.append(float(val))
                
                graph.append(row)
                break
        
        return graph
    
    except ValueError:
        print("Invalid input detected. Please ensure you only enter numbers or 'INF'.")
        return None

def print_matrix(dist, step_name):
    """
    Helper function to cleanly print the matrix with a descriptive title.
    """
    V = len(dist)
    print(f"\n=== {step_name} ===")
    for i in range(V):
        for j in range(V):
            if dist[i][j] == INF:
                print(f"{'INF':>7}", end=" ")
            else:
                # Format nicely (integers as integers, floats as floats)
                val = int(dist[i][j]) if dist[i][j].is_integer() else dist[i][j]
                print(f"{val:>7}", end=" ")
        print()
    print("-" * 25)

def floyd_warshall_automatic_steps(graph):
    """
    Executes the Floyd-Warshall algorithm and prints the matrix at every step.
    """
    V = len(graph)
    
    # Initialize the distance matrix identically to the input graph
    dist = [[graph[i][j] for j in range(V)] for i in range(V)]
    
    # Print the initial state
    print_matrix(dist, "Initial Matrix (No intermediate vertices)")
    
    # Core Floyd-Warshall Algorithm
    for k in range(V):
        for i in range(V):
            for j in range(V):
                # Update the distance if a shorter path is found via vertex k
                if dist[i][k] != INF and dist[k][j] != INF and \
                   dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
        
        # Automatically print the matrix after the k-th iteration finishes
        print_matrix(dist, f"Iteration k = {k} (Intermediate vertex {k})")
    
    # Optional: Check for negative weight cycles
    for i in range(V):
        if dist[i][i] < 0:
            print("\nWarning: The graph contains a negative weight cycle.")
            return dist
    
    return dist

# ================================================
# Main Execution
# ================================================

if __name__ == "__main__":
    print("--- Interactive Floyd-Warshall Step-by-Step ---")
    user_graph = get_matrix_input()
    
    if user_graph:
        print("\nCalculating shortest paths...")
        final_result = floyd_warshall_automatic_steps(user_graph)
        
        print("\nAlgorithm Complete. The final matrix above shows the shortest distances between all pairs.")
