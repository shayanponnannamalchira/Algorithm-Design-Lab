def print_board(board):
    """
    Utility function to print the chessboard.
    'Q' represents a Queen, '.' represents an empty square.
    """
    for row in board:
        print(" ".join("Q" if cell else "." for cell in row))
    print()

def is_safe(board, row, col, N):
    """
    Checks if it is safe to place a queen at board[row][col].
    We only need to check the left side for attacking queens
    because we place queens from left to right.
    """
    
    # 1. Check this row on the left side
    for i in range(col):
        if board[row][i] == 1:
            return False
    
    # 2. Check the upper diagonal on the left side
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False
    
    # 3. Check the lower diagonal on the left side
    for i, j in zip(range(row, N, 1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False
    
    return True

def solve_n_queens_util(board, col, N, solutions):
    """
    Recursive utility function to solve N-Queens.
    """
    
    # Base case: If all queens are placed, we found a solution
    if col >= N:
        # Create a snapshot of the current valid board state
        solution_snapshot = [list(row) for row in board]
        solutions.append(solution_snapshot)
        return True
    
    res = False
    # Try placing a queen in all rows of the current column 'col'
    for i in range(N):
        if is_safe(board, i, col, N):
            # Place the queen
            board[i][col] = 1
            
            # Recur to place the rest of the queens in the next column
            res = solve_n_queens_util(board, col + 1, N, solutions) or res
            
            # If placing queen at board[i][col] didn't lead to a solution,
            # or if we want to find ALL solutions, we BACKTRACK.
            # Remove the queen from board[i][col] and try the next row.
            board[i][col] = 0
    
    return res

def solve_n_queens():
    """
    Main function to initialize the board and start the algorithm.
    """
    print("=== N-Queens Solver ===")
    try:
        N = int(input("Enter the number of queens (N): "))
        if N <= 0:
            print("N must be a positive integer.")
            return
        
        # For N=2 and N=3, there are mathematically no solutions.
        if N == 2 or N == 3:
            print(f"Mathematical note: There are no solutions for N = {N}.")
            # The algorithm will naturally figure this out, but it's good to know!
        
        # Initialize an N x N board with 0s (empty)
        board = [[0 for _ in range(N)] for _ in range(N)]
        solutions = []
        
        print(f"\nCalculating solutions for a {N}x{N} board...\n")
        solve_n_queens_util(board, 0, N, solutions)
        
        if not solutions:
            print(f"Solution does not exist for N = {N}.")
            return
        
        print(f"Success! Found {len(solutions)} solution(s) for N = {N}:\n")
        for idx, sol in enumerate(solutions):
            print(f"--- Solution {idx + 1} ---")
            print_board(sol)
    
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        return

# ================================================
# Main Execution
# ================================================

if __name__ == "__main__":
    solve_n_queens()
