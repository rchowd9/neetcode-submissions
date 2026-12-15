from typing import List
import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        """
        Returns the k points closest to the origin (0,0).
        Uses squared Euclidean distance for efficiency.
        """
        if not points or k <= 0:
            return []

        # Min-heap storing (distance, point)
        heap = []
        for x, y in points:
            dist_sq = x * x + y * y  # squared distance
            heapq.heappush(heap, (dist_sq, [x, y]))

        # Extract k closest points
        result = []
        for _ in range(min(k, len(heap))):
            result.append(heapq.heappop(heap)[1])

        return result


# Example usage
if __name__ == "__main__":
    points = [[3, 3], [5, -1], [-2, 4], [0, 1]]
    k = 2
    sol = Solution()
    print(sol.kClosest(points, k))  # Output: [[0, 1], [3, 3]]
