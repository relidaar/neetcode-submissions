class Solution:
    def addBinary(self, a: str, b: str) -> str:
        if len(b) > len(a):
            a, b = b, a
        b = '0' * (len(a) - len(b)) + b
        remainder = 0
        result = ''
        for aDigit, bDigit in zip(a[::-1], b[::-1]):
            digitSum = int(aDigit) + int(bDigit) + remainder
            remainder = digitSum // 2
            result = str(digitSum % 2) + result
        if remainder > 0:
            result = str(remainder) + result
        return result