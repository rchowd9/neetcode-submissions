from typing import List
import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        """
        Returns the k-th largest element in the list nums.
        Uses a min-heap of size k for efficiency.
        """
        # Input validation
        if not isinstance(nums, list) or not all(isinstance(x, int) for x in nums):
            raise ValueError("nums must be a list of integers")
        if not isinstance(k, int) or k <= 0 or k > len(nums):
            raise ValueError("k must be an integer between 1 and len(nums)")

        # Min-heap approach: keep only k largest elements
        min_heap = []
        for num in nums:
            heapq.heappush(min_heap, num)
            if len(min_heap) > k:
                heapq.heappop(min_heap)

        # The root of the heap is the k-th largest
        return min_heap[0]


# Example usage
if __name__ == "__main__":
    nums = [3, 2, 1, 5, 6, 4]
    k = 2
    sol = Solution()
    print(f"The {k}-th largest element is: {sol.findKthLargest(nums, k)}")
