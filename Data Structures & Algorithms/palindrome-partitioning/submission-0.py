from typing import List

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []  # final result list
        curr_partition = []  # current partition being built

        def is_palindrome(start: int, end: int) -> bool:
            """Check if s[start:end+1] is a palindrome."""
            while start < end:
                if s[start] != s[end]:
                    return False
                start += 1
                end -= 1
            return True

        def backtrack(start: int):
            if start >= len(s):
                res.append(curr_partition.copy())
                return

            for end in range(start, len(s)):
                if is_palindrome(start, end):
                    curr_partition.append(s[start:end+1])
                    backtrack(end + 1)
                    curr_partition.pop()  # backtrack

        backtrack(0)
        return res
