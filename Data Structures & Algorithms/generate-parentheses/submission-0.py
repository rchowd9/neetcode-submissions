from typing import List

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        
        def backtrack(open_count: int, close_count: int, current: str):
            # Base case: if we have used n open and n close parentheses
            if open_count == n and close_count == n:
                result.append(current)
                return
            
            # Add an open parenthesis if we haven't reached n opens
            if open_count < n:
                backtrack(open_count + 1, close_count, current + '(')
            
            # Add a close parenthesis if it won't exceed open count
            if close_count < open_count:
                backtrack(open_count, close_count + 1, current + ')')
        
        # Start the recursion
        backtrack(0, 0, "")
        return result
