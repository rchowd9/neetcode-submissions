from typing import List

class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # Sort to ensure duplicates are adjacent
        nums.sort()
        result = []
        
        def backtrack(start: int, path: List[int]):
            # Append a copy of the current subset
            result.append(path.copy())
            
            # Explore further elements
            for i in range(start, len(nums)):
                # Skip duplicates: only proceed if it's the first occurrence at this recursion level
                if i > start and nums[i] == nums[i - 1]:
                    continue
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()  # Remove last element for backtracking
        
        backtrack(0, [])
        return result


# Example usage and test
if __name__ == "__main__":
    sol = Solution()
    nums = [1, 2, 2]
    subsets = sol.subsetsWithDup(nums)
    print("All subsets:", subsets)
