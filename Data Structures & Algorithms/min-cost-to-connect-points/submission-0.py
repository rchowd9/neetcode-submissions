from collections import defaultdict
from typing import List

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                x1, y1 = points[i]
                x2, y2 = points[j]
                weight = abs(x1 - x2) + abs(y1 - y2)
                edges.append((weight, i, j))
        
        # Sort edges by weight
        edges.sort()
        
        parent = list(range(n))
        rank = [0] * n
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x, y):
            px, py = find(x), find(y)
            if px == py:
                return False
            if rank[px] < rank[py]:
                parent[px] = py
            elif rank[px] > rank[py]:
                parent[py] = px
            else:
                parent[py] = px
                rank[px] += 1
            return True
        
        total_cost = 0
        edges_count = 0
        for weight, u, v in edges:
            if union(u, v):
                total_cost += weight
                edges_count += 1
                if edges_count == n - 1:
                    break
        return total_cost
