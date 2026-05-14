# N-Queens Problem - Simplified Version with Comments
# Problem: Place N queens on an N×N chessboard such that no two queens attack each other
# Queens can attack horizontally, vertically, and diagonally

N = 4  # Board size (4x4 for 4 queens)

def print_solution(board):
    """Print the chessboard solution in a readable format"""
    print("\n=== Solution Found ===")
    for i in range(N):
        for j in range(N):
            # Print 'Q' for queen, '.' for empty space
            print('Q' if board[i][j] == 1 else '.', end=' ')
        print()  # New line after each row
    print()

def is_safe(board, row, col):
    """
    Check if placing a queen at position (row, col) is safe.
    Safe means: no other queen can attack this position.
    """
    
    # Check 1: Is there a queen in the same row (to the left)?
    for j in range(col):
        if board[row][j] == 1:
            return False
    
    # Check 2: Is there a queen in the upper-left diagonal?
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1  # Move up
        j -= 1  # Move left
    
    # Check 3: Is there a queen in the lower-left diagonal?
    i, j = row, col
    while i < N and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1  # Move down
        j -= 1  # Move left
    
    return True  # Position is safe!

def solve_nqueens(board, col):
    """
    Solve N-Queens using backtracking.
    
    Args:
        board: The chessboard (2D list)
        col: Current column to place a queen
    
    Returns:
        True if a solution is found, False otherwise
    """
    
    # Base case: All queens are placed (all columns filled)
    if col >= N:
        return True
    
    # Try placing a queen in each row of the current column
    for row in range(N):
        if is_safe(board, row, col):
            # Place the queen
            board[row][col] = 1
            
            # Recursively try to place remaining queens in next columns
            if solve_nqueens(board, col + 1):
                return True  # Solution found!
            
            # Backtrack: Remove the queen if placing it didn't lead to solution
            board[row][col] = 0
    
    return False  # No solution found in this column

def solve():
    """Main function to solve N-Queens problem"""
    # Create an empty N×N board (0 = empty, 1 = queen)
    board = [[0 for _ in range(N)] for _ in range(N)]
    
    # Try to solve the puzzle
    if solve_nqueens(board, 0):
        print_solution(board)
        return True
    else:
        print("No solution exists!")
        return False

# Run the program
if __name__ == "__main__":
    solve()