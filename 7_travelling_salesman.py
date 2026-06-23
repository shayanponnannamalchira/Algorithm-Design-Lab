# Implement Travelling Salesman Problem using Dynamic programming

def tsp_dynamic_programming(distance_matrix):
    """
    Solve Travelling Salesman Problem using Dynamic Programming
    
    Args:
        distance_matrix: 2D list representing distances between cities
    
    Returns:
        Tuple of (minimum_cost, path)
    """
    n = len(distance_matrix)
    
    # dp[mask][i] = minimum cost to visit all cities in mask and end at city i
    # mask is a bitmask representing which cities have been visited
    dp = [[float('inf')] * n for _ in range(1 << n)]
    parent = [[-1] * n for _ in range(1 << n)]
    
    # Start from city 0
    dp[1][0] = 0
    
    # Iterate through all possible masks
    for mask in range(1 << n):
        for u in range(n):
            if dp[mask][u] == float('inf'):
                continue
            
            # Try to visit all unvisited cities
            for v in range(n):
                if mask & (1 << v) == 0:  # If city v is not visited
                    new_mask = mask | (1 << v)
                    new_cost = dp[mask][u] + distance_matrix[u][v]
                    
                    if new_cost < dp[new_mask][v]:
                        dp[new_mask][v] = new_cost
                        parent[new_mask][v] = u
    
    # Find the minimum cost to visit all cities and return to city 0
    full_mask = (1 << n) - 1
    min_cost = float('inf')
    last_city = -1
    
    for i in range(1, n):
        cost = dp[full_mask][i] + distance_matrix[i][0]
        if cost < min_cost:
            min_cost = cost
            last_city = i
    
    # Reconstruct the path
    path = []
    mask = full_mask
    current = last_city
    
    while current != -1:
        path.append(current)
        prev = parent[mask][current]
        mask ^= (1 << current)
        current = prev
    
    path.append(0)
    path.reverse()
    
    return min_cost, path


# Example usage
if __name__ == "__main__":
    # Distance matrix for 4 cities
    # Distance[i][j] = distance from city i to city j
    distance = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]
    
    print("Travelling Salesman Problem - Dynamic Programming Solution")
    print("=" * 55)
    print("\nDistance Matrix:")
    for row in distance:
        print(row)
    
    min_cost, path = tsp_dynamic_programming(distance)
    
    print(f"\nMinimum Cost: {min_cost}")
    print(f"Optimal Path: {' -> '.join(map(str, path))}")
    
    # Test with another example
    print("\n" + "=" * 55)
    distance2 = [
        [0, 29, 20, 19],
        [29, 0, 21, 18],
        [20, 21, 0, 16],
        [19, 18, 16, 0]
    ]
    
    print("\nAnother Example:")
    print("Distance Matrix:")
    for row in distance2:
        print(row)
    
    min_cost2, path2 = tsp_dynamic_programming(distance2)
    
    print(f"\nMinimum Cost: {min_cost2}")
    print(f"Optimal Path: {' -> '.join(map(str, path2))}")