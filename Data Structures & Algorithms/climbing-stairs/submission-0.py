class Solution:
    def climbStairs(self, n: int) -> int:
        a = 1
        b = 2

        if n <= 2:
            return n

        for i in range(n - 2):
            current = a + b
            a = b
            b = current
            
        return b

        