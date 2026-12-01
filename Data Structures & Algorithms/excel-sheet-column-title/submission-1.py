import string

class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        result = ''
        base = 26
        while columnNumber > 0:
            columnNumber -= 1
            remainder = columnNumber % base
            columnNumber //= base
            result = string.ascii_uppercase[remainder] + result
        return result