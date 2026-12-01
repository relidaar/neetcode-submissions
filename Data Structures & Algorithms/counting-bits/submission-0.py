class Solution:
    def countBits(self, n: int) -> List[int]:
        return [self.hammingWeight(num) for num in range(n + 1)]

    def hammingWeight(self, n: int) -> int:
        count, mask = 0, 1
        while n > 0:
            count += n & mask
            n >>= 1
        return count