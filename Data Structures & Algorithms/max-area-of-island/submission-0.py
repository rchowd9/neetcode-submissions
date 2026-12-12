from typing import List

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        max_area = 0

        def dfs(i: int, j: int) -> int:
            # Out of bounds or already visited/water
            if i < 0 or i == rows or j < 0 or j == cols or grid[i][j] != 1:
                return 0
            # Mark as visited by changing to 2
            grid[i][j] = 2
            # Count this cell and explore all 4 directions
            return 1 + dfs(i + 1, j) + dfs(i - 1, j) + dfs(i, j + 1) + dfs(i, j - 1)

        # Traverse the grid
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    area = dfs(i, j)
                    max_area = max(max_area, area)

        return max_area
