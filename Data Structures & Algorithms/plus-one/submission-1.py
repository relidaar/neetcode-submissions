class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        remainder = 1
        for i in range(len(digits) - 1, -1, -1):
            digit = digits[i]
            incrementResult = digit + remainder
            remainder = incrementResult // 10
            digits[i] = incrementResult % 10
            if remainder == 0:
                return digits
        if remainder > 0:
            digits.insert(0, remainder)
        return digits