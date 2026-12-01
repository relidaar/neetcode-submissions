class Solution:
    def hammingWeight(self, n: int) -> int:
        count, mask = 0, 1
        while n > 0:
            count += n & mask
            n >>= 1
        return count