from heapq import heappush, heappop
from typing import List

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        minHeap = [(grid[0][0], 0, 0)]  # (elevation, row, col)
        visited = [[False] * n for _ in range(n)]
        visited[0][0] = True
        leastTime = grid[0][0]
        
        while minHeap:
            time, row, col = heappop(minHeap)
            leastTime = max(leastTime, time)
            
            if row == n - 1 and col == n - 1:
                return leastTime
            
            for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
                nr, nc = row + dr, col + dc
                if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    heappush(minHeap, (max(time, grid[nr][nc]), nr, nc))
        
        return leastTime
