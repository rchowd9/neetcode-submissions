import heapq
from typing import List

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Build adjacency list
        adj = [[] for _ in range(n + 1)]
        for u, v, w in times:
            adj[u].append((v, w))
        
        # Dijkstra's algorithm
        dist = [float('inf')] * (n + 1)
        dist[k] = 0
        heap = [(0, k)]  # (distance, node)
        
        while heap:
            d, u = heapq.heappop(heap)
            if d > dist[u]:
                continue
            for v, w in adj[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    heapq.heappush(heap, (dist[v], v))
        
        # Check reachability and find max distance
        max_time = 0
        for i in range(1, n + 1):
            if dist[i] == float('inf'):
                return -1
            max_time = max(max_time, dist[i])
        
        return max_time
