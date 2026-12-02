class Solution:
    def romanToInt(self, s: str) -> int:
        result = 0
        ptr = 0
        while ptr < len(s):
            currentChar, nextChar = s[ptr], s[ptr + 1] if ptr + 1 < len(s) else ''
            if currentChar == 'M':
                result += 1000
                ptr += 1
            elif currentChar == 'C' and nextChar == 'M':
                result += 900
                ptr += 2
            elif currentChar == 'D':
                result += 500
                ptr += 1
            elif currentChar == 'C' and nextChar == 'D':
                result += 400
                ptr += 2
            elif currentChar == 'C':
                result += 100
                ptr += 1
            elif currentChar == 'X' and nextChar == 'C':
                result += 90
                ptr += 2
            elif currentChar == 'L':
                result += 50
                ptr += 1
            elif currentChar == 'X' and nextChar == 'L':
                result += 40
                ptr += 2
            elif currentChar == 'X':
                result += 10
                ptr += 1
            elif currentChar == 'I' and nextChar == 'X':
                result += 9
                ptr += 2
            elif currentChar == 'V':
                result += 5
                ptr += 1
            elif currentChar == 'I' and nextChar == 'V':
                result += 4
                ptr += 2
            elif currentChar == 'I':
                result += 1
                ptr += 1
        return result
            
