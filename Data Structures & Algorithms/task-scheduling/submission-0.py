from collections import Counter

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        c = Counter(tasks)
        mx = max(c.values())
        ans = (mx - 1) * (n + 1) + sum(1 for v in c.values() if v == mx)
        return max(len(tasks), ans)
