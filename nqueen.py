def solve_n_queens(n):
    solutions = []
    # Columns where queens are placed
    cols = set()
    # Diagonals where queens are placed (r - c)
    diag1 = set()
    # Anti-diagonals where queens are placed (r + c)
    diag2 = set()

    board = [["." for _ in range(n)] for _ in range(n)]

    def backtrack(row):
        if row == n:
            # Found a valid solution
            solution = ["".join(row) for row in board]
            solutions.append(solution)
            return

        for col in range(n):
            # Check if placing queen is safe using branch and bound
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue  # Not safe, prune branch

            # Place queen
            board[row][col] = "Q"
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)

            backtrack(row + 1)

            # Remove queen (backtrack)
            board[row][col] = "."
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)

    backtrack(0)
    return solutions


# Example usage:
n = 8
solutions = solve_n_queens(n)
print(f"Total solutions for {n}-Queens:", len(solutions))
# Print first solution:
for row in solutions[0]:
    print(row)

'''
Total solutions for 8-Queens: 92
Q.......
....Q...
.......Q
.....Q..
..Q.....
......Q.
.Q......
...Q....
'''