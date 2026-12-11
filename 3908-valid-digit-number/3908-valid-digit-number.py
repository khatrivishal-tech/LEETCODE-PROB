class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        s = str(n)
        xs = str(x)
        if s[0] == xs:
            return False
        if xs in s:
            return True
        else:
            return False