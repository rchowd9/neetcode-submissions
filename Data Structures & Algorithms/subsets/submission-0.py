from typing import List

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []

        def dfs(i: int):
            if i >= len(nums):
                res.append(subset.copy())  # append a copy to avoid reference issues
                return

            # Include nums[i] in the current subset
            subset.append(nums[i])
            dfs(i + 1)

            # Backtrack: remove nums[i] and try excluding it
            subset.pop()
            dfs(i + 1)

        dfs(0)
        return res
