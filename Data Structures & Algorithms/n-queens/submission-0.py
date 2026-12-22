from typing import List

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # Initialize empty board
        board = [['.' for _ in range(n)] for _ in range(n)]
        solutions = []

        def is_safe(row: int, col: int) -> bool:
            # Check column
            for r in range(row):
                if board[r][col] == 'Q':
                    return False
            # Check upper-left diagonal
            r, c = row - 1, col - 1
            while r >= 0 and c >= 0:
                if board[r][c] == 'Q':
                    return False
                r -= 1
                c -= 1
            # Check upper-right diagonal
            r, c = row - 1, col + 1
            while r >= 0 and c < n:
                if board[r][c] == 'Q':
                    return False
                r -= 1
                c += 1
            return True

        def backtrack(row: int):
            if row == n:
                # Found a complete solution
                solutions.append(["".join(row) for row in board])
                return

            for col in range(n):
                if is_safe(row, col):
                    board[row][col] = 'Q'
                    backtrack(row + 1)
                    board[row][col] = '.'  # backtrack

        backtrack(0)
        return solutions
