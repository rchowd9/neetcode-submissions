from typing import List

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # Mapping of digits to letters (phone keypad)
        digit_map = {
            '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
        }
        
        # If no digits, return empty list
        if not digits:
            return []
        
        result = []
        
        def backtrack(index: int, current: str):
            # Base case: all digits processed
            if index == len(digits):
                result.append(current)
                return
            
            digit = digits[index]
            for letter in digit_map[digit]:
                backtrack(index + 1, current + letter)
        
        backtrack(0, "")
        return result
