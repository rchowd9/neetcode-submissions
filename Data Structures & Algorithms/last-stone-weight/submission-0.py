from typing import List
import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        """
        Simulates smashing stones together until one or none remain.
        Uses a max-heap (implemented via negative values in Python's min-heap).
        
        :param stones: List of positive integers representing stone weights.
        :return: Weight of the last remaining stone, or 0 if none remain.
        """
        # Validate input
        if not isinstance(stones, list) or not all(isinstance(s, int) and s >= 0 for s in stones):
            raise ValueError("Stones must be a list of non-negative integers.")

        # Convert to max-heap by storing negative values
        max_heap = [-s for s in stones]
        heapq.heapify(max_heap)

        # Smash stones until one or none remain
        while len(max_heap) > 1:
            first = -heapq.heappop(max_heap)  # largest stone
            second = -heapq.heappop(max_heap) # second largest stone

            if first != second:
                # Push the difference back into the heap
                heapq.heappush(max_heap, -(first - second))

        # Return last stone weight or 0 if none remain
        return -max_heap[0] if max_heap else 0


# Example usage:
if __name__ == "__main__":
    stones = [2, 7, 4, 1, 8, 1]
    sol = Solution()
    print("Last stone weight:", sol.lastStoneWeight(stones))
