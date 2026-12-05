from typing import List

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # Sort candidates to handle duplicates easily
        candidates.sort()
        results = []

        def backtrack(start: int, remaining: int, path: List[int]):
            # Base case: if remaining sum is zero, we found a valid combination
            if remaining == 0:
                results.append(path.copy())
                return
            
            # Iterate through candidates starting from 'start'
            for i in range(start, len(candidates)):
                # Skip duplicate numbers at the same recursion depth
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                
                # If current number exceeds remaining sum, break (sorted array)
                if candidates[i] > remaining:
                    break
                
                # Choose the current number and move to the next index
                path.append(candidates[i])
                backtrack(i + 1, remaining - candidates[i], path)
                path.pop()  # Undo choice for next iteration

        backtrack(0, target, [])
        return results


# Example usage:
if __name__ == "__main__":
    sol = Solution()
    candidates = [10, 1, 2, 7, 6, 1, 5]
    target = 8
    print(sol.combinationSum2(candidates, target))
