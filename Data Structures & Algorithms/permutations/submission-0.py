from typing import List

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        used = [False] * len(nums)  # track used elements

        def dfs(path: List[int]) -> None:
            # Base case: if path length equals nums length, we have a full permutation
            if len(path) == len(nums):
                ans.append(path.copy())
                return

            for i, num in enumerate(nums):
                if used[i]:
                    continue
                used[i] = True
                path.append(num)
                dfs(path)
                path.pop()  # backtrack
                used[i] = False  # reset for next branch

        dfs([])
        return ans
