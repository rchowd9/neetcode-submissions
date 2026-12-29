class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Captures all regions of 'O' that are completely surrounded by 'X'.
        Only 'O' regions connected to the border remain uncaptured.
        """
        # Get board dimensions
        rows, cols = len(board), len(board[0])
      
        def mark_border_connected(row: int, col: int) -> None:
            """
            DFS to mark all 'O' cells connected to borders with a temporary marker '.'
            """
            # Check boundaries and if current cell is 'O'
            if not (0 <= row < rows and 0 <= col < cols and board[row][col] == "O"):
                return
          
            # Mark current cell as visited (border-connected)
            board[row][col] = "."
          
            # Explore all four directions: up, right, down, left
            directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
            for dx, dy in directions:
                mark_border_connected(row + dx, col + dy)
      
        # Step 1: Mark all 'O' cells connected to borders
        # Check left and right borders
        for row in range(rows):
            mark_border_connected(row, 0)          # Left border
            mark_border_connected(row, cols - 1)   # Right border
      
        # Check top and bottom borders
        for col in range(cols):
            mark_border_connected(0, col)          # Top border
            mark_border_connected(rows - 1, col)   # Bottom border
      
        # Step 2: Convert cells based on their current state
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == ".":
                    # Border-connected 'O' cells remain as 'O'
                    board[row][col] = "O"
                elif board[row][col] == "O":
                    # Surrounded 'O' cells become 'X'
                    board[row][col] = "X"
                # 'X' cells remain unchanged
