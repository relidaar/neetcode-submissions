class Solution:
    def tribonacci(self, n: int) -> int:
        t = [0, 1, 1]
        if 0 <= n <= 2:
            return t[n]
        for _ in range(3, n + 1):
            newT = sum(t)
            t[0], t[1], t[2] = t[1], t[2], newT
        return t[-1]