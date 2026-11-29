from typing import List

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []  # stores indices
        max_area = 0
        n = len(heights)
        
        # Iterate over heights, append a dummy 0 at the end to flush the stack
        for i in range(n + 1):
            h = heights[i] if i < n else 0  # dummy height
            
            # Maintain monotonic increasing stack
            while stack and heights[stack[-1]] > h:
                height = heights[stack.pop()]
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, height * width)
            
            stack.append(i)
        
        return max_area
