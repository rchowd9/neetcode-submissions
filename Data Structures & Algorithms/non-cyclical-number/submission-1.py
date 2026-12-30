class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        def sum_of_squares(num: int) -> int:
            total = 0
            while num > 0:
                num, digit = divmod(num, 10)
                total += digit ** 2
            return total

        while n != 1 and n not in seen:
            seen.add(n)
            n = sum_of_squares(n)

        return n == 1