class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if len(str2) > len(str1):
            str1, str2 = str2, str1
        while len(str2) > 0:
            remainder = self.strMod(str1, str2)
            if remainder == str1:
                return ""
            str1, str2 = str2, remainder
        return str1

    def strMod(self, a: str, b: str):
        result = a
        bLength = len(b)
        while result[:bLength] == b:
            result = result[bLength:]
        return result